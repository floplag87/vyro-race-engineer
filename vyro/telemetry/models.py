from dataclasses import dataclass, field
from typing import Optional

@dataclass
class TelemetrySnapshot:
    connected: bool = False
    session_name: str = "Waiting for iRacing"
    track_name: str = "—"
    car_name: str = "—"
    driver_name: str = "Driver"
    speed_mps: Optional[float] = None
    gear: Optional[int] = None
    rpm: Optional[int] = None
    fuel_liters: Optional[float] = None
    lap: Optional[int] = None
    position: Optional[int] = None
    total_laps: Optional[int] = None
    lap_time_seconds: Optional[float] = None
    last_lap_time_seconds: Optional[float] = None
    best_lap_time_seconds: Optional[float] = None
    incident_count: Optional[int] = None
    ambient_temp_c: Optional[float] = None
    track_temp_c: Optional[float] = None
    precipitation_pct: Optional[float] = None
    track_wetness_pct: Optional[float] = None
    rain_probability_60m_pct: Optional[float] = None
    rain_eta_minutes: Optional[float] = None
    source: str = "disconnected"

    @property
    def speed_kph(self):
        return self.speed_mps * 3.6 if self.speed_mps is not None else None

@dataclass
class TelemetryMetrics:
    average_lap_seconds: Optional[float]
    best_lap_seconds: Optional[float]
    consistency_seconds: Optional[float]
    fuel_per_lap: Optional[float]
    fuel_laps_remaining: Optional[float]
    sample_laps: int

@dataclass
class StrategyInputs:
    current_lap: int
    total_laps: int
    fuel_liters: float
    fuel_per_lap: float
    pit_loss_seconds: float
    current_lap_time_seconds: float
    fresh_tire_gain_seconds: float = 0.0
    target_gap_seconds: Optional[float] = None
    target_lap_time_seconds: Optional[float] = None
    competitor_expected_pit_lap: Optional[int] = None
    fuel_reserve_laps: float = 1.0

@dataclass
class StrategyOption:
    pit_lap: int
    expected_net_gain_seconds: float
    projected_gap_seconds: Optional[float]
    feasible: bool
    label: str

@dataclass
class RaceCompetitor:
    car_number: str
    driver_name: str
    car_class: str
    class_position: int
    overall_position: int
    lap: int
    lap_progress: float
    gap_to_player_seconds: float
    relative_lap_time_seconds: float
    fuel_liters: float
    in_pit_lane: bool = False
    pitting_this_lap: bool = False

@dataclass
class RaceEvent:
    kind: str
    message: str
    priority: int = 1

@dataclass
class SimulationFrame:
    player: TelemetrySnapshot
    competitors: list[RaceCompetitor] = field(default_factory=list)
    events: list[RaceEvent] = field(default_factory=list)
    scenario: str = "normal"
    weather_phase: str = "dry"
