from datetime import datetime, timezone
from uuid import uuid4, UUID

from traceflow.events import ExecutionEvent


def test_instance_events():
    global event
    event = ExecutionEvent(
        event_id=uuid4(),
        function_name="calculate",
        module_name="main",
        status="success",
        duration_ns=120000,
        started_at=datetime.now(timezone.utc),
    )
    assert event


def test_type_of():
    assert isinstance(event.event_id, UUID)
    assert event.function_name == "calculate"
    assert event.module_name == "main"
    assert event.status == "success"
    assert event.duration_ns == 120000
    assert isinstance(event.started_at, datetime)
    assert event.started_at.tzinfo is not None
