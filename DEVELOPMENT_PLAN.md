# VYRO Development Plan

## Completed baseline — 0.3.0
Initial desktop shell, simulated telemetry, dashboard, first-pass pace/fuel/weather/strategy calculations, crew identities and four passing tests.

## Completed milestone — 0.4.0: Simulated race environment
- Five synthetic competitors across GT3, LMP2 and GT4.
- Evolving relative gaps and pace differences.
- Pit activity, fuel use and weather/wetness transitions.
- Repeatable left/right overlap windows.
- Deterministic spotter event priority.
- Dashboard competitor and spotter display.

## Completed milestone — 0.5.0: Deterministic crew intelligence
- Named Bruno questions route to deterministic spotter calls.
- Named Gustavo questions can query pace, nearest car ahead/behind, fuel range, position and current simulator weather.
- Added tests for relative answers and unavailable fuel data.
- Current automated suite at milestone completion: 12 passing tests.

## Active milestone — 0.6.0: Strategy and race-state reliability
- [x] Add explicit fuel-to-finish, fuel-shortfall and pit-window calculations with assumptions.
- [x] Test fuel-reserve boundaries, zero-fuel behavior and invalid numeric inputs.
- [ ] Validate refueling and lap-boundary semantics against recorded iRacing sessions.
- [ ] Improve relative gap/pace trend calculations and class-aware filtering.
- [ ] Add repeatable scenario controls (dry, rain, overlap, pit traffic, fuel-critical).
- [ ] Add telemetry recording/replay fixtures for regression tests.

## Later milestones
1. Live iRacing SDK validation and normalized session/class/driver data.
2. Offline AI conversation, local STT and TTS; separate Bruno/Gustavo voices and pronunciations.
3. Overlay Studio with separate driver and OBS outputs.
4. Performance Lab with condition-matched session history.
5. Driver & Team Hub, local-network/manual sharing, Windows packaging and compatibility testing.

## Guardrails
- Safety spotter logic remains deterministic and higher priority than conversational AI.
- Never invent unavailable telemetry or weather forecasts.
- Keep quantitative calculations deterministic where possible and show assumptions/uncertainty.
- Support AMD, NVIDIA and CPU-only systems; avoid CUDA-only assumptions.
- Simulation data is for software testing, not real race-performance validation.
