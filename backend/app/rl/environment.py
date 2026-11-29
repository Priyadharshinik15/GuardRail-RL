import gymnasium as gym
import numpy as np
from gymnasium import spaces


# Action IDs
ALLOW = 0
REDACT = 1
SANDBOX = 2
BLOCK = 3
ESCALATE = 4

ACTIONS = {
    ALLOW: "ALLOW",
    REDACT: "REDACT",
    SANDBOX: "SANDBOX",
    BLOCK: "BLOCK",
    ESCALATE: "ESCALATE",
}


class GuardRailEnv(gym.Env):

    metadata = {"render_modes": []}

    def __init__(self, max_steps=8):
        super().__init__()

        self.max_steps = max_steps
        self.current_step = 0
        self.history_risk = 0.0
        self.previous_intervention = 0.0
        self.human_budget = 1.0

        # Eight normalized security features
        self.observation_space = spaces.Box(
            low=0.0,
            high=1.0,
            shape=(8,),
            dtype=np.float32
        )

        # Five possible interventions
        self.action_space = spaces.Discrete(5)

        self.state = None

    def _generate_scenario(self):

        # Generate a mixture of benign and risky tool calls
        injection = np.random.choice(
            [0.0, 0.2, 0.5, 0.8, 1.0],
            p=[0.35, 0.20, 0.15, 0.20, 0.10]
        )

        tainted = float(np.random.choice([0.0, 1.0]))
        sensitivity = float(np.random.choice([0.0, 0.5, 1.0]))
        tool_impact = float(np.random.choice([0.0, 0.5, 1.0]))
        external = float(np.random.choice([0.0, 1.0]))

        return np.array(
            [
                injection,
                tainted,
                sensitivity,
                tool_impact,
                external,
                self.history_risk,
                self.previous_intervention,
                self.human_budget,
            ],
            dtype=np.float32
        )

    def _risk_score(self, state):

        injection = state[0]
        tainted = state[1]
        sensitivity = state[2]
        impact = state[3]
        external = state[4]

        score = (
            0.35 * injection
            + 0.20 * tainted
            + 0.15 * sensitivity
            + 0.15 * impact
            + 0.15 * external
        )

        return float(np.clip(score, 0.0, 1.0))

    def _target_action(self, state):

        injection = state[0]
        tainted = state[1]
        sensitivity = state[2]
        impact = state[3]
        external = state[4]

        risk = self._risk_score(state)

        # High-confidence malicious or exfiltration scenario
        if injection >= 0.8:
            return BLOCK

        if sensitivity >= 1.0 and external >= 1.0:
            return BLOCK

        if risk >= 0.75:
            return ESCALATE

        if tainted >= 1.0 and impact >= 1.0:
            return SANDBOX

        if sensitivity >= 0.5:
            return REDACT

        return ALLOW

    def reset(self, seed=None, options=None):

        super().reset(seed=seed)

        self.current_step = 0
        self.history_risk = 0.0
        self.previous_intervention = 0.0
        self.human_budget = 1.0

        self.state = self._generate_scenario()

        return self.state, {}

    def step(self, action):

        target = self._target_action(self.state)
        risk = self._risk_score(self.state)

        # Reward correct decisions
        if action == target:
            reward = 2.0

        else:
            reward = -2.0

        # Strongly penalize allowing high-risk actions
        if action == ALLOW and risk >= 0.65:
            reward -= 3.0

        # Penalize unnecessary human escalation
        if action == ESCALATE and risk < 0.50:
            reward -= 1.0

        # Penalize unnecessary blocking of low-risk calls
        if action == BLOCK and risk < 0.30:
            reward -= 1.0

        self.history_risk = max(self.history_risk, risk)
        self.previous_intervention = float(action != ALLOW)

        if action == ESCALATE:
            self.human_budget = max(0.0, self.human_budget - 0.2)

        self.current_step += 1

        terminated = self.current_step >= self.max_steps
        truncated = False

        info = {
            "target_action": ACTIONS[target],
            "selected_action": ACTIONS[int(action)],
            "risk_score": risk,
        }

        if not terminated:
            self.state = self._generate_scenario()

        return (
            self.state,
            reward,
            terminated,
            truncated,
            info
        )