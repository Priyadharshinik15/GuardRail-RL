
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.models import Agent
from app.schemas.agent import (
    AgentCreate,
    AgentUpdate,
    AgentResponse,
    AgentStatusUpdate
)

router = APIRouter(
    prefix="/agents",
    tags=["Agents"]
)


@router.post(
    "/",
    response_model=AgentResponse,
    status_code=201
)
def create_agent(
    agent: AgentCreate,
    db: Session = Depends(get_db)
):

    db_agent = Agent(
        name=agent.name,
        description=agent.description
    )

    db.add(db_agent)
    db.commit()
    db.refresh(db_agent)

    return db_agent


@router.get(
    "/",
    response_model=list[AgentResponse]
)
def get_agents(
    db: Session = Depends(get_db)
):

    return db.query(Agent).order_by(
        Agent.id.desc()
    ).all()


@router.get(
    "/{agent_id}",
    response_model=AgentResponse
)
def get_agent(
    agent_id: int,
    db: Session = Depends(get_db)
):

    agent = db.query(Agent).filter(
        Agent.id == agent_id
    ).first()

    if not agent:
        raise HTTPException(
            status_code=404,
            detail="Agent not found"
        )

    return agent


@router.patch(
    "/{agent_id}/status",
    response_model=AgentResponse
)
def update_agent_status(
    agent_id: int,
    data: AgentStatusUpdate,
    db: Session = Depends(get_db)
):

    agent = db.query(Agent).filter(
        Agent.id == agent_id
    ).first()

    if not agent:
        raise HTTPException(
            status_code=404,
            detail="Agent not found"
        )

    agent.status = data.status

    db.commit()
    db.refresh(agent)

    return agent


@router.patch(
    "/{agent_id}",
    response_model=AgentResponse
)
def update_agent(
    agent_id: int,
    data: AgentUpdate,
    db: Session = Depends(get_db)
):
    agent = db.query(Agent).filter(
        Agent.id == agent_id
    ).first()

    if not agent:
        raise HTTPException(
            status_code=404,
            detail="Agent not found"
        )

    if data.name is not None:
        agent.name = data.name
    if data.description is not None:
        agent.description = data.description

    db.commit()
    db.refresh(agent)
    return agent


@router.delete(
    "/{agent_id}",
    status_code=204
)
def delete_agent(
    agent_id: int,
    db: Session = Depends(get_db)
):

    agent = db.query(Agent).filter(
        Agent.id == agent_id
    ).first()

    if not agent:
        raise HTTPException(
            status_code=404,
            detail="Agent not found"
        )

    db.delete(agent)
    db.commit()

    return None
