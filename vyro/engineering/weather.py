from dataclasses import dataclass
from vyro.telemetry.models import TelemetrySnapshot
@dataclass
class WeatherBrief:
    summary:str
    ambient:str
    track:str
    rain:str
    note:str
class WeatherEngine:
    def evaluate(self,s:TelemetrySnapshot)->WeatherBrief:
        ambient=f"{s.ambient_temp_c:.1f} °C" if s.ambient_temp_c is not None else "Unavailable"
        track=f"{s.track_temp_c:.1f} °C" if s.track_temp_c is not None else "Unavailable"
        bits=[]
        if s.precipitation_pct is not None: bits.append(f"precipitation {s.precipitation_pct:.0f}%")
        if s.track_wetness_pct is not None: bits.append(f"surface wetness {s.track_wetness_pct:.0f}%")
        if s.rain_eta_minutes is not None: bits.append(f"rain ETA {s.rain_eta_minutes:.0f} min")
        if s.rain_probability_60m_pct is not None: bits.append(f"60-minute rain chance {s.rain_probability_60m_pct:.0f}%")
        rain="; ".join(bits) if bits else "No current weather data supplied"
        if s.rain_eta_minutes is None and s.rain_probability_60m_pct is None: rain+="; no simulator rain forecast supplied"
        summary="Rain forecast available." if s.rain_eta_minutes is not None or s.rain_probability_60m_pct is not None else ("Precipitation currently reported." if s.precipitation_pct and s.precipitation_pct>0 else "No active rain signal reported.")
        return WeatherBrief(summary,ambient,track,rain,"Simulator conditions only. Forecasts are shown only when an explicit forecast source supplies them.")
