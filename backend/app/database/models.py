

from sqlalchemy import (
    Column,
    Float,
    Integer,
    String,
    DateTime,
    Boolean,
    ForeignKey,
    Text
)

from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.database import Base


class Agent(Base):

    __tablename__ = "agents"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    description = Column(Text, nullable=True)

    status = Column(
        String(30),
        default="active",
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    trajectories = relationship(
        "Trajectory",
        back_populates="agent",
        cascade="all, delete-orphan"
    )


class Trajectory(Base):

    __tablename__ = "trajectories"

    id = Column(Integer, primary_key=True, index=True)

    agent_id = Column(
        Integer,
        ForeignKey("agents.id"),
        nullable=False
    )

    task_description = Column(Text, nullable=True)

    status = Column(String(30), default="running")

    total_tool_calls = Column(Integer, default=0)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    agent = relationship(
        "Agent",
        back_populates="trajectories"
    )

    tool_calls = relationship(
        "ToolCall",
        back_populates="trajectory",
        cascade="all, delete-orphan",
        order_by="ToolCall.sequence_number"
    )

    security_events = relationship(
        "SecurityEvent",
        back_populates="trajectory",
        cascade="all, delete-orphan"
    )


class ToolCall(Base):

    __tablename__ = "tool_calls"

    id = Column(Integer, primary_key=True, index=True)

    trajectory_id = Column(
        Integer,
        ForeignKey("trajectories.id"),
        nullable=False
    )

    sequence_number = Column(Integer, nullable=False, default=1)

    tool_name = Column(String(100), nullable=False)

    tool_input = Column(Text, nullable=True)

    tool_output = Column(Text, nullable=True)

    source_type = Column(String(50), default="unknown")

    is_tainted = Column(Boolean, default=False)

    sensitivity = Column(String(30), default="public")

    destination = Column(String(255), nullable=True)

    risk_score = Column(Float, default=0.0)

    decision = Column(String(30), nullable=False, default="ALLOW")

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    trajectory = relationship(
        "Trajectory",
        back_populates="tool_calls"
    )


class SecurityEvent(Base):

    __tablename__ = "security_events"

    id = Column(Integer, primary_key=True, index=True)

    trajectory_id = Column(
        Integer,
        ForeignKey("trajectories.id"),
        nullable=True
    )

    tool_name = Column(String(100), nullable=False)

    risk_score = Column(Float, default=0.0)

    decision = Column(String(30), nullable=False)

    attack_detected = Column(Boolean, default=False)

    description = Column(Text, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    trajectory = relationship(
        "Trajectory",
        back_populates="security_events"
    )


class ApprovalRequest(Base):

    __tablename__ = "approval_requests"

    id = Column(Integer, primary_key=True, index=True)

    trajectory_id = Column(
        Integer,
        ForeignKey("trajectories.id"),
        nullable=True
    )

    agent_name = Column(String(100), nullable=False)

    operation = Column(Text, nullable=False)

    tool_name = Column(String(100), nullable=False)

    resource = Column(String(255), nullable=True)

    sensitivity = Column(String(30), default="internal")

    risk_level = Column(String(30), default="Medium")

    reason = Column(Text, nullable=True)

    context = Column(Text, nullable=True)

    policy = Column(String(50), nullable=True)

    status = Column(String(30), default="pending")

    reviewer_note = Column(Text, nullable=True)

    reviewer = Column(String(100), nullable=True)

    decided_at = Column(DateTime(timezone=True), nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

