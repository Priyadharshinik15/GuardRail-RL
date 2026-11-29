
from typing import Literal, Optional

from pydantic import BaseModel, Field


class SecurityEvaluationRequest(BaseModel):
    trajectory_id: Optional[int] = Field(
        default=None,
        gt=0
    )

    tool_name: str = Field(
        min_length=1,
        max_length=100
    )

    content: str = Field(
        default="",
        max_length=20000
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

    destination: Optional[str] = Field(
        default=None,
        max_length=255
    )


class SecurityEvaluationResponse(BaseModel):
    injection_detected: bool
    injection_score: float
    injection_categories: list[str]

    contains_sensitive_data: bool
    sensitivity_categories: list[str]

    is_tainted: bool

    risk_score: float
    risk_level: str
    risk_reasons: list[str]

    decision: str
    decision_reason: str
