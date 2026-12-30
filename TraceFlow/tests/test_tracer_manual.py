import pytest

from traceflow.config import TraceFlowConfig
from traceflow.storage.memory import MemoryStorage
from traceflow.tracing.tracer import Tracer


def test_tracer_error():
    config = TraceFlowConfig(capture_exception_message=True)
    storage = MemoryStorage(config)
    tracer = Tracer(config, storage)

    @tracer.trace
    def divide():
        return 10 / 0

    with pytest.raises(ZeroDivisionError):
        divide()

    events = storage.get_events()
    assert len(events) == 1
    for i in events:
        assert i.status == "error"
        # print(events[0].status) == i.status
        assert i.function_name == "test_tracer_error.<locals>.divide"
        assert i.exception_type == "ZeroDivisionError"
        assert i.exception_message == "division by zero"
    print(events)


def test_tracer_success():
    config = TraceFlowConfig()
    storage = MemoryStorage(config)
    tracer = Tracer(config, storage)

    @tracer.trace
    def calculate():
        return 2 + 2

    calculate()
    events = storage.get_events()
    for i in events:
        assert i.exception_type == None
        assert i.exception_message == None


def test_tracer_first_func_error():
    config = TraceFlowConfig()
    storage = MemoryStorage(config)
    tracer = Tracer(config, storage)

    @tracer.trace
    def zero_div():
        return 10 / 0

    pytest.raises(ZeroDivisionError)


def test_tracer_preserves_original_exception_when_storage_fails():
    class BrokenStorage:
        def add_event(self, event):
            raise RuntimeError("Error in storage!")

    config = TraceFlowConfig()
    storage = BrokenStorage()
    tracer = Tracer(config, storage)

    @tracer.trace
    def divide():
        return 10 / 0

    with pytest.raises(ZeroDivisionError):
        divide()
