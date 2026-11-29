from pathlib import Path

from stable_baselines3 import PPO
from stable_baselines3.common.env_checker import check_env
from stable_baselines3.common.env_util import make_vec_env

from app.rl.trajectory_environment import GuardRailTrajectoryEnv
from training.lagrangian_callback import LagrangianCallback


BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_DIR = BASE_DIR / "models"

MODEL_DIR.mkdir(parents=True, exist_ok=True)


def train():

    # Validate the environment
    test_env = GuardRailTrajectoryEnv()
    check_env(test_env)
    test_env.close()

    # Create a vectorized environment for Stable-Baselines3
    env = make_vec_env(
        GuardRailTrajectoryEnv,
        n_envs=1,
        seed=42
    )

    callback = LagrangianCallback(
        safety_limit=0.02,
        review_limit=0.15,
        multiplier_lr=0.05,
        verbose=1
    )

    model = PPO(
        policy="MlpPolicy",
        env=env,
        learning_rate=0.0003,
        n_steps=256,
        batch_size=64,
        n_epochs=10,
        gamma=0.99,
        gae_lambda=0.95,
        clip_range=0.2,
        ent_coef=0.01,
        policy_kwargs={
            "net_arch": [128, 64]
        },
        verbose=1,
        device="cpu",
        seed=42
    )

    print("Starting trajectory-aware constrained PPO training...")

    model.learn(
        total_timesteps=50000,
        callback=callback,
        progress_bar=False
    )

    output_path = MODEL_DIR / "guardrail_constrained_ppo"

    model.save(str(output_path))

    print("\nTraining completed!")
    print(f"Model saved: {output_path}.zip")

    env.close()


if __name__ == "__main__":
    train()