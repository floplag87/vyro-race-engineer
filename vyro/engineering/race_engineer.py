"""Deterministic natural-language race answers; local and dependency-free."""
from __future__ import annotations
from vyro.telemetry.models import RaceCompetitor, TelemetryMetrics, TelemetrySnapshot

class RaceEngineer:
    def answer(self, query: str, player: TelemetrySnapshot, metrics: TelemetryMetrics,
               competitors: list[RaceCompetitor] | None = None) -> str:
        q=query.lower().strip(); cars=competitors or []
        ahead=min((c for c in cars if c.gap_to_player_seconds<0),key=lambda c:abs(c.gap_to_player_seconds),default=None)
        behind=min((c for c in cars if c.gap_to_player_seconds>0),key=lambda c:c.gap_to_player_seconds,default=None)
        if any(t in q for t in ("behind","chasing","car back","rear")):
            if behind is None: return "I don't have a car-behind reading in the available telemetry."
            return f"Car {behind.car_number}, {behind.driver_name}, is {behind.gap_to_player_seconds:.1f} seconds behind. Their modeled lap pace is {behind.relative_lap_time_seconds:.1f} seconds."
        if any(t in q for t in ("ahead","in front","car in front","catch")):
            if ahead is None: return "I don't have a car-ahead reading in the available telemetry."
            return f"Car {ahead.car_number}, {ahead.driver_name}, is {abs(ahead.gap_to_player_seconds):.1f} seconds ahead. Their modeled lap pace is {ahead.relative_lap_time_seconds:.1f} seconds."
        if "pace" in q:
            if metrics.average_lap_seconds is None: return "I'm still collecting completed laps before I can establish your average pace."
            response=f"Your average pace is {metrics.average_lap_seconds:.2f} seconds per lap"
            if ahead:
                delta=metrics.average_lap_seconds-ahead.relative_lap_time_seconds
                response+=f". The nearest car ahead is {abs(ahead.gap_to_player_seconds):.1f} seconds up the road and is {abs(delta):.2f} seconds {'slower' if delta<0 else 'faster'} per lap in this model"
            if behind:
                delta=metrics.average_lap_seconds-behind.relative_lap_time_seconds
                response+=f". The nearest car behind is {behind.gap_to_player_seconds:.1f} seconds back and is {abs(delta):.2f} seconds {'slower' if delta>0 else 'faster'} per lap."
            else: response+="."
            return response
        if "fuel" in q or "laps" in q:
            if metrics.fuel_laps_remaining is None: return "Fuel range is not established yet; I need a measured fuel-per-lap sample."
            return f"At the measured burn rate, you have approximately {metrics.fuel_laps_remaining:.1f} laps of fuel remaining."
        if "position" in q or "place" in q: return f"Your current reported position is {player.position if player.position is not None else 'unavailable'}."
        if any(t in q for t in ("weather","rain","wet")):
            if player.track_wetness_pct is None and player.precipitation_pct is None: return "Simulator weather data is not available in this telemetry source."
            wet=f"{player.track_wetness_pct:.0f}% track wetness" if player.track_wetness_pct is not None else "track wetness unavailable"
            rain=f"{player.precipitation_pct:.0f}% precipitation" if player.precipitation_pct is not None else "precipitation unavailable"
            return f"Current simulator conditions: {wet}; {rain}. This is current state, not a forecast."
        return "I can report pace, the nearest car ahead or behind, fuel range, position and current simulator weather. Ask me one of those."
