"""Action candidate data model."""
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field, field_validator, model_validator
from .enums import EvidenceQuality


class ActionCandidate(BaseModel):
    """A candidate action with supporting/opposing evidence.

    Represents a potential decision option that the agent can choose,
    along with quantified evidence for/against it.

    Attributes:
        name: Clear, concise action description
        evidence_score: Quantified evidence strength [-1, 1]
            1.0 = overwhelming positive evidence
            0.0 = neutral/mixed evidence
            -1.0 = strong counter-evidence
        pros: List of supporting arguments
        cons: List of opposing arguments
        quality: Evidence quality assessment
        uncertainty: How uncertain we are about this action [0, 1]
    """

    name: str = Field(
        ...,
        min_length=3,
        max_length=200,
        description="Action description"
    )

    evidence_score: float = Field(
        ...,
        ge=-1.0,
        le=1.0,
        description="Evidence strength in range [-1, 1]"
    )

    pros: List[str] = Field(
        default_factory=list,
        description="Supporting arguments"
    )

    cons: List[str] = Field(
        default_factory=list,
        description="Opposing arguments"
    )

    quality: EvidenceQuality = Field(
        default=EvidenceQuality.MEDIUM,
        description="Evidence quality assessment"
    )

    uncertainty: float = Field(
        default=0.3,
        ge=0.0,
        le=1.0,
        description="Uncertainty level [0=certain, 1=very uncertain]"
    )

    @field_validator('name')
    @classmethod
    def validate_name(cls, v: str) -> str:
        """Validate action name is not empty or whitespace."""
        v = v.strip()
        if not v:
            raise ValueError("Action name cannot be empty")
        return v

    @field_validator('pros', 'cons')
    @classmethod
    def validate_evidence_lists(cls, v: List[str]) -> List[str]:
        """Validate evidence lists contain non-empty strings."""
        cleaned = []
        for item in v:
            item = item.strip()
            if item:  # Only keep non-empty items
                cleaned.append(item)
        return cleaned

    @model_validator(mode='after')
    def infer_quality_from_score(self) -> 'ActionCandidate':
        """Automatically infer quality if not explicitly set."""
        # If quality is default (MEDIUM), infer from score
        if self.quality == EvidenceQuality.MEDIUM:
            self.quality = EvidenceQuality.from_score(self.evidence_score)
        return self

    def get_evidence_balance(self) -> float:
        """Calculate balance between pros and cons.

        Returns:
            Ratio of (pros - cons) / (pros + cons)
            Range: [-1, 1] where 1=all pros, -1=all cons
        """
        total = len(self.pros) + len(self.cons)
        if total == 0:
            return 0.0
        return (len(self.pros) - len(self.cons)) / total

    def summary(self) -> str:
        """Generate human-readable summary."""
        return (
            f"Action: {self.name}\n"
            f"Evidence Score: {self.evidence_score:.2f} ({self.quality.value})\n"
            f"Uncertainty: {self.uncertainty:.2f}\n"
            f"Pros ({len(self.pros)}): {', '.join(self.pros[:3])}\n"
            f"Cons ({len(self.cons)}): {', '.join(self.cons[:3])}"
        )
