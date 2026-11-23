
from datetime import datetime, timezone
from functools import wraps
from time import perf_counter_ns
from typing import Callable, ParamSpec, TypeVar
from uuid import uuid4

from traceflow.config import TraceFlowConfig
from traceflow.events import ExecutionEvent
from traceflow.storage.memory import MemoryStorage


P = ParamSpec("P")
R = TypeVar("R")

class Tracer:
    def __init__(
            self,
            config:TraceFlowConfig,
            storage:MemoryStorage,
            ):
        self._conifg = config
        self._storage = storage
    
    def trace(self, func: Callable[P, R]) -> Callable[P, R]:

        @wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            if not self._config.enabled:
                return func(*args, **kwargs)

            started_at = datetime.now(timezone.utc)
            start_time = perf_counter_ns()

            try:
                result = func(*args, **kwargs)
                status = "success"
                exception_type = None
                exception_message = None

                return result

            except Exception as exc:
                status = "error"
                exception_type = type(exc).__name__

                if self._config.capture_exception_message:
                    exception_message = str(exc)

                raise

            finally:
                duration_ns = perf_counter_ns() - start_time


        return wrapper
