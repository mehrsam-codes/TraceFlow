from datetime import datetime, timezone
from uuid import uuid4

from traceflow.config import TraceFlowConfig
from traceflow.events import ExecutionEvent
from traceflow.storage.memory import MemoryStorage


def create_event(name: str) -> ExecutionEvent:
    return ExecutionEvent(
        event_id=uuid4(),
        function_name=name,
        module_name="test_module",
        status="success",
        duration_ns=1000,
        started_at=datetime.now(timezone.utc),
    )


print("Starting MemoryStorage Tests...")

# Test 1: Create storage
config = TraceFlowConfig(max_events=3)
storage = MemoryStorage(config)

assert storage.get_events() == ()
print("Test 1 passed: Storage created")

# Test 2: Add events
storage.add_event(create_event("function_1"))
storage.add_event(create_event("function_2"))

assert len(storage.get_events()) == 2
print("Test 2 passed: Events added")

# Test 3: Capacity limit
storage.add_event(create_event("function_3"))
storage.add_event(create_event("function_4"))

events = storage.get_events()

assert len(events) == 3
assert events[0].function_name == "function_2"
assert storage.dropped_events == 1

print("Test 3 passed: Oldest event removed")

# Test 4: Invalid event
try:
    storage.add_event("not an event")
except TypeError:
    print("Test 4 passed: Invalid event rejected")
else:
    raise AssertionError("Invalid event was accepted")

# Test 5: Clear storage
storage.clear()

assert storage.get_events() == ()
print("Test 5 passed: Storage cleared")

# Test 6: Dropped count remains after clear
assert storage.dropped_events == 1
print("Test 6 passed: Dropped count preserved")

print("\nAll MemoryStorage tests passed!")