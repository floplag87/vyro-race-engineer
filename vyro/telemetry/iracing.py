"""Defensive adapter for the iRacing SDK; validate fields in real sessions."""
try:
    import irsdk
except ImportError:
    irsdk=None
from vyro.telemetry.models import TelemetrySnapshot
class IRacingTelemetry:
    def __init__(self): self.sdk=irsdk.IRSDK() if irsdk else None
    def read(self)->TelemetrySnapshot:
        if self.sdk is None: return TelemetrySnapshot(source="SDK unavailable")
        try:
            if not self.sdk.is_initialized and not self.sdk.startup(): return TelemetrySnapshot(source="iRacing disconnected")
            def val(key,default=None):
                try: return self.sdk[key]
                except Exception: return default
            def num(key,default=None):
                x=val(key,default); return float(x) if isinstance(x,(int,float)) else default
            weekend=val("WeekendInfo",{}) or {}; driver=val("DriverInfo",{}) or {}
            track=weekend.get("TrackDisplayName","iRacing track") if isinstance(weekend,dict) else "iRacing track"
            car=driver.get("Drivers",[{}])[0].get("CarScreenName","iRacing car") if isinstance(driver,dict) and driver.get("Drivers") else "iRacing car"
            return TelemetrySnapshot(connected=True,session_name="iRacing session",track_name=track,car_name=car,driver_name="Driver",speed_mps=num("Speed"),gear=val("Gear"),rpm=val("RPM"),fuel_liters=num("FuelLevel"),lap=val("Lap"),position=val("PlayerCarPosition"),total_laps=val("SessionLapsRemainEx"),lap_time_seconds=num("LapCurrentLapTime"),last_lap_time_seconds=num("LapLastLapTime"),best_lap_time_seconds=num("LapBestLapTime"),incident_count=val("PlayerCarMyIncidentCount"),ambient_temp_c=num("AirTemp"),track_temp_c=num("TrackTemp"),precipitation_pct=num("Precipitation"),track_wetness_pct=num("TrackWetness"),source="iRacing SDK")
        except Exception: return TelemetrySnapshot(source="iRacing telemetry read error")
