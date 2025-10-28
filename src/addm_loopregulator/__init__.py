"""
ADDM Loop Regulator: Cognitive Loop Control for LLM Chaining

This package provides intelligent, evidence-based decision making for LLM response
enhancement loops. Using Drift-Diffusion Model simulation, it determines whether to
continue iterating, enhance responses, or complete the workflow.
"""

__version__ = "1.0.0"
__author__ = "ADDM Framework Contributors"
__license__ = "MIT"

# Core imports
from .loopregulator import LoopRegulator

# Models and enums
from .models import (
    EvidenceQuality,
    DecisionMode,
    ActionCandidate,
    DDMOutcome,
)

# DDM components
from .ddm import (
    DDMConfig,
    MultiAlternativeDDM,
)

# Tools
from .tools import (
    generate_research_actions,
    generate_news_actions,
)

# Utils
from .utils import ContextManager, ResponseAssembler

__all__ = [
    # Version info
    "__version__",
    "__author__",
    "__license__",

    # Core classes
    "LoopRegulator",

    # Models
    "EvidenceQuality",
    "DecisionMode",
    "ActionCandidate",
    "DDMOutcome",

    # DDM
    "DDMConfig",
    "MultiAlternativeDDM",

    # Tools
    "generate_research_actions",
    "generate_news_actions",

    # Utils
    "ContextManager",
    "ResponseAssembler",
]


def get_version() -> str:
    """Return the current version."""
    return __version__
