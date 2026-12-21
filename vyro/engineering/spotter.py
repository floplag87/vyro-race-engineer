"""Deterministic safety spotter; no LLM or speech-recognition dependency."""
from dataclasses import dataclass
from vyro.telemetry.models import SimulationFrame

@dataclass
class SpotterCall:
    text: str
    priority: int
    event_kind: str

class DeterministicSpotter:
    PRIORITY = {"left_overlap": 100, "right_overlap": 100, "traffic_ahead": 70,
                "traffic_behind": 65, "wet_track": 50, "clear": 40, "competitor_pit": 20}

    def evaluate(self, frame: SimulationFrame):
        calls = [SpotterCall(e.message, self.PRIORITY.get(e.kind, e.priority), e.kind)
                 for e in frame.events]
        return sorted(calls, key=lambda c: c.priority, reverse=True)

    def primary_call(self, frame: SimulationFrame):
        calls = self.evaluate(frame)
        return calls[0] if calls else None
