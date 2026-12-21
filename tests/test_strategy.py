from vyro.engineering.strategy import StrategyEngine
from vyro.telemetry.models import StrategyInputs
def test_strategy_options_and_under_cut():
    x=StrategyInputs(current_lap=10,total_laps=30,fuel_liters=15,fuel_per_lap=2.5,pit_loss_seconds=25,current_lap_time_seconds=100,fresh_tire_gain_seconds=.8,target_gap_seconds=2,target_lap_time_seconds=101,competitor_expected_pit_lap=15,fuel_reserve_laps=1)
    r=StrategyEngine().calculate(x)
    assert r.latest_safe_pit_lap==15 and r.options
    assert all(o.pit_lap<15 for o in r.options if o.label=="Undercut candidate")
