# Changelog

## 0.3.0 — VYRO simulated engineering core
- Rebranded project and Python package as VYRO.
- Added simulated telemetry as the default development source.
- Added rolling lap pace, best lap, consistency and observed fuel-per-lap metrics.
- Added weather provenance-aware display.
- Added early strategy calculator with explicit limitations.
- Added separately named spotter and race engineer profiles with typed name routing.
- Added unit tests for analytics, strategy, weather and crew routing.

## 0.4.0 — Simulated Race Environment
- Added a five-car multi-class synthetic field (GT3, LMP2 and GT4).
- Added evolving relative gaps, pace variation and simulated competitor pit activity.
- Added dry/rain-building/wet/drying weather phases for repeatable scenario testing.
- Added deterministic spotter event prioritization for left/right overlap, traffic, wet conditions and pit activity.
- Integrated competitor and spotter information into the desktop dashboard when using the simulation adapter.
- Added four simulation/spotter tests.

## 0.5.0 — Deterministic crew intelligence
- Corrected relative pace wording for the car behind.
- Added deterministic Gustavo race Q&A using player telemetry and simulated competitor gaps.
- Connected Bruno's named route to deterministic spotter calls.
- Added competitor-relative pace/gap answers and explicit handling for unavailable fuel estimates.
- Added three race-engineer tests; total suite: 12 passing.

## 0.6.0 — Strategy and fuel reliability (in progress)
- Added explicit fuel-to-finish, fuel shortfall, fuel-laps-available and pit-window fields to strategy results.
- Added validation for non-finite values, negative fuel/reserves, invalid lap times and impossible competitor pit-lap inputs.
- Clarified pit-lap feasibility as fuel needed to reach pit commitment plus configured reserve.
- Strategy recommendation distinguishes a no-stop-to-finish fuel case from a required-stop case.
- Added regression coverage for reserve boundaries, zero fuel, no-stop-to-finish and invalid inputs.
- Local validation: 16 automated tests passing; Python compilation successful.
