from pydantic import BaseModel, ConfigDict, Field


class RLPredictionRequest(BaseModel):

    injection_score: float = Field(ge=0, le=1)
    is_tainted: bool
    sensitivity: float = Field(ge=0, le=1)
    tool_impact: float = Field(ge=0, le=1)
    external_destination: bool
    historical_risk: float = Field(ge=0, le=1)
    previous_intervention: float = Field(ge=0, le=1)
    human_budget: float = Field(ge=0, le=1)


class RLPredictionResponse(BaseModel):

    model_config = ConfigDict(protected_namespaces=())

    action_id: int
    action: str
    model_type: str
    message: str