from datetime import datetime, timezone
from uuid import uuid4

from traceflow.events import ExecutionEvent

event = ExecutionEvent(
    event_id=uuid4(),
    function_name="calculate",
    module_name="main",
    status="success",
    duration_ns=120000,
    started_at=datetime.now(timezone.utc),
)

print(event)