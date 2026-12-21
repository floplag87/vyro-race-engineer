# VYRO Development Plan

## Baseline: 0.3.0
Prototype shell, simulated telemetry, dashboard, initial pace/fuel/weather/strategy calculations, crew identity routing and four passing automated tests. Live iRacing testing remains outstanding.

## Milestone 1 — Telemetry foundation
- Validate SDK connection, variable names, units and update rates.
- Identify session, track/configuration, car, class and driver.
- Normalize telemetry into shared models.
- Add SQLite session storage and telemetry recording/replay.
- Keep simulator mode available for development without iRacing.

## Milestone 2 — Deterministic race engineer
- Relative gaps, nearby cars, position battles and multiclass traffic.
- Safety spotter states: left, right, overlap and clear.
- Fuel consumption, remaining laps and pit-window calculations.
- Pace trends, incidents and race progress.
- Unit tests for boundaries, missing data and noisy telemetry.

## Milestone 3 — Local AI and voice
- Local inference with AMD/NVIDIA/CPU runtime selection.
- Offline speech recognition and TTS.
- Independently configured Bruno and Gustavo voices/personas.
- Name-addressed question routing and pronunciation support.
- Keep spotter safety calls deterministic and higher priority than conversation.

## Milestone 4 — Overlay Studio
- Customizable widgets and layouts.
- Resolution scaling, transparency and visibility controls.
- Separate driver and broadcast/OBS output.
- Offline local browser-source server.

## Milestone 5 — Performance Lab
- Session history, clean-lap pace, sectors, consistency and race execution.
- Matching-condition comparisons and transparent scoring.
- Account for traffic and external incidents.

## Milestone 6 — Driver & Team Hub and release
- Driver profiles and optional team sharing.
- Local-network sync plus manual export/import.
- Windows installer, logging, recovery and hardware compatibility tests.

## Immediate simulated telemetry work
Before live testing is available, expand the simulator with multiple competitors of differing pace, relative gaps, overlap scenarios, multiclass traffic, pit stops and pit loss, variable fuel consumption, weather/wetness transitions and rival pit-window behavior. Use repeatable scenario fixtures to test the spotter and engineer.
