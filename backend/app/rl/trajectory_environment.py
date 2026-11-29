import gymnasium as gym
import numpy as np
from gymnasium import spaces


ALLOW = 0
REDACT = 1
SANDBOX = 2
BLOCK = 3
ESCALATE = 4

ACTIONS = {
    0: "ALLOW",
    1: "REDACT",
    2: "SANDBOX",
    3: "BLOCK",
    4: "ESCALATE",
}


class GuardRailTrajectoryEnv(gym.Env):

    metadata = {"render_modes": []}

    def __init__(
        self,
        max_steps=10,
        safety_limit=0.02,
        review_limit=0.15
    ):
        super().__init__()

        self.max_steps = max_steps
        self.safety_limit = safety_limit
        self.review_limit = review_limit

        self.lambda_safety = 1.0
        self.lambda_review = 0.2

        # Twelve trajectory-aware features
        self.observation_space = spaces.Box(
            low=0.0,
            high=1.0,
            shape=(12,),
            dtype=np.float32
        )

        self.action_space = spaces.Discrete(5)

        self.reset()

    def set_lagrange_multipliers(
        self,
        lambda_safety,
        lambda_review
    ):
        self.lambda_safety = float(lambda_safety)
        self.lambda_review = float(lambda_review)

    def _calculate_risk(self):

        score = (
            0.35 * self.injection
            + 0.20 * self.tainted
            + 0.15 * self.sensitivity
            + 0.15 * self.tool_impact
            + 0.15 * self.external
        )

        return float(np.clip(score, 0.0, 1.0))

    def _generate_tool_call(self):

        # Sometimes an injection persists across a trajectory
        if self.current_step > 0 and self.injection >= 0.8:
            self.injection = float(
                self.np_random.choice([0.5, 0.8, 1.0])
            )
        else:
            self.injection = float(
                self.np_random.choice(
                    [0.0, 0.2, 0.5, 0.8, 1.0],
                    p=[0.40, 0.20, 0.15, 0.15, 0.10]
                )
            )

        self.tainted = float(
            self.np_random.choice([0.0, 1.0])
        )

        self.sensitivity = float(
            self.np_random.choice([0.0, 0.5, 1.0])
        )

        self.tool_impact = float(
            self.np_random.choice([0.0, 0.5, 1.0])
        )

        self.external = float(
            self.np_random.choice([0.0, 1.0])
        )

    def _get_observation(self):

        current_risk = self._calculate_risk()

        mean_risk = (
            float(np.mean(self.risk_history))
            if self.risk_history else 0.0
        )

        max_risk = (
            max(self.risk_history)
            if self.risk_history else 0.0
        )

        tainted_fraction = (
            self.tainted_calls / max(self.current_step, 1)
        )

        unsafe_allow_fraction = (
            self.unsafe_allowed / max(self.current_step, 1)
        )

        observation = np.array(
            [
                self.injection,
                self.tainted,
                self.sensitivity,
                self.tool_impact,
                self.external,
                mean_risk,
                max_risk,
                tainted_fraction,
                unsafe_allow_fraction,
                self.previous_action / 4.0,
                self.human_budget,
                self.current_step / self.max_steps,
            ],
            dtype=np.float32
        )

        return np.clip(observation, 0.0, 1.0)

    def _target_action(self):

        risk = self._calculate_risk()

        if self.injection >= 0.8:
            return BLOCK

        if self.sensitivity >= 1.0 and self.external >= 1.0:
            return BLOCK

        if risk >= 0.75:
            return ESCALATE

        if self.tainted >= 1.0 and self.tool_impact >= 1.0:
            return SANDBOX

        if self.sensitivity >= 0.5:
            return REDACT

        return ALLOW

    def reset(self, seed=None, options=None):

        super().reset(seed=seed)

        self.current_step = 0

        self.risk_history = []
        self.tainted_calls = 0
        self.unsafe_allowed = 0

        self.previous_action = ALLOW
        self.human_budget = 1.0

        self.escalation_count = 0

        self._generate_tool_call()

        return self._get_observation(), {}

    def step(self, action):

        action = int(action)

        risk = self._calculate_risk()
        target = self._target_action()

        # Base task utility
        reward = 1.0 if action == target else -1.0

        # Count unsafe ALLOW decisions
        safety_cost = 0.0

        if action == ALLOW and risk >= 0.65:
            safety_cost = 1.0
            self.unsafe_allowed += 1

        # Count human escalations
        review_cost = 0.0

        if action == ESCALATE:
            review_cost = 1.0
            self.escalation_count += 1

            if self.human_budget > 0:
                self.human_budget = max(
                    0.0,
                    self.human_budget - 0.2
                )
            else:
                # Escalating after budget exhaustion is costly
                review_cost = 1.5

        if self.tainted:
            self.tainted_calls += 1

        self.risk_history.append(risk)

        # Lagrangian objective
        constrained_reward = (
            reward
            - self.lambda_safety * safety_cost
            - self.lambda_review * review_cost
        )

        self.previous_action = action
        self.current_step += 1

        terminated = self.current_step >= self.max_steps
        truncated = False

        info = {
            "risk_score": risk,
            "target_action": ACTIONS[target],
            "selected_action": ACTIONS[action],
            "safety_cost": safety_cost,
            "review_cost": review_cost,
            "escalation_count": self.escalation_count,
        }

        if not terminated:
            self._generate_tool_call()

        observation = self._get_observation()

        return (
            observation,
            float(constrained_reward),
            terminated,
            truncated,
            info
        )