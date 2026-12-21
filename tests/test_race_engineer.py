from vyro.engineering.race_engineer import RaceEngineer
from vyro.telemetry.models import RaceCompetitor, TelemetryMetrics, TelemetrySnapshot

def metrics():
    return TelemetryMetrics(100.0, 99.0, 0.5, 2.5, 8.0, 5)

def cars():
    return [RaceCompetitor("17","Ahead Driver","GT3",1,1,5,.5,-2.0,99.5,20),
            RaceCompetitor("28","Behind Driver","GT3",3,3,5,.5,1.2,101.0,20)]

def test_answers_nearest_car_behind():
    answer=RaceEngineer().answer("what is my gap to the car behind?",TelemetrySnapshot(),metrics(),cars())
    assert "Behind Driver" in answer and "1.2 seconds behind" in answer

def test_answers_pace_with_relative_context():
    answer=RaceEngineer().answer("how is my pace?",TelemetrySnapshot(),metrics(),cars())
    assert "100.00 seconds" in answer and "car ahead" in answer and "car behind" in answer

def test_does_not_invent_fuel_range():
    m=TelemetryMetrics(None,None,None,None,None,0)
    assert "not established" in RaceEngineer().answer("fuel remaining?",TelemetrySnapshot(),m,[])


def test_pace_labels_behind_car_correctly():
    answer=RaceEngineer().answer("how is my pace?",TelemetrySnapshot(),metrics(),cars())
    assert "car behind is 1.2 seconds back and is 1.00 seconds slower" in answer
