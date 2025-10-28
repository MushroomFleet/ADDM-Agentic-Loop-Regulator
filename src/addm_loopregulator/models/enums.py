"""Enumerations for ADDM Loop Regulator models."""
from enum import Enum


class EvidenceQuality(str, Enum):
    """Quality assessment for evidence supporting an action.

    Attributes:
        HIGH: Strong, reliable evidence from authoritative sources
        MEDIUM: Moderate evidence with some uncertainty
        LOW: Weak or unreliable evidence
    """
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"

    def __str__(self) -> str:
        return self.value

    @classmethod
    def from_score(cls, score: float) -> "EvidenceQuality":
        """Infer quality from evidence score.

        Args:
            score: Evidence score in range [-1, 1]

        Returns:
            Corresponding quality level
        """
        abs_score = abs(score)
        if abs_score >= 0.7:
            return cls.HIGH
        elif abs_score >= 0.4:
            return cls.MEDIUM
        else:
            return cls.LOW


class DecisionMode(str, Enum):
    """Decision-making mode for loop regulator.

    Attributes:
        RESEARCH_ASSEMBLY: Research-based iterative enhancement
        NEWS_ANALYSIS: News analysis and depth enhancement
    """
    RESEARCH_ASSEMBLY = "research_assembly"
    NEWS_ANALYSIS = "news_analysis"
