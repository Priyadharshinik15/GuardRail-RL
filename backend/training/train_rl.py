from pathlib import Path

from stable_baselines3 import PPO
from stable_baselines3.common.env_checker import check_env
from stable_baselines3.common.monitor import Monitor

from app.rl.environment import GuardRailEnv


BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_DIR = BASE_DIR / "models"

MODEL_DIR.mkdir(parents=True, exist_ok=True)


def train():

    env = GuardRailEnv(max_steps=8)

    # Check Gymnasium environment compatibility
    check_env(env)

    env = Monitor(env)

    model = PPO(
        policy="MlpPolicy",
        env=env,
        learning_rate=0.0003,
        n_steps=256,
        batch_size=64,
        n_epochs=10,
        gamma=0.99,
        verbose=1,
        device="cpu",
        policy_kwargs={
            "net_arch": [64, 64]
        }
    )

    print("Starting GuardRail-RL training...")

    model.learn(
        total_timesteps=10000,
        progress_bar=False
    )

    model_path = MODEL_DIR / "guardrail_ppo"

    model.save(str(model_path))

    print("\nTraining completed!")
    print(f"Model saved at: {model_path}.zip")


if __name__ == "__main__":
    train()