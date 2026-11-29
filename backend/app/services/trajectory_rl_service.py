from pathlib import Path
import numpy as np


BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_PATH = BASE_DIR / "models" / "guardrail_constrained_ppo.zip"

ACTIONS = {
    0: "ALLOW",
    1: "REDACT",
    2: "SANDBOX",
    3: "BLOCK",
    4: "ESCALATE",
}


class TrajectoryRLService:

    def __init__(self):
        self.model = None
        self._sb3_available = True
        try:
            from stable_baselines3 import PPO  # noqa: F401
        except ImportError:
            self._sb3_available = False

    def load_model(self):
        if not self._sb3_available:
            raise FileNotFoundError(
                "stable_baselines3 is not installed in this Python environment. "
                "Activate the GuardRail venv and restart the server to enable RL inference."
            )

        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                f"Model not found: {MODEL_PATH}. "
                "Run training/train_constrained_ppo.py first."
            )

        from stable_baselines3 import PPO
        self.model = PPO.load(str(MODEL_PATH), device="cpu")

    def predict(self, features):
        if self.model is None:
            self.load_model()

        observation = np.asarray(features, dtype=np.float32).reshape(1, 12)

        if (
            not np.isfinite(observation).all()
            or np.any(observation < 0)
            or np.any(observation > 1)
        ):
            raise ValueError("Invalid RL observation.")

        action, _ = self.model.predict(observation, deterministic=True)
        action_id = int(action)

        return {
            "action_id": action_id,
            "action": ACTIONS[action_id],
        }


trajectory_rl_service = TrajectoryRLService()
