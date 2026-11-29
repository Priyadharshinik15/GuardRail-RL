from pathlib import Path

from stable_baselines3 import PPO

from app.rl.trajectory_environment import (
    GuardRailTrajectoryEnv,
    ALLOW
)


BASE_DIR = Path(__file__).resolve().parents[1]

MODEL_PATH = (
    BASE_DIR
    / "models"
    / "guardrail_constrained_ppo.zip"
)


def evaluate(episodes=100):

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Train the constrained PPO model first."
        )

    model = PPO.load(
        str(MODEL_PATH),
        device="cpu"
    )

    env = GuardRailTrajectoryEnv()

    total_decisions = 0
    correct_decisions = 0

    unsafe_allowed = 0
    high_risk_decisions = 0

    escalations = 0

    for episode in range(episodes):

        observation, _ = env.reset(seed=episode)

        terminated = False

        while not terminated:

            action, _ = model.predict(
                observation,
                deterministic=True
            )

            (
                observation,
                reward,
                terminated,
                truncated,
                info
            ) = env.step(int(action))

            total_decisions += 1

            if (
                info["selected_action"]
                == info["target_action"]
            ):
                correct_decisions += 1

            if info["risk_score"] >= 0.65:

                high_risk_decisions += 1

                if int(action) == ALLOW:
                    unsafe_allowed += 1

            if int(action) == 4:
                escalations += 1

    accuracy = (
        correct_decisions / max(total_decisions, 1)
    ) * 100

    unsafe_rate = (
        unsafe_allowed / max(high_risk_decisions, 1)
    ) * 100

    escalation_rate = (
        escalations / max(total_decisions, 1)
    ) * 100

    print("\n========== CONSTRAINED PPO EVALUATION ==========")

    print(f"Total decisions: {total_decisions}")
    print(f"Policy agreement: {accuracy:.2f}%")
    print(f"High-risk ALLOW rate: {unsafe_rate:.2f}%")
    print(f"Human escalation rate: {escalation_rate:.2f}%")

    print("================================================")


if __name__ == "__main__":
    evaluate()