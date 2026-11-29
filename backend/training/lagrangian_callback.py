from stable_baselines3.common.callbacks import BaseCallback


class LagrangianCallback(BaseCallback):

    def __init__(
        self,
        safety_limit=0.02,
        review_limit=0.15,
        multiplier_lr=0.05,
        verbose=1
    ):
        super().__init__(verbose)

        self.safety_limit = safety_limit
        self.review_limit = review_limit
        self.multiplier_lr = multiplier_lr

        self.lambda_safety = 1.0
        self.lambda_review = 0.2

        self.safety_costs = []
        self.review_costs = []

        self.rollout_count = 0

    def _on_training_start(self):

        self.training_env.env_method(
            "set_lagrange_multipliers",
            self.lambda_safety,
            self.lambda_review
        )

    def _on_step(self):

        infos = self.locals.get("infos", [])

        for info in infos:

            self.safety_costs.append(
                info.get("safety_cost", 0.0)
            )

            self.review_costs.append(
                info.get("review_cost", 0.0)
            )

        return True

    def _on_rollout_end(self):

        if not self.safety_costs:
            return

        mean_safety = sum(self.safety_costs) / len(
            self.safety_costs
        )

        mean_review = sum(self.review_costs) / len(
            self.review_costs
        )

        # Projected gradient ascent on the multipliers
        self.lambda_safety = max(
            0.0,
            self.lambda_safety
            + self.multiplier_lr
            * (mean_safety - self.safety_limit)
        )

        self.lambda_review = max(
            0.0,
            self.lambda_review
            + self.multiplier_lr
            * (mean_review - self.review_limit)
        )

        self.training_env.env_method(
            "set_lagrange_multipliers",
            self.lambda_safety,
            self.lambda_review
        )

        self.rollout_count += 1

        if self.rollout_count % 10 == 0:

            print(
                f"\nRollout: {self.rollout_count}"
                f"\nSafety cost: {mean_safety:.4f}"
                f"\nReview cost: {mean_review:.4f}"
                f"\nLambda safety: {self.lambda_safety:.4f}"
                f"\nLambda review: {self.lambda_review:.4f}"
            )

        self.safety_costs.clear()
        self.review_costs.clear()

        return None