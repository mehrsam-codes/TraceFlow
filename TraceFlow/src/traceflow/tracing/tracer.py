from collections.abc import Callable
from datetime import datetime, timezone
from functools import wraps
from time import perf_counter_ns
from typing import ParamSpec, TypeVar
from uuid import uuid4

from traceflow.config import TraceFlowConfig
from traceflow.events import ExecutionEvent
from traceflow.storage.memory import MemoryStorage

P = ParamSpec("P")
R = TypeVar("R")


class Tracer:
    def __init__(
        self,
        config: TraceFlowConfig,
        storage: MemoryStorage,
    ):
        self._config = config
        self._storage = storage

    def trace(self, func: Callable[P, R]) -> Callable[P, R]:

        @wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            if not self._config.enabled:
                return func(*args, **kwargs)

            started_at = datetime.now(timezone.utc)
            start_time = perf_counter_ns()

            exception_message = None
            exception_type = None
            status = "success"
            function_failed = False
            try:
                result = func(*args, **kwargs)
                status = "success"
                return result

            except BaseException as exc:
                status = "error"
                exception_type = type(exc).__name__
                function_failed = True

                if self._config.capture_exception_message:
                    exception_message = str(exc)

                raise

            finally:
                duration_ns = perf_counter_ns() - start_time
                event = ExecutionEvent(
                    event_id=uuid4(),
                    function_name=func.__qualname__,
                    module_name=func.__module__,
                    status=status,
                    duration_ns=duration_ns,
                    started_at=started_at,
                    exception_type=exception_type,
                    exception_message=exception_message,
                )
                try:
                    self._storage.add_event(event)
                except Exception:
                    if function_failed:
                        pass
                    else:
                        raise

        return wrapper
