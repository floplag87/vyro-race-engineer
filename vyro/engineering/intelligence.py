from collections import deque
from statistics import mean,pstdev
from vyro.telemetry.models import TelemetryMetrics,TelemetrySnapshot
class TelemetryIntelligence:
    """Rolling lap/fuel model. Fuel burn is estimated only from observed samples."""
    def __init__(self,window:int=12):
        self.laps=deque(maxlen=window); self.fuel_samples=deque(maxlen=window); self._last_lap=None; self._last_fuel=None; self._fuel_lap=None
    def update(self,s:TelemetrySnapshot)->TelemetryMetrics:
        if s.lap is not None and s.last_lap_time_seconds and s.lap!=self._last_lap:
            if s.last_lap_time_seconds>0: self.laps.append(float(s.last_lap_time_seconds))
            self._last_lap=s.lap
        if s.lap is not None and s.fuel_liters is not None:
            if self._last_lap is not None and self._last_fuel is not None:
                delta=s.lap-self._fuel_lap; burn=self._last_fuel-s.fuel_liters
                if delta==1 and burn>0: self.fuel_samples.append(burn)
            self._last_fuel,self._fuel_lap=s.fuel_liters,s.lap
        avg=mean(self.laps) if self.laps else None; best=min(self.laps) if self.laps else None
        consistency=pstdev(self.laps) if len(self.laps)>=2 else None; fpl=mean(self.fuel_samples) if self.fuel_samples else None
        fuel_laps=s.fuel_liters/fpl if fpl and s.fuel_liters is not None else None
        return TelemetryMetrics(avg,best,consistency,fpl,fuel_laps,len(self.laps))
