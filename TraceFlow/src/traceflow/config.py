from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class TraceFlowConfig:
    enabled: bool = True
    capture_exception_message: bool = False
    max_events: int | None = None

    def __post_init__(self):
        if self.max_events is not None:
            if type(self.max_events) is not int:
                raise TypeError("max_event must be an int or None")

            if self.max_events <= 0:
                raise ValueError("max_event must be greater than zero")
            