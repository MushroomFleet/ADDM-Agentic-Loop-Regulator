"""DDM simulation configuration."""
from dataclasses import dataclass
from typing import Optional, Dict


@dataclass
class DDMConfig:
    """Configuration for Drift-Diffusion Model simulation.

    Attributes:
        base_drift: Base drift rate (evidence accumulation speed)
        threshold: Decision boundary (higher = more cautious)
        noise_sigma: Diffusion noise standard deviation
        dt: Time step for simulation (seconds)
        non_decision_time: T + encoding and motor time (seconds)
        starting_bias: Initial position bias [0=lower, 1=upper]
        max_time: Maximum deliberation time (seconds)
        n_trials: Number of simulation trials for robustness
    """

    # Core DDM parameters
    base_drift: float = 1.0
    threshold: float = 1.0
    noise_sigma: float = 1.0
    dt: float = 0.01
    non_decision_time: float = 0.2
    starting_bias: float = 0.0
    max_time: float = 5.0
    n_trials: int = 100

    def __post_init__(self):
        """Validate configuration."""
        if self.threshold <= 0:
            raise ValueError("Threshold must be positive")

        if self.dt <= 0:
            raise ValueError("Time step must be positive")

        if self.noise_sigma <= 0:
            raise ValueError("Noise must be positive")

        if not -0.5 <= self.starting_bias <= 0.5:
            raise ValueError("Starting bias must be in [-0.5, 0.5]")

        if self.max_time <= 0:
            raise ValueError("Max time must be positive")

        if self.n_trials <= 0:
            raise ValueError("Number of trials must be positive")

    def get_starting_point(self) -> float:
        """Get initial evidence accumulator value."""
        return (0.5 + self.starting_bias) * self.threshold

    def scale_drift_by_evidence(self, evidence_score: float) -> float:
        """Scale base drift rate by evidence score."""
        return self.base_drift * evidence_score

    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "base_drift": self.base_drift,
            "threshold": self.threshold,
            "noise_sigma": self.noise_sigma,
            "dt": self.dt,
            "non_decision_time": self.non_decision_time,
            "starting_bias": self.starting_bias,
            "max_time": self.max_time,
            "n_trials": self.n_trials
        }
