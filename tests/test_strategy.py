from vyro.engineering.strategy import StrategyEngine
from vyro.telemetry.models import StrategyInputs


def test_strategy_options_and_under_cut():
    x = StrategyInputs(current_lap=10, total_laps=30, fuel_liters=15, fuel_per_lap=2.5,
                       pit_loss_seconds=25, current_lap_time_seconds=100,
                       fresh_tire_gain_seconds=0.8, target_gap_seconds=2,
                       target_lap_time_seconds=101, competitor_expected_pit_lap=15,
                       fuel_reserve_laps=1)
    r = StrategyEngine().calculate(x)
    assert r.latest_safe_pit_lap == 15
    assert r.options
    assert all(o.pit_lap < 15 for o in r.options if o.label == "Undercut candidate")


def test_fuel_to_finish_and_no_stop_recommendation():
    x = StrategyInputs(current_lap=10, total_laps=15, fuel_liters=12, fuel_per_lap=2,
                       pit_loss_seconds=25, current_lap_time_seconds=100,
                       fuel_reserve_laps=1)
    result = StrategyEngine().calculate(x)
    assert result.fuel_to_finish_liters == 10
    assert result.fuel_shortfall_liters == 0
    assert result.can_finish_without_stopping is True
    assert "without another stop" in result.recommendation


def test_fuel_shortfall_and_earliest_viable_pit():
    x = StrategyInputs(current_lap=10, total_laps=30, fuel_liters=5, fuel_per_lap=2,
                       pit_loss_seconds=25, current_lap_time_seconds=100,
                       fuel_reserve_laps=1)
    result = StrategyEngine().calculate(x)
    assert result.fuel_to_finish_liters == 40
    assert result.fuel_shortfall_liters == 35
    assert result.can_finish_without_stopping is False
    assert result.earliest_viable_pit_lap == 10
    assert result.latest_safe_pit_lap == 11
    assert [o.pit_lap for o in result.options if o.feasible] == [10, 11]


def test_rejects_non_finite_and_negative_inputs():
    import math
    import pytest

    base = dict(current_lap=10, total_laps=30, fuel_liters=15, fuel_per_lap=2.5,
                pit_loss_seconds=25, current_lap_time_seconds=100)
    with pytest.raises(ValueError):
        StrategyEngine().calculate(StrategyInputs(**{**base, "fuel_liters": math.nan}))
    with pytest.raises(ValueError):
        StrategyEngine().calculate(StrategyInputs(**{**base, "fuel_reserve_laps": -1}))


def test_zero_fuel_reports_no_viable_pit_option():
    x = StrategyInputs(current_lap=10, total_laps=30, fuel_liters=0, fuel_per_lap=2,
                       pit_loss_seconds=25, current_lap_time_seconds=100,
                       fuel_reserve_laps=1)
    result = StrategyEngine().calculate(x)
    assert result.earliest_viable_pit_lap is None
    assert result.fuel_shortfall_liters == 40
    assert not any(o.feasible for o in result.options)
