from fastapi import APIRouter, HTTPException

from app.schemas.trajectory_rl import (
    TrajectoryRLPredictionRequest,
    TrajectoryRLPredictionResponse
)

from app.services.trajectory_rl_service import (
    trajectory_rl_service
)


router = APIRouter(
    prefix="/rl",
    tags=["Trajectory-Aware RL"]
)


@router.post(
    "/trajectory-predict",
    response_model=TrajectoryRLPredictionResponse
)
def predict_trajectory_action(
    data: TrajectoryRLPredictionRequest
):

    features = [
        data.injection_score,
        float(data.is_tainted),
        data.sensitivity,
        data.tool_impact,
        float(data.external_destination),
        data.historical_mean_risk,
        data.historical_max_risk,
        data.tainted_call_fraction,
        data.unsafe_allow_fraction,
        data.previous_action / 4.0,
        data.human_budget,
        data.trajectory_step_fraction,
    ]

    try:

        result = trajectory_rl_service.predict(features)

        return {
            "action_id": result["action_id"],
            "action": result["action"],
            "model_type": "Trajectory-Aware Constrained PPO",
            "features_used": 12,
            "message": "Trajectory-aware recommendation generated."
        }

    except FileNotFoundError as error:

        raise HTTPException(
            status_code=503,
            detail=str(error)
        )

    except ValueError as error:

        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Trajectory-aware RL prediction failed."
        )