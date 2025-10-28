"""News analysis workflow tools."""
from typing import List
from ..models import ActionCandidate

def generate_news_actions(content: str, iteration: int) -> List[ActionCandidate]:
    """Generate news-focused loop decisions."""

    depth_score = assess_news_depth(content)
    format_score = assess_list_format_quality(content)

    actions = [
        ActionCandidate(
            name="Enhance News Depth",
            evidence_score=min(0.9, 1.0 - depth_score),
            pros=["Adds context and background", "Improves understanding"],
            cons=["May introduce bias", "Increases length"],
            uncertainty=0.25
        ),
        ActionCandidate(
            name="Research News Background",
            evidence_score=max(0.4, 1.0 - analyze_news_completeness(content)),
            pros=["Provides complete picture", "Connects related events"],
            cons=["May overwhelm with detail"],
            uncertainty=0.35
        ),
        ActionCandidate(
            name="Complete News Analysis",
            evidence_score=format_score,
            pros=["Structured presentation", "Optimal for news format"],
            cons=["May miss important developments"],
            uncertainty=0.15
        )
    ]

    return actions

def assess_news_depth(content: str) -> float:
    """Assess depth of news coverage."""
    depth_indicators = [
        'background', 'context', 'impact', 'timeline',
        'stakeholders', 'quote', 'analysis', 'perspective'
    ]

    score = 0.05  # Lower baseline to force loops
    for indicator in depth_indicators:
        words = content.lower().split()
        if any(indicator.lower() in word for word in words):
            score += 0.05  # More conservative

    # Penalize short responses
    if len(content) < 300:
        score *= 0.4

    # Bonus for substantial coverage
    substantial_indicators = ['policy changes', 'stakeholder', 'impact assessment']
    if any(indicator in content.lower() for indicator in substantial_indicators):
        score += 0.2

    return min(0.9, score)

def assess_list_format_quality(content: str) -> float:
    """Assess how well content fits list format."""
    list_indicators = ['- ', '* ', '1.', '2.', '3.']
    has_list = any(indicator in content for indicator in list_indicators)

    return 0.8 if has_list else 0.6

def analyze_news_completeness(content: str) -> float:
    """Analyze completeness of news coverage."""
    completeness_indicators = [
        'when', 'where', 'who', 'what', 'why', 'how',
        'consequence', 'future', 'related'
    ]

    score = 0.1
    for indicator in completeness_indicators:
        if indicator.lower() in content.lower():
            score += 0.1

    return min(1.0, score)
