from pydantic import BaseModel, ConfigDict, Field


class TrajectoryRLPredictionRequest(BaseModel):

    injection_score: float = Field(ge=0, le=1)
    is_tainted: bool

    sensitivity: float = Field(ge=0, le=1)
    tool_impact: float = Field(ge=0, le=1)
    external_destination: bool

    historical_mean_risk: float = Field(ge=0, le=1)
    historical_max_risk: float = Field(ge=0, le=1)

    tainted_call_fraction: float = Field(ge=0, le=1)
    unsafe_allow_fraction: float = Field(ge=0, le=1)

    previous_action: int = Field(ge=0, le=4)
    human_budget: float = Field(ge=0, le=1)
    trajectory_step_fraction: float = Field(ge=0, le=1)


class TrajectoryRLPredictionResponse(BaseModel):

    model_config = ConfigDict(protected_namespaces=())

    action_id: int
    action: str
    model_type: str
    features_used: int
    message: str