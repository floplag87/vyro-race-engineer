"""Repeatable multi-car synthetic race for offline VYRO development."""
import math, time
from vyro.telemetry.models import RaceCompetitor, RaceEvent, SimulationFrame, TelemetrySnapshot

class SimulatedTelemetry:
    """Clock-driven GT race simulation. time_scale makes race scenarios quick to test."""
    def __init__(self, lap_seconds=112.0, start_fuel_liters=62.0, fuel_per_lap=2.65,
                 total_laps=30, time_scale=1.0, scenario="full_race"):
        if lap_seconds <= 0 or fuel_per_lap <= 0 or total_laps < 1 or time_scale <= 0:
            raise ValueError("Simulation parameters must be positive")
        self.started = time.monotonic(); self.lap_seconds = lap_seconds
        self.start_fuel = start_fuel_liters; self.fuel_per_lap = fuel_per_lap
        self.total_laps = total_laps; self.time_scale = time_scale; self.scenario = scenario

    def _elapsed(self):
        return (time.monotonic() - self.started) * self.time_scale

    def read(self):
        return self.read_frame().player

    def read_frame(self):
        elapsed = self._elapsed(); completed = int(elapsed // self.lap_seconds)
        progress = (elapsed % self.lap_seconds) / self.lap_seconds
        lap = min(self.total_laps, completed + 1)
        pace = self.lap_seconds + 0.65 * math.sin(elapsed / 19.0)
        last_lap = self.lap_seconds + 0.5 * math.sin(max(0, completed) / 2.0)
        burn_multiplier = 1.0 + 0.025 * math.sin(elapsed / 31.0)
        fuel = max(0.0, self.start_fuel - completed*self.fuel_per_lap - progress*self.fuel_per_lap*burn_multiplier)
        wetness, precipitation, phase = self._weather(elapsed)
        player = TelemetrySnapshot(connected=True, session_name="VYRO Simulation — GT3/Multiclass Race",
            track_name="Circuit de Spa-Francorchamps (simulated)", car_name="GT3 Test Car",
            driver_name="Demo Driver", speed_mps=54+9*math.sin(elapsed/2.7),
            gear=4+int((elapsed//7)%3), rpm=6400+int(850*math.sin(elapsed/1.4)),
            fuel_liters=fuel, lap=lap, position=4, total_laps=self.total_laps,
            lap_time_seconds=progress*pace, last_lap_time_seconds=last_lap if completed else None,
            best_lap_time_seconds=self.lap_seconds-0.35, incident_count=0,
            ambient_temp_c=19.8, track_temp_c=27.4-wetness*0.035,
            precipitation_pct=precipitation, track_wetness_pct=wetness, source="SIMULATED")
        cars = self._competitors(elapsed, lap, progress)
        return SimulationFrame(player, cars, self._events(elapsed, cars, wetness), self.scenario, phase)

    def _weather(self, elapsed):
        if self.scenario not in ("full_race", "rain_test"): return 0.0, 0.0, "dry"
        cycle = 180.0 if self.scenario == "rain_test" else 900.0
        phase = (elapsed % cycle) / cycle
        if phase < .35: return 2.0, 0.0, "dry"
        if phase < .55:
            ramp=(phase-.35)/.20; return 2+68*ramp, 15+70*ramp, "rain_building"
        if phase < .78:
            ramp=(phase-.55)/.23; return 70-48*ramp, 85-75*ramp, "wet"
        ramp=(phase-.78)/.22; return max(2,22-20*ramp), max(0,10-10*ramp), "drying"

    def _competitors(self, elapsed, player_lap, player_progress):
        specs=[("12","A. North","GT3",-.8,.2,52), ("27","M. Silva","GT3",1.4,-.1,51.5),
               ("44","J. Chen","GT3",3.8,.3,54), ("81","R. Keller","LMP2",-2.2,-.4,48),
               ("09","T. Martin","GT4",5.5,.7,56)]
        cars=[]
        for idx,(num,name,cls,base,delta,burn) in enumerate(specs):
            wave=.65*math.sin(elapsed/(8+idx*2)+idx); gap=base+wave
            pit_cycle=(elapsed+idx*29)%420; in_pit=pit_cycle<18 and elapsed>90
            if in_pit: gap += 22*(1-pit_cycle/18)
            cars.append(RaceCompetitor(num,name,cls,idx+1 if cls=="GT3" else 2,idx+1,
                max(1,player_lap),max(0,min(.999,player_progress-gap/self.lap_seconds)),gap,
                self.lap_seconds+delta+wave*.2,max(0,48-(elapsed/self.lap_seconds)*(burn/20)),
                in_pit,in_pit and pit_cycle<2))
        return cars

    def _events(self, elapsed, cars, wetness):
        events=[]
        ahead=min((c for c in cars if c.gap_to_player_seconds<0),key=lambda c:abs(c.gap_to_player_seconds),default=None)
        behind=min((c for c in cars if c.gap_to_player_seconds>0),key=lambda c:c.gap_to_player_seconds,default=None)
        if ahead and abs(ahead.gap_to_player_seconds)<1.2:
            events.append(RaceEvent("traffic_ahead",f"Car {ahead.car_number} ahead, {abs(ahead.gap_to_player_seconds):.1f} seconds.",2))
        if behind and behind.gap_to_player_seconds<1:
            events.append(RaceEvent("traffic_behind",f"Car {behind.car_number} behind, {behind.gap_to_player_seconds:.1f} seconds.",2))
        if self.scenario in ("full_race","overlap_test"):
            window=elapsed%70
            if 18<=window<27: events.append(RaceEvent("left_overlap","Car alongside on the left.",3))
            elif 42<=window<51: events.append(RaceEvent("right_overlap","Car alongside on the right.",3))
            elif 27<=window<29 or 51<=window<53: events.append(RaceEvent("clear","Track clear alongside.",2))
        if self.scenario in ("full_race","rain_test") and wetness>35:
            events.append(RaceEvent("wet_track","Track conditions are wet; grip may be reduced.",2))
        if any(c.pitting_this_lap for c in cars):
            events.append(RaceEvent("competitor_pit","A competitor is entering pit lane.",1))
        return events
