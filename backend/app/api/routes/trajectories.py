
from typing import Optional
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.models import Agent, Trajectory, ToolCall

router = APIRouter(
    prefix="/trajectories",
    tags=["Trajectories"],
)


# ── Schemas ──────────────────────────────────────────────────────────────────

class TrajectoryCreate(BaseModel):
    agent_id: int = Field(gt=0)
    task_description: Optional[str] = None


class ToolCallResponse(BaseModel):
    id: int
    trajectory_id: int
    sequence_number: int
    tool_name: str
    tool_input: Optional[str]
    tool_output: Optional[str]
    source_type: str
    is_tainted: bool
    sensitivity: str
    destination: Optional[str]
    risk_score: float
    decision: str
    created_at: Optional[datetime]

    model_config = ConfigDict(from_attributes=True)


class TrajectoryResponse(BaseModel):
    id: int
    agent_id: int
    agent_name: Optional[str] = None
    task_description: Optional[str]
    status: str
    total_tool_calls: int
    created_at: Optional[datetime]

    model_config = ConfigDict(from_attributes=True)


class TrajectoryDetailResponse(TrajectoryResponse):
    tool_calls: list[ToolCallResponse] = []


class TrajectoryComplete(BaseModel):
    status: str = Field(pattern="^(completed|failed|cancelled)$")


# ── Routes ───────────────────────────────────────────────────────────────────

@router.post(
    "/",
    response_model=TrajectoryResponse,
    status_code=201,
)
def create_trajectory(
    data: TrajectoryCreate,
    db: Session = Depends(get_db),
):
    agent = db.query(Agent).filter(Agent.id == data.agent_id).first()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")

    trajectory = Trajectory(
        agent_id=data.agent_id,
        task_description=data.task_description,
    )
    db.add(trajectory)
    db.commit()
    db.refresh(trajectory)

    response = TrajectoryResponse.model_validate(trajectory)
    response.agent_name = agent.name
    return response


@router.get(
    "/",
    response_model=list[TrajectoryResponse],
)
def list_trajectories(
    skip: int = 0,
    limit: int = 50,
    agent_id: Optional[int] = None,
    db: Session = Depends(get_db),
):
    query = db.query(Trajectory)
    if agent_id is not None:
        query = query.filter(Trajectory.agent_id == agent_id)

    trajectories = query.order_by(Trajectory.id.desc()).offset(skip).limit(limit).all()

    result = []
    for t in trajectories:
        item = TrajectoryResponse.model_validate(t)
        item.agent_name = t.agent.name if t.agent else None
        result.append(item)
    return result


@router.get(
    "/{trajectory_id}",
    response_model=TrajectoryDetailResponse,
)
def get_trajectory(
    trajectory_id: int,
    db: Session = Depends(get_db),
):
    trajectory = db.query(Trajectory).filter(
        Trajectory.id == trajectory_id
    ).first()

    if not trajectory:
        raise HTTPException(status_code=404, detail="Trajectory not found")

    result = TrajectoryDetailResponse.model_validate(trajectory)
    result.agent_name = trajectory.agent.name if trajectory.agent else None
    result.tool_calls = [
        ToolCallResponse.model_validate(tc)
        for tc in trajectory.tool_calls
    ]
    return result


@router.get(
    "/{trajectory_id}/tool-calls",
    response_model=list[ToolCallResponse],
)
def get_tool_calls(
    trajectory_id: int,
    db: Session = Depends(get_db),
):
    trajectory = db.query(Trajectory).filter(
        Trajectory.id == trajectory_id
    ).first()

    if not trajectory:
        raise HTTPException(status_code=404, detail="Trajectory not found")

    tool_calls = (
        db.query(ToolCall)
        .filter(ToolCall.trajectory_id == trajectory_id)
        .order_by(ToolCall.sequence_number)
        .all()
    )

    return [ToolCallResponse.model_validate(tc) for tc in tool_calls]


@router.patch(
    "/{trajectory_id}/complete",
    response_model=TrajectoryResponse,
)
def complete_trajectory(
    trajectory_id: int,
    data: TrajectoryComplete,
    db: Session = Depends(get_db),
):
    trajectory = db.query(Trajectory).filter(
        Trajectory.id == trajectory_id
    ).first()

    if not trajectory:
        raise HTTPException(status_code=404, detail="Trajectory not found")

    if trajectory.status != "running":
        raise HTTPException(
            status_code=409,
            detail=f"Trajectory is already {trajectory.status}",
        )

    trajectory.status = data.status
    db.commit()
    db.refresh(trajectory)

    result = TrajectoryResponse.model_validate(trajectory)
    result.agent_name = trajectory.agent.name if trajectory.agent else None
    return result
