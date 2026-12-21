from vyro.telemetry.simulator import SimulatedTelemetry
from vyro.engineering.spotter import DeterministicSpotter
from vyro.telemetry.models import RaceEvent, SimulationFrame, TelemetrySnapshot

def test_simulator_produces_multiclass_competitors():
    frame = SimulatedTelemetry(time_scale=.01).read_frame()
    assert len(frame.competitors) >= 5
    assert {c.car_class for c in frame.competitors} >= {"GT3", "LMP2", "GT4"}
    assert frame.player.source == "SIMULATED"

def test_spotter_prioritizes_overlap_over_weather():
    frame = SimulationFrame(TelemetrySnapshot(connected=True), events=[
        RaceEvent("wet_track", "Wet track", 2), RaceEvent("left_overlap", "Car left", 3)])
    calls = DeterministicSpotter().evaluate(frame)
    assert calls[0].event_kind == "left_overlap"
    assert DeterministicSpotter().primary_call(frame).text == "Car left"

def test_rain_scenario_reports_simulated_weather_phase():
    sim = SimulatedTelemetry(time_scale=.001, scenario="rain_test")
    sim.started -= 100
    frame = sim.read_frame()
    assert frame.weather_phase in {"dry", "rain_building", "wet", "drying"}
    assert frame.player.track_wetness_pct is not None

def test_invalid_simulator_parameters_rejected():
    import pytest
    with pytest.raises(ValueError):
        SimulatedTelemetry(lap_seconds=0)
