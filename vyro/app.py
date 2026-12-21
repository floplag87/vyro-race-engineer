import sys
from PySide6.QtCore import QTimer, Qt
from PySide6.QtWidgets import QApplication,QMainWindow,QWidget,QLabel,QPushButton,QVBoxLayout,QHBoxLayout,QGridLayout,QFrame,QGroupBox,QLineEdit,QCheckBox
from vyro.config import SETTINGS
from vyro.telemetry.simulator import SimulatedTelemetry
from vyro.telemetry.iracing import IRacingTelemetry
from vyro.engineering.intelligence import TelemetryIntelligence
from vyro.engineering.weather import WeatherEngine
from vyro.engineering.spotter import DeterministicSpotter
from vyro.engineering.race_engineer import RaceEngineer
from vyro.voice.crew import CrewProfile,CrewRouter
from vyro.voice.speaker import Speaker
STYLE='''QMainWindow,QWidget{background:#0D1B2A;color:#F8FAFC;font-family:Segoe UI} QLabel#muted{color:#AAB7C5;font-size:11px} QLabel#value{font-size:22px;font-weight:700;color:#F8FAFC} QFrame#panel,QGroupBox{background:#142334;border:1px solid #2B3D50;border-radius:8px;margin-top:7px;padding:8px} QPushButton{background:#E10600;color:#F8FAFC;border:0;padding:9px 14px;border-radius:5px;font-weight:700} QPushButton:hover{background:#B80500} QLineEdit{background:#0A1420;color:#F8FAFC;border:1px solid #2B3D50;padding:7px;border-radius:5px} QCheckBox{color:#D9DDE3}'''
class Metric(QFrame):
    def __init__(self,title):
        super().__init__(); self.setObjectName('panel'); l=QVBoxLayout(self); c=QLabel(title.upper()); c.setObjectName('muted'); self.value=QLabel('—'); self.value.setObjectName('value'); l.addWidget(c); l.addWidget(self.value)
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__(); self.setWindowTitle('VYRO — Race Engineer'); self.resize(1120,760)
        self.telemetry=SimulatedTelemetry() if SETTINGS.simulated_telemetry else IRacingTelemetry(); self.intel=TelemetryIntelligence(); self.weather=WeatherEngine(); self.spotter_engine=DeterministicSpotter(); self.race_engineer=RaceEngineer(); self.current_frame=None; self.current_metrics=None; self.speaker=Speaker(SETTINGS.voice_enabled,SETTINGS.voice_rate)
        self.profile=CrewProfile(); self.router=CrewRouter(self.profile)
        root=QWidget(); self.setCentralWidget(root); outer=QVBoxLayout(root)
        head=QHBoxLayout(); logo=QLabel("<span style='color:#E10600'>VYRO</span> <span style='font-size:13px;letter-spacing:3px'>RACE ENGINEER</span>"); logo.setTextFormat(Qt.RichText); logo.setStyleSheet('font-size:29px;font-weight:900'); head.addWidget(logo); head.addStretch(); self.status=QLabel('● SIMULATED TELEMETRY'); self.status.setStyleSheet('color:#65d995;font-weight:700'); head.addWidget(self.status); outer.addLayout(head)
        self.session=QLabel('Synthetic session for development and testing'); self.session.setObjectName('muted'); outer.addWidget(self.session)
        grid=QGridLayout(); self.metrics={k:Metric(v) for k,v in [('speed','Speed'),('gear','Gear'),('rpm','RPM'),('fuel','Fuel'),('lap','Lap'),('position','Position'),('pace','Average pace'),('consistency','Consistency'),('fuel_laps','Fuel laps'),('fuel_finish','Fuel to finish'),('fuel_shortfall','Fuel shortfall')]}
        for i,m in enumerate(self.metrics.values()): grid.addWidget(m,i//3,i%3)
        outer.addLayout(grid)
        bottom=QGridLayout(); w=QGroupBox('WEATHER INTELLIGENCE'); wl=QVBoxLayout(w); self.weather_text=QLabel('Waiting for simulator conditions'); self.weather_text.setWordWrap(True); wl.addWidget(self.weather_text); bottom.addWidget(w,0,0)
        e=QGroupBox('PERSONALIZED RACE CREW'); el=QVBoxLayout(e); row=QHBoxLayout(); self.spotter=QLineEdit(self.profile.spotter_name); self.engineer=QLineEdit(self.profile.engineer_name); row.addWidget(QLabel('Spotter')); row.addWidget(self.spotter); row.addWidget(QLabel('Engineer')); row.addWidget(self.engineer); el.addLayout(row); self.name_required=QCheckBox('Require crew name before routing voice questions'); self.name_required.setChecked(True); el.addWidget(self.name_required); bottom.addWidget(e,0,1)
        outer.addLayout(bottom)
        race=QGroupBox('LIVE SIMULATION — COMPETITORS & SPOTTER'); race_layout=QVBoxLayout(race); self.spotter_call=QLabel('Spotter standing by'); self.spotter_call.setWordWrap(True); self.competitors=QLabel('Waiting for competitor telemetry'); self.competitors.setWordWrap(True); race_layout.addWidget(self.spotter_call); race_layout.addWidget(self.competitors); outer.addWidget(race)
        radio=QGroupBox('RACE ENGINEER RADIO — SIMULATED INPUT'); rl=QVBoxLayout(radio); self.question=QLineEdit(); self.question.setPlaceholderText('Try: Gustavo, how is my pace?'); ask=QPushButton('ROUTE QUESTION'); ask.clicked.connect(self.route_question); self.answer=QLabel('Crew standing by. Local speech synthesis is optional and disabled by default.'); self.answer.setWordWrap(True); rl.addWidget(self.question); rl.addWidget(ask); rl.addWidget(self.answer); outer.addWidget(radio)
        self.timer=QTimer(self); self.timer.timeout.connect(self.tick); self.timer.start(SETTINGS.telemetry_poll_ms)
    def route_question(self):
        self.profile.spotter_name=self.spotter.text().strip() or 'Spotter'; self.profile.engineer_name=self.engineer.text().strip() or 'Engineer'; self.profile.require_name=self.name_required.isChecked(); self.router=CrewRouter(self.profile)
        role,query=self.router.route(self.question.text())
        if role is None: self.answer.setText('No crew name recognized. Address your spotter or race engineer by name.'); return
        if role=='spotter':
            call=self.spotter_engine.primary_call(self.current_frame) if self.current_frame is not None else None
            response=f"{self.profile.spotter_name}: {call.text if call else 'No immediate proximity warning is available.'}"
        elif self.current_frame is not None and self.current_metrics is not None:
            response=f"{self.profile.engineer_name}: {self.race_engineer.answer(query,self.current_frame.player,self.current_metrics,self.current_frame.competitors)}"
        elif self.current_metrics is not None:
            response=f"{self.profile.engineer_name}: {self.race_engineer.answer(query,self.current_snapshot,self.current_metrics,[])}"
        else: response=f"{self.profile.engineer_name}: Telemetry is not available yet."
        self.answer.setText(response)
        if self.speaker.engine: self.speaker.say(response)
    def tick(self):
        frame=self.telemetry.read_frame() if hasattr(self.telemetry,'read_frame') else None; s=frame.player if frame is not None else self.telemetry.read(); m=self.intel.update(s); self.current_frame=frame; self.current_snapshot=s; self.current_metrics=m
        self.session.setText(f'{s.session_name} | {s.track_name} | {s.car_name}')
        vals={'speed':f'{s.speed_kph:.0f} km/h' if s.speed_kph is not None else '—','gear':s.gear,'rpm':f'{s.rpm:,}' if s.rpm is not None else '—','fuel':f'{s.fuel_liters:.1f} L' if s.fuel_liters is not None else '—','lap':s.lap,'position':s.position,'pace':f'{m.average_lap_seconds:.2f} s' if m.average_lap_seconds else 'Collecting','consistency':f'±{m.consistency_seconds:.2f} s' if m.consistency_seconds is not None else 'Collecting','fuel_laps':f'{m.fuel_laps_remaining:.1f}' if m.fuel_laps_remaining is not None else 'Collecting','fuel_finish':'—','fuel_shortfall':'—'}
        if s.lap is not None and s.total_laps is not None and m.fuel_per_lap is not None and s.fuel_liters is not None:
            required=max(0,s.total_laps-s.lap)*m.fuel_per_lap
            shortfall=max(0.0,required-s.fuel_liters)
            vals['fuel_finish']=f'{required:.1f} L'
            vals['fuel_shortfall']=f'{shortfall:.1f} L' if shortfall>0.05 else 'None modeled'
        for k,v in vals.items(): self.metrics[k].value.setText(str(v if v is not None else '—'))
        b=self.weather.evaluate(s); self.weather_text.setText(f'{b.summary}\nAmbient: {b.ambient} | Track: {b.track}\nRain: {b.rain}\n{b.note}')
        if frame is not None:
            call=self.spotter_engine.primary_call(frame); self.spotter_call.setText(f'SPOTTER: {call.text}' if call else 'SPOTTER: No immediate call')
            lines=[f'#{c.car_number} {c.driver_name} | {c.car_class} | {c.gap_to_player_seconds:+.1f}s'+(' | PIT' if c.in_pit_lane else '') for c in sorted(frame.competitors,key=lambda c:c.gap_to_player_seconds)]
            self.competitors.setText('\n'.join(lines)+f'\nWeather phase: {frame.weather_phase} | Scenario: {frame.scenario}')
def main():
    app=QApplication(sys.argv); app.setStyleSheet(STYLE); win=MainWindow(); win.show(); return app.exec()
