# VYRO — AI Race Engineer

VYRO is an offline-first Windows desktop race engineering platform for iRacing. Safety-critical spotter logic and quantitative calculations are deterministic; conversational AI is a separate layer.

## Current baseline: Development 0.6.0 (strategy milestone in progress)

- PySide6 Windows desktop dashboard.
- Simulated GT3/multiclass field with five opponents, evolving gaps, pit activity and weather transitions.
- Deterministic Bruno spotter calls with overlap warnings prioritized above routine events.
- Deterministic Gustavo race Q&A for pace, nearest car ahead/behind, fuel range, position and current simulator weather.
- Rolling lap pace, consistency and measured fuel-consumption estimates.
- Strategy engine reports fuel-to-finish, fuel shortfall, fuel range and reserve-aware pit windows.
- Strategy inputs reject invalid/non-finite values and expose assumptions; undercut estimates remain preliminary.
- Defensive iRacing SDK adapter awaiting validation in a live session.
- Optional local TTS via pyttsx3; offline speech recognition and local LLM are not yet integrated.

## Tests

Run `python -m pytest -q`. Current local result: **16 tests passed**. Python modules also compile with `python -m compileall -q vyro tests`.

## Windows setup

1. Install Python 3.11 or newer.
2. Open PowerShell in the extracted project folder.
3. Create a virtual environment: `py -3.11 -m venv .venv`
4. Activate it: `..venv\Scripts\Activate.ps1`
5. Install: `python -m pip install -e .[dev]`
6. Run tests: `python -m pytest -q`
7. Launch: `python -m vyro` or run `run_vyro.ps1`.

The dashboard defaults to simulated mode. Dependency installation requires packages or an offline wheelhouse; the app's core telemetry calculations do not require cloud access.

## Important limitations

- Simulation values are synthetic and are not suitable for race-performance validation.
- Live SDK fields and class-relative data need validation in actual iRacing sessions.
- Crew questions are currently typed; local speech recognition and a local LLM are future work.
- Voice output is optional and uses the host's local TTS engine.
- Strategy still needs recorded-session validation and calibrated pit loss, tire deltas and reliable competitor data before use in competition.
- Weather reports simulator state only and never invents a forecast.
- No production installer, Overlay Studio, Performance Lab or Team Hub yet.

## Architecture principles

Support AMD, NVIDIA and CPU-only systems without CUDA-only assumptions. Keep safety spotter calls independent of LLM/STT latency. Store data locally and make team sharing optional.

## Brand identity

VYRO uses a clean motorsport-engineering identity built around VYRO Navy (`#0D1B2A`), VYRO Red (`#E10600`), VYRO Gray (`#D9DDE3`) and VYRO White (`#F8FAFC`). The desktop dashboard uses the dark navy/red theme. Reusable SVG logo variants and usage rules are in [BRAND_GUIDE.md](BRAND_GUIDE.md) and [assets/branding](assets/branding/).
