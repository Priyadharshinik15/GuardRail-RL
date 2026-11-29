from fastapi import APIRouter, HTTPException

from app.schemas.rl import (
    RLPredictionRequest,
    RLPredictionResponse
)

from app.services.rl_service import rl_service


router = APIRouter(
    prefix="/rl",
    tags=["Reinforcement Learning"]
)


@router.post(
    "/predict",
    response_model=RLPredictionResponse
)
def predict_action(data: RLPredictionRequest):

    features = [
        data.injection_score,
        float(data.is_tainted),
        data.sensitivity,
        data.tool_impact,
        float(data.external_destination),
        data.historical_risk,
        data.previous_intervention,
        data.human_budget,
    ]

    try:

        result = rl_service.predict(features)

        return {
            "action_id": result["action_id"],
            "action": result["action"],
            "model_type": "PPO",
            "message": "RL intervention recommendation generated."
        }

    except FileNotFoundError as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="RL prediction failed."
        )