from dataclasses import dataclass
from typing import Optional
from vyro.telemetry.models import StrategyInputs,StrategyOption
@dataclass
class StrategyResult:
    latest_safe_pit_lap:int
    earliest_undercut_lap:Optional[int]
    options:list[StrategyOption]
    recommendation:str
    assumptions:list[str]
class StrategyEngine:
    """Transparent first-pass strategy model; estimates are never presented as facts."""
    def calculate(self,x:StrategyInputs)->StrategyResult:
        if x.current_lap<1 or x.total_laps<x.current_lap or x.fuel_per_lap<=0 or x.pit_loss_seconds<0: raise ValueError("Invalid strategy inputs")
        fuel_laps=x.fuel_liters/x.fuel_per_lap
        latest=max(x.current_lap,int(x.current_lap+fuel_laps-x.fuel_reserve_laps)); options=[]
        last=min(x.total_laps,x.current_lap+int(fuel_laps))
        for lap in range(x.current_lap,last+1):
            fuel_to_stop=lap-x.current_lap; feasible=fuel_laps>=fuel_to_stop+x.fuel_reserve_laps
            after=max(0,x.total_laps-lap); gain=after*max(0.,x.fresh_tire_gain_seconds)-x.pit_loss_seconds
            projected=None
            if x.target_gap_seconds is not None and x.target_lap_time_seconds is not None:
                relative=x.target_lap_time_seconds-(x.current_lap_time_seconds-max(0.,x.fresh_tire_gain_seconds))
                projected=x.target_gap_seconds+x.pit_loss_seconds-after*relative
            label="Undercut candidate" if x.competitor_expected_pit_lap and lap<x.competitor_expected_pit_lap else "Alternative stop"
            options.append(StrategyOption(lap,gain,projected,feasible,label))
        under=[o.pit_lap for o in options if o.feasible and o.label=="Undercut candidate" and o.projected_gap_seconds is not None and o.projected_gap_seconds<=0]
        feasible=[o for o in options if o.feasible]
        rec="No modeled pit lap meets the configured fuel reserve." if not feasible else f"Lap {max(feasible,key=lambda o:o.expected_net_gain_seconds).pit_lap} is the best modeled option ({max(feasible,key=lambda o:o.expected_net_gain_seconds).expected_net_gain_seconds:+.1f}s estimated net gain)."
        return StrategyResult(latest,min(under) if under else None,options,rec,["Fixed pit-lane time loss supplied by user or calibrated data.","Fresh-tire pace benefit is an input assumption, not a measured guarantee.","Traffic, tire warm-up, damage, cautions and changing weather are not yet simulated.","Competitor pit timing and pace must be supplied or learned before an undercut can be predicted."])
