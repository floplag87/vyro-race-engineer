from dataclasses import dataclass
import math
from typing import Optional

from vyro.telemetry.models import StrategyInputs, StrategyOption


@dataclass
class StrategyResult:
    latest_safe_pit_lap: int
    earliest_undercut_lap: Optional[int]
    options: list[StrategyOption]
    recommendation: str
    assumptions: list[str]
    fuel_laps_available: float
    fuel_to_finish_liters: float
    fuel_shortfall_liters: float
    can_finish_without_stopping: bool
    earliest_viable_pit_lap: Optional[int]


class StrategyEngine:
    """Transparent first-pass strategy model; estimates are never presented as facts."""

    @staticmethod
    def _validate(x: StrategyInputs) -> None:
        if x.current_lap < 1 or x.total_laps < x.current_lap:
            raise ValueError("Current lap must be positive and total laps cannot be behind it")
        numeric = {
            "fuel_liters": x.fuel_liters,
            "fuel_per_lap": x.fuel_per_lap,
            "pit_loss_seconds": x.pit_loss_seconds,
            "current_lap_time_seconds": x.current_lap_time_seconds,
            "fresh_tire_gain_seconds": x.fresh_tire_gain_seconds,
            "fuel_reserve_laps": x.fuel_reserve_laps,
        }
        for name, value in numeric.items():
            if not math.isfinite(value):
                raise ValueError(f"{name} must be finite")
        if x.fuel_liters < 0 or x.fuel_per_lap <= 0 or x.pit_loss_seconds < 0:
            raise ValueError("Fuel must be non-negative, fuel use positive and pit loss non-negative")
        if x.current_lap_time_seconds <= 0 or x.fuel_reserve_laps < 0:
            raise ValueError("Lap time must be positive and fuel reserve non-negative")
        for name, value in (("target_gap_seconds", x.target_gap_seconds),
                            ("target_lap_time_seconds", x.target_lap_time_seconds)):
            if value is not None and not math.isfinite(value):
                raise ValueError(f"{name} must be finite when supplied")
        if x.target_lap_time_seconds is not None and x.target_lap_time_seconds <= 0:
            raise ValueError("Target lap time must be positive")
        if x.competitor_expected_pit_lap is not None and x.competitor_expected_pit_lap < x.current_lap:
            raise ValueError("Competitor expected pit lap cannot be before the current lap")

    def calculate(self, x: StrategyInputs) -> StrategyResult:
        self._validate(x)
        fuel_laps = x.fuel_liters / x.fuel_per_lap
        laps_to_finish = x.total_laps - x.current_lap
        fuel_to_finish = laps_to_finish * x.fuel_per_lap
        fuel_shortfall = max(0.0, fuel_to_finish - x.fuel_liters)
        can_finish = fuel_shortfall <= 1e-9

        # Fuel must cover intervening laps plus the configured reserve at pit commitment.
        latest = min(x.total_laps, max(x.current_lap,
                    math.floor(x.current_lap + fuel_laps - x.fuel_reserve_laps + 1e-9)))
        earliest_viable = x.current_lap if fuel_laps + 1e-9 >= x.fuel_reserve_laps else None
        last_candidate = min(x.total_laps, x.current_lap + math.floor(fuel_laps + 1e-9))
        options: list[StrategyOption] = []

        for lap in range(x.current_lap, last_candidate + 1):
            laps_until_stop = lap - x.current_lap
            feasible = fuel_laps + 1e-9 >= laps_until_stop + x.fuel_reserve_laps
            laps_after_stop = max(0, x.total_laps - lap)
            net_gain = laps_after_stop * x.fresh_tire_gain_seconds - x.pit_loss_seconds
            projected_gap = None
            if x.target_gap_seconds is not None and x.target_lap_time_seconds is not None:
                relative_gain = x.target_lap_time_seconds - (
                    x.current_lap_time_seconds - x.fresh_tire_gain_seconds
                )
                projected_gap = x.target_gap_seconds + x.pit_loss_seconds - laps_after_stop * relative_gain
            is_undercut = (
                x.competitor_expected_pit_lap is not None
                and lap < x.competitor_expected_pit_lap
            )
            label = "Undercut candidate" if is_undercut else "Alternative stop"
            options.append(StrategyOption(lap, net_gain, projected_gap, feasible, label))

        undercuts = [
            o.pit_lap for o in options
            if o.feasible and o.label == "Undercut candidate"
            and o.projected_gap_seconds is not None and o.projected_gap_seconds <= 0
        ]
        feasible_options = [o for o in options if o.feasible]
        if can_finish:
            recommendation = (
                f"Current fuel models {fuel_laps:.1f} laps available; "
                "fuel is sufficient to reach the finish without another stop. "
                "Compare this against tire and pace costs before deciding."
            )
        elif not feasible_options:
            recommendation = (
                "No modeled pit lap meets the configured fuel reserve. "
                "Pit immediately if the car can reach pit entry safely; otherwise "
                "the supplied fuel/reserve assumptions are inconsistent."
            )
        else:
            best = max(feasible_options, key=lambda o: o.expected_net_gain_seconds)
            recommendation = (
                f"Lap {best.pit_lap} is the best modeled stop option "
                f"({best.expected_net_gain_seconds:+.1f}s estimated net gain)."
            )

        return StrategyResult(
            latest_safe_pit_lap=latest,
            earliest_undercut_lap=min(undercuts) if undercuts else None,
            options=options,
            recommendation=recommendation,
            assumptions=[
                "Fuel-to-finish assumes the current lap number and total laps are accurate; it excludes formation and pace-lap uncertainty.",
                "Fuel reserve is measured in laps at the modeled pit-commit point.",
                "Pit loss is fixed and should be calibrated for this track, pit entry and service choice.",
                "Fresh-tire pace benefit is an input assumption, not a measured guarantee.",
                "Traffic, tire warm-up, damage, cautions and changing weather are not yet simulated.",
                "Undercut projections require a target gap and target lap time and do not model traffic or the rival's tire state.",
            ],
            fuel_laps_available=fuel_laps,
            fuel_to_finish_liters=fuel_to_finish,
            fuel_shortfall_liters=fuel_shortfall,
            can_finish_without_stopping=can_finish,
            earliest_viable_pit_lap=earliest_viable,
        )
