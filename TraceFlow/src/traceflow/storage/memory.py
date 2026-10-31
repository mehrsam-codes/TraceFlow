
from collections import deque

from traceflow.config import TraceFlowConfig
from traceflow.events import ExecutionEvent


class MemoryStorage:

    def __init__(self, config: TraceFlowConfig):
        self._events = deque(maxlen=config.max_events)
        self._dropped_events = 0

    def add_event(self, event: ExecutionEvent) -> None:
        if not isinstance(event, ExecutionEvent):
            raise TypeError("event must be an ExecutionEvent")

        if self._events.maxlen is not None:
            if len(self._events) == self._events.maxlen:
                self._dropped_events += 1

        self._events.append(event)

    def get_events(self) -> tuple[ExecutionEvent, ...]:
        return tuple(self._events)

    def clear(self) -> None:
        self._events.clear()

    @property
    def dropped_events(self) -> int:
        return self._dropped_events
