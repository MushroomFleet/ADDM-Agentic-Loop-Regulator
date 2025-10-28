"""Research-focused workflow tools."""
from typing import List
from ..models import ActionCandidate

def generate_research_actions(content: str, iteration: int) -> List[ActionCandidate]:
    """Generate research-focused loop decisions."""

    # Analyze research gaps and quality
    research_gaps = analyze_research_gaps(content)
    quality_score = assess_research_quality(content)

    actions = [
        ActionCandidate(
            name="Enhance Research Quality",
            evidence_score=min(0.9, 1.0 - quality_score),
            pros=["Improves factual accuracy", "Adds depth"],
            cons=["May introduce complexity"],
            uncertainty=0.2
        ),
        ActionCandidate(
            name="Research Next Validation Phase",
            evidence_score=research_gaps,
            pros=["Addresses knowledge gaps", "Builds comprehensive understanding"],
            cons=["Increases processing time"],
            uncertainty=0.3
        ),
        ActionCandidate(
            name="Complete Research Assembly",
            evidence_score=quality_score,
            pros=["Finalizes comprehensive report", "Ready for synthesis"],
            cons=["May miss emerging angles"],
            uncertainty=0.1
        )
    ]

    return actions

def analyze_research_gaps(content: str) -> float:
    """Analyze content for research gaps."""
    gap_indicators = [
        'TODO', 'further research', 'unclear', 'TBD', 'not sure',
        'maybe', 'perhaps', 'might be', '?', 'what if'
    ]
    gaps = sum(1 for indicator in gap_indicators if indicator.lower() in content.lower())

    depth_indicators = ['evidence', 'research', 'study', 'findings', 'analysis']
    missing_depth = sum(1 for indicator in depth_indicators if indicator.lower() not in content.lower())

    total_gaps = gaps + (missing_depth * 0.3)
    return min(0.9, total_gaps * 0.25)

def assess_research_quality(content: str) -> float:
    """Assess overall research quality."""
    quality_indicators = [
        'evidence', 'citation', 'source', 'validated',
        'research', 'analysis', 'conclusion', 'methodology'
    ]

    score = 0.1  # Lower baseline to force loops
    for indicator in quality_indicators:
        words = content.lower().split()
        if any(indicator.lower() in word for word in words):
            score += 0.05  # More conservative scoring

    # Penalize short responses
    if len(content) < 500:
        score *= 0.5

    # Bonus for comprehensive coverage
    comprehensive_words = ['overview', 'comprehensive', 'detailed', 'thorough']
    if any(word in content.lower() for word in comprehensive_words):
        score += 0.1

    return min(0.9, score)
