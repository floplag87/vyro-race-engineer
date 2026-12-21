# VYRO Product Specification

## Product
VYRO is a Windows 11 desktop AI race engineering application for iRacing, designed to operate fully offline for core functionality.

## Core architecture
- Python desktop shell using PySide6.
- iRacing shared-memory SDK integration through pyirsdk.
- Shared telemetry engine for all modules.
- SQLite local storage; Pandas for analytics.
- Local AI runtime (llama.cpp or equivalent), selected for AMD, NVIDIA and CPU-only systems.
- Offline speech recognition and TTS.
- HTML/CSS/JS overlays with a local OBS browser-source server.
- Windows packaging and installer.

## AI Race Engineer
Two distinct crew personalities: a spotter and an engineer. Initial example names are Bruno (spotter) and Gustavo (engineer). Drivers can address either by name; query routing must recognize names and aliases.

Spotter responsibilities:
- Left/right/clear, overlap and proximity calls.
- Traffic, approaching/falling-back cars and multiclass awareness.
- Deterministic, low-latency safety calls independent of LLM/STT.

Engineer responsibilities:
- Class and overall position, gaps, leader location and relative pace.
- Fuel remaining, consumption, laps-to-go and pit windows.
- Vehicle/tire condition and incidents where telemetry exposes them.
- Strategy questions answered with deterministic calculations where possible.

Voice requirements:
- Fully offline STT and TTS.
- Separate voice, personality, volume, speed and verbosity controls.
- Wake-name recognition, push-to-talk, aliases and pronunciation training.
- Custom names for drivers, teams, cars and manufacturers.

## Weather and strategy
Use simulator weather only. Distinguish current conditions from explicit simulator forecast data. Never invent rain probabilities or ETAs.

Strategy calculations include fuel-to-finish, pit windows, undercut/overcut, pit loss, stint extension, tire pace deltas, rival stops, weather and track-position effects. Display assumptions and uncertainty.

## Performance Lab
Store session history and compare only reasonably matched car/track/configuration/conditions. Initial scoring weights are pace 30%, consistency 20%, racecraft 15%, braking/cornering 15%, incident avoidance 10%, race execution 10%; calibrate with testing. Avoid penalizing traffic or incidents outside driver control.

## Overlay Studio
Custom widgets, drag/drop layouts, styling, transparency, scaling, event/car packages, separate driver and broadcast outputs, and offline OBS browser source.

## Driver & Team Hub
Individual profiles by default. Optional team sharing via local network and manual export/import. No cloud dependency.

## Constraints
Validate every telemetry field against the actual SDK. Mark unavailable or inferred values clearly. Do not promise data the SDK does not expose.