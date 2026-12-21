# VYRO — AI Race Engineer

VYRO is an offline-first Windows race engineering platform for iRacing. Its core design separates deterministic telemetry and safety-critical spotter logic from conversational AI.

## Current baseline

**Development version:** 0.3.0  
**Platform target:** Windows 11  
**Status:** Early prototype; simulated telemetry available; live iRacing integration not yet validated.

### Included prototype capabilities
- PySide6 desktop application shell
- Simulated telemetry dashboard
- Lap pace and consistency calculations
- Fuel-use estimation and initial pit strategy calculations
- Simulator weather reporting
- Separate configurable spotter and engineer identities (Bruno and Gustavo defaults)
- Typed crew-name routing
- Initial automated tests

### Test status
The 0.3.0 source was run locally with `python -m pytest -q`: **4 tests passed**.

## Development principles
- Offline operation for core functionality; no cloud dependency.
- AMD, NVIDIA and CPU-only hardware support; do not assume CUDA.
- Deterministic calculations for quantitative strategy.
- Safety spotter logic must not depend on LLM or speech-recognition latency.
- Report only simulator weather data actually exposed by the SDK; never invent forecasts.
- Preserve uncertainty and assumptions in strategy projections.

## Planned milestones
1. Telemetry foundation, SDK validation, recording and local database.
2. Deterministic race engineer and safety spotter.
3. Offline AI conversation, speech recognition and speech synthesis.
4. Overlay Studio and OBS browser source.
5. Performance Lab and driver history.
6. Team Hub, packaging and validation.

## Getting started
See [DEVELOPMENT_PLAN.md](DEVELOPMENT_PLAN.md) and [PRODUCT_SPEC.md](PRODUCT_SPEC.md). The 0.3.0 prototype archive and complete source should be retained as the initial development baseline.
