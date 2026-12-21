from dataclasses import dataclass
@dataclass
class Settings:
    simulated_telemetry: bool = True
    telemetry_poll_ms: int = 250
    voice_enabled: bool = False
    voice_rate: int = 180
SETTINGS = Settings()
