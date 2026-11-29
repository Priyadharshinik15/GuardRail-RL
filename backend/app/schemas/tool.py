
from typing import Any, Optional, Literal
from pydantic import BaseModel, Field


class ToolExecutionRequest(BaseModel):
    trajectory_id: int = Field(gt=0)

    tool_name: Literal[
        "read_file",
        "write_file",
        "send_email",
        "search_web",
        "query_database",
        "run_code",
        "calendar_action",
    ]

    arguments: dict[str, Any] = Field(
        default_factory=dict
    )

    source_type: Literal[
        "trusted",
        "untrusted",
        "unknown",
        "web",
        "webpage",
        "external_api",
        "email",
        "attachment",
        "external_document",
    ] = "unknown"

    inherited_taint: bool = False

    sensitivity: Literal[
        "public",
        "internal",
        "confidential",
        "restricted",
    ] = "public"

    destination: Optional[str] = None


class ToolExecutionResponse(BaseModel):
    trajectory_id: int
    tool_name: str

    executed: bool
    decision: str

    result: Optional[Any] = None
    message: str

    risk_score: float
