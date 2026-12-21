from vyro.engineering.weather import WeatherEngine
from vyro.telemetry.models import TelemetrySnapshot
def test_no_forecast_is_invented():
    b=WeatherEngine().evaluate(TelemetrySnapshot(precipitation_pct=20,track_wetness_pct=40))
    assert "no simulator rain forecast supplied" in b.rain
