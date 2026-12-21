from dataclasses import dataclass
import re
@dataclass
class CrewProfile:
    spotter_name:str="Bruno"
    engineer_name:str="Gustavo"
    spotter_voice:str="default"
    engineer_voice:str="default"
    require_name:bool=True
class CrewRouter:
    """Small deterministic wake-name router; full local ASR is a later milestone."""
    def __init__(self,profile:CrewProfile): self.profile=profile
    def route(self,utterance:str):
        text=utterance.strip()
        for role,name in (("spotter",self.profile.spotter_name),("engineer",self.profile.engineer_name)):
            if name and re.match(rf"^{re.escape(name)}\b[,:]?$",text,re.I): return role,""
            if name and re.match(rf"^{re.escape(name)}\b\s*[, :]\s*",text,re.I):
                return role,re.sub(rf"^{re.escape(name)}\b\s*[, :]\s*","",text,count=1,flags=re.I)
        if not self.profile.require_name and text: return "engineer",text
        return None,text
