"""Multi-alternative DDM simulator with racing accumulators."""
import numpy as np
from typing import List
from .config import DDMConfig
from ..models import ActionCandidate, DDMOutcome


class MultiAlternativeDDM:
    """Multi-alternative Drift-Diffusion Model with racing accumulators."""

    def __init__(self, config: DDMConfig = None):
        self.config = config or DDMConfig()

    def simulate_decision(
        self,
        actions: List[ActionCandidate],
        mode: str = "racing"
    ) -> DDMOutcome:
        """Simulate multi-alternative decision."""

        if not actions:
            raise ValueError("Actions list cannot be empty")

        if mode not in ["racing", "single_trial"]:
            raise ValueError(f"Invalid mode: {mode}")

        if mode == "racing":
            return self._simulate_racing(actions)
        else:
            return self._simulate_single_trial(actions)

    def _simulate_racing(self, actions: List[ActionCandidate]) -> DDMOutcome:
        """Simulate with multiple racing trials."""

        n_actions = len(actions)
        win_counts = np.zeros(n_actions, dtype=int)
        reaction_times = []

        # Extract drift rates from evidence scores
        drift_rates = np.array([
            self.config.scale_drift_by_evidence(action.evidence_score)
            for action in actions
        ])

        # Run trials
        for trial_idx in range(self.config.n_trials):
            trial = self._run_single_trial(drift_rates, n_actions)
            win_counts[trial.winner_index] += 1
            reaction_times.append(trial.reaction_time)

        # Aggregate results
        winner_index = int(np.argmax(win_counts))
        mean_rt = float(np.mean(reaction_times))
        confidence = float(win_counts[winner_index] / self.config.n_trials)

        return DDMOutcome(
            selected_action=actions[winner_index].name,
            selected_index=winner_index,
            reaction_time=mean_rt + self.config.non_decision_time,
            confidence=confidence,
            win_counts=win_counts.tolist(),
        )

    def _simulate_single_trial(self, actions: List[ActionCandidate]) -> DDMOutcome:
        """Fast single-trial simulation."""

        n_actions = len(actions)
        drift_rates = np.array([
            self.config.scale_drift_by_evidence(action.evidence_score)
            for action in actions
        ])

        trial = self._run_single_trial(drift_rates, n_actions)

        # Estimate confidence from final accumulator values
        final_values = trial.trajectory_values[-1, :]
        confidence = float(
            final_values[trial.winner_index] / np.sum(np.abs(final_values))
        )
        confidence = np.clip(confidence, 0.0, 1.0)

        return DDMOutcome(
            selected_action=actions[trial.winner_index].name,
            selected_index=trial.winner_index,
            reaction_time=trial.reaction_time + self.config.non_decision_time,
            confidence=confidence,
        )

    def _run_single_trial(self, drift_rates: np.ndarray, n_actions: int):
        """Run a single DDM trial with racing accumulators."""

        # Initialize accumulators at starting point
        accumulators = np.ones(n_actions) * self.config.get_starting_point()

        # Storage for trajectory
        trajectory_times = []
        trajectory_values = []
        t = 0.0

        # Simulate until boundary hit or timeout
        while t < self.config.max_time:
            # Evidence accumulation with noise
            drift = drift_rates * self.config.dt
            noise = self.config.noise_sigma * np.sqrt(self.config.dt) * np.random.randn(n_actions)
            accumulators += drift + noise

            t += self.config.dt

            # Record trajectory (every 10 steps)
            if int(t * 100) % 10 == 0:  # Every 0.1 seconds approx
                trajectory_times.append(t)
                trajectory_values.append(accumulators.copy())

            # Check for boundary crossing
            winners = np.where(accumulators >= self.config.threshold)[0]
            if len(winners) > 0:
                winner_index = winners[0]  # First to cross
                break
        else:
            # Timeout: pick highest accumulator
            winner_index = np.argmax(accumulators)

        # Ensure we have final point
        if not trajectory_times or trajectory_times[-1] != t:
            trajectory_times.append(t)
            trajectory_values.append(accumulators.copy())

        # Simple result class
        class TrialResult:
            def __init__(self, winner_index, reaction_time, trajectory_times, trajectory_values):
                self.winner_index = winner_index
                self.reaction_time = reaction_time
                self.trajectory_times = np.array(trajectory_times)
                self.trajectory_values = np.array(trajectory_values)

        return TrialResult(winner_index, t, trajectory_times, trajectory_values)
