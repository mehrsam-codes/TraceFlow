from dataclasses import dataclass
from datetime import datetime
from typing import Literal
from uuid import UUID


@dataclass(frozen=True, slots=True)
class ExecutionEvent:

    event_id: UUID

    function_name: str
    module_name: str

    status: Literal["success", "error"]

    duration_ns: int
    started_at: datetime

    exception_type: str | None = None
    exception_message: str | None = None