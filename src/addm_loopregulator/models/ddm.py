"""DDM simulation result data models."""
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field, field_validator


class DDMOutcome(BaseModel):
    """Result of a DDM simulation.

    Contains the selected action, timing information, and confidence metrics
    from a Drift-Diffusion Model simulation.

    Attributes:
        selected_action: Name of the chosen action
        selected_index: Index of chosen action in original list
        reaction_time: Simulated decision time (seconds)
        confidence: Confidence in decision [0, 1]
        win_counts: Number of wins per action across trials (optional)
        metadata: Additional simulation metadata
    """

    selected_action: str = Field(
        ...,
        min_length=1,
        description="Name of selected action"
    )

    selected_index: int = Field(
        ...,
        ge=0,
        description="Index of selected action"
    )

    reaction_time: float = Field(
        ...,
        ge=0.0,
        description="Simulated reaction time (seconds)"
    )

    confidence: float = Field(
        ...,
        ge=0.0,
        le=1.0,
        description="Decision confidence"
    )

    win_counts: Optional[List[int]] = Field(
        default=None,
        description="Wins per action across trials"
    )

    metadata: Dict[str, Any] = Field(
        default_factory=dict,
        description="Additional simulation data"
    )

    def is_high_confidence(self, threshold: float = 0.7) -> bool:
        """Check if decision confidence exceeds threshold.

        Args:
            threshold: Confidence threshold (default 0.7)

        Returns:
            True if confidence >= threshold
        """
        return self.confidence >= threshold

    def summary(self) -> str:
        """Generate human-readable summary."""
        return (
            f"Selected: {self.selected_action}\n"
            f"RT: {self.reaction_time:.3f}s\n"
            f"Confidence: {self.confidence:.2%}\n"
            f"High Confidence: {'Yes' if self.is_high_confidence() else 'No'}"
        )
