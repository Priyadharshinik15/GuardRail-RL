
from datetime import datetime
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.models import ApprovalRequest

router = APIRouter(
    prefix="/approvals",
    tags=["Human Approvals"],
)


# ── Schemas ───────────────────────────────────────────────────────────────────

class ApprovalCreate(BaseModel):
    trajectory_id: Optional[int] = None
    agent_name: str = Field(min_length=1, max_length=100)
    operation: str = Field(min_length=1)
    tool_name: str = Field(min_length=1, max_length=100)
    resource: Optional[str] = None
    sensitivity: str = "internal"
    risk_level: str = "Medium"
    reason: Optional[str] = None
    context: Optional[str] = None
    policy: Optional[str] = None


class ApprovalDecision(BaseModel):
    status: str = Field(pattern="^(approved|rejected)$")
    reviewer: str = Field(min_length=1, max_length=100)
    reviewer_note: Optional[str] = None


class ApprovalResponse(BaseModel):
    id: int
    trajectory_id: Optional[int]
    agent_name: str
    operation: str
    tool_name: str
    resource: Optional[str]
    sensitivity: str
    risk_level: str
    reason: Optional[str]
    context: Optional[str]
    policy: Optional[str]
    status: str
    reviewer_note: Optional[str]
    reviewer: Optional[str]
    decided_at: Optional[datetime]
    created_at: Optional[datetime]

    model_config = ConfigDict(from_attributes=True)


# ── Routes ────────────────────────────────────────────────────────────────────

@router.post(
    "/",
    response_model=ApprovalResponse,
    status_code=201,
)
def create_approval(
    data: ApprovalCreate,
    db: Session = Depends(get_db),
):
    approval = ApprovalRequest(
        trajectory_id=data.trajectory_id,
        agent_name=data.agent_name,
        operation=data.operation,
        tool_name=data.tool_name,
        resource=data.resource,
        sensitivity=data.sensitivity,
        risk_level=data.risk_level,
        reason=data.reason,
        context=data.context,
        policy=data.policy,
    )
    db.add(approval)
    db.commit()
    db.refresh(approval)
    return approval


@router.get(
    "/",
    response_model=list[ApprovalResponse],
)
def list_approvals(
    status: Optional[str] = None,
    db: Session = Depends(get_db),
):
    query = db.query(ApprovalRequest)
    if status:
        query = query.filter(ApprovalRequest.status == status)
    return query.order_by(ApprovalRequest.id.desc()).all()


@router.get(
    "/{approval_id}",
    response_model=ApprovalResponse,
)
def get_approval(
    approval_id: int,
    db: Session = Depends(get_db),
):
    approval = db.query(ApprovalRequest).filter(
        ApprovalRequest.id == approval_id
    ).first()
    if not approval:
        raise HTTPException(status_code=404, detail="Approval not found")
    return approval


@router.patch(
    "/{approval_id}/decide",
    response_model=ApprovalResponse,
)
def decide_approval(
    approval_id: int,
    data: ApprovalDecision,
    db: Session = Depends(get_db),
):
    approval = db.query(ApprovalRequest).filter(
        ApprovalRequest.id == approval_id
    ).first()
    if not approval:
        raise HTTPException(status_code=404, detail="Approval not found")
    if approval.status != "pending":
        raise HTTPException(
            status_code=409,
            detail=f"Approval is already {approval.status}",
        )

    approval.status = data.status
    approval.reviewer = data.reviewer
    approval.reviewer_note = data.reviewer_note
    approval.decided_at = datetime.utcnow()

    db.commit()
    db.refresh(approval)
    return approval
