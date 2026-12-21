from vyro.engineering.intelligence import TelemetryIntelligence
from vyro.telemetry.models import TelemetrySnapshot
def test_lap_and_fuel_samples_are_measured():
    x=TelemetryIntelligence()
    x.update(TelemetrySnapshot(lap=1,fuel_liters=50,last_lap_time_seconds=None))
    m=x.update(TelemetrySnapshot(lap=2,fuel_liters=47.5,last_lap_time_seconds=100))
    assert m.fuel_per_lap==2.5 and m.average_lap_seconds==100
