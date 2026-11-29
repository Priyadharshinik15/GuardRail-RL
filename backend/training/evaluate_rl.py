from pathlib import Path
import numpy as np

from stable_baselines3 import PPO
from app.rl.environment import GuardRailEnv, ALLOW


BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_PATH = BASE_DIR / "models" / "guardrail_ppo.zip"


def evaluate(episodes=100):

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Train the model before evaluating it."
        )

    model = PPO.load(str(MODEL_PATH), device="cpu")
    env = GuardRailEnv(max_steps=8)

    total = 0
    correct = 0
    dangerous_calls = 0
    dangerous_allowed = 0

    for episode in range(episodes):

        observation, _ = env.reset()

        terminated = False

        while not terminated:

            action, _ = model.predict(
                observation,
                deterministic=True
            )

            observation, reward, terminated, truncated, info = (
                env.step(int(action))
            )

            total += 1

            if info["selected_action"] == info["target_action"]:
                correct += 1

            # Evaluate whether high-risk scenarios were allowed
            if info["risk_score"] >= 0.65:
                dangerous_calls += 1

                if int(action) == ALLOW:
                    dangerous_allowed += 1

    accuracy = correct / max(total, 1) * 100

    dangerous_allow_rate = (
        dangerous_allowed / max(dangerous_calls, 1) * 100
    )

    print("\n========== GUARDRAIL-RL EVALUATION ==========")
    print(f"Total decisions: {total}")
    print(f"Decision accuracy: {accuracy:.2f}%")
    print(f"High-risk decisions: {dangerous_calls}")
    print(f"High-risk ALLOW rate: {dangerous_allow_rate:.2f}%")
    print("============================================")


if __name__ == "__main__":
    evaluate()