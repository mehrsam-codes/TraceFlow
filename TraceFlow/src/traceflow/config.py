from dataclasses import dataclass 

@dataclass(frozen=True , slots=True)
class TraceFlowConfig:
    enable = bool = True
    capture_exception_message = bool = False
    max_events : int | None = None