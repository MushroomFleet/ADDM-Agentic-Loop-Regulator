# ADDM Loop Regulator

**Cognitive-Plausible Loop Regulation for LLM Response Chaining**

The ADDM Loop Regulator extends the Agentic Drift-Diffusion Model (ADDM) Framework with sophisticated loop control capabilities. It enables intelligent, evidence-based decisions about whether to continue enhancing AI responses, acting as a cognitive loop regulator with realistic decision timings and confidence-based termination.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 🚀 Key Features

- **Ternary Decision Making**: Enhance Response / Research More / Complete & Assemble
- **Cognitive DDM Simulation**: Realistic reaction times and confidence modeling
- **Dynamic Context Management**: 32K threshold with intelligent summarization
- **File Chunking**: Automatic 32KB chunking with metadata headers
- **Workflow Modes**: Specialized logic for Research Assembly and News Analysis
- **Confidence-Based Termination**: Parameterized thresholds for automated completion

## 📦 Installation

### Prerequisites
- Python 3.8+
- OpenRouter API key (for LLM access)

### Quick Install
```bash
# Clone or download this repository
git clone https://github.com/MushroomFleet/ADDM-Agentic-Loop-Regulator
cd ADDM-Agentic-Loop-Regulator

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

### Configuration
Set your OpenRouter API key:
```bash
# Option 1: Environment variable
export OPENROUTER_API_KEY="your_key_here"

# Option 2: Create .env file
echo "OPENROUTER_API_KEY=your_key_here" > .env
```

## 🎯 Quick Start

### Research Assembly Mode
```python
from addm_loopregulator import LoopRegulator

# Initialize for research work
regulator = LoopRegulator(
    api_key="your_openrouter_key",
    workflow_mode="research_assembly",
    confidence_threshold=0.95  # Very high for demo
)

# Run iterative enhancement
result = regulator.execute_workflow(
    initial_prompt="Explain quantum computing basics",
    output_prefix="quantum_research"
)

print(f"Enhanced across {result['iterations']} iterations!")
print(f"Content chunked into {len(result['chunked_files'])} files")
```

### News Analysis Mode
```python
from addm_loopregulator import LoopRegulator

# Initialize for news analysis
regulator = LoopRegulator(
    api_key="your_openrouter_key",
    workflow_mode="news_analysis",
    confidence_threshold=0.70
)

# Run depth enhancement
result = regulator.execute_workflow(
    initial_prompt="What happened with AI regulation recently?",
    output_prefix="ai_news_analysis"
)

print(f"Analysis completed in {result['iterations']} steps")
```

## 🏗️ Architecture Overview

```
ADDM Loop Regulator
├── Models (ActionCandidate, DDMOutcome)
├── DDM Engine (evidence-based decision making)
└── Workflow Modes
    ├── Research Assembly: Multi-phase validation
    └── News Analysis: Depth and perspective enhancement
```

### Core Components

#### LoopRegulator Class
- **Inherits from ADDM Agent**: Full cognitive modeling capabilities
- **Workflow-Specific Tools**: Domain-tailored enhancement functions
- **Context Management**: Automatic summarization over 32K chars
- **File Assembly**: Intelligent chunking with metadata preservation

#### Decision Modes
- **`research_assembly`**: Iterative scientific validation and depth enhancement
- **`news_analysis`**: Progressive news perspective and factual verification

## ⚙️ Configuration Options

### Basic Configuration
```python
LoopRegulator(
    api_key="your_key",
    workflow_mode="research_assembly",  # or "news_analysis"

    # Loop control
    max_iterations=10,
    confidence_threshold=0.75,

    # Context management
    context_threshold=32768,  # 32K before summarization

    # Output control
    chunk_size=32768,        # 32K file chunks
)
```

### Workflow-Specific Settings

#### Research Assembly
- **Lower Confidence Threshold**: 0.70-0.80 (more conservative)
- **Higher Max Iterations**: 8-12 (complex topics need depth)
- **Context Conservative**: 32K+ (technical detail preservation)

#### News Analysis
- **Moderate Confidence**: 0.75-0.85 (balance speed/accuracy)
- **Fewer Iterations**: 4-8 (news is time-sensitive)
- **Efficient Context**: 24K (news is concise)

## 📊 Output Format

### Generated Files
```
quantum_research_[workflow_id]_chunk_1.txt
quantum_research_[workflow_id]_chunk_2.txt
...
```

### Metadata Headers
```text
ADDM Loop Regulator Response Chunk
Workflow ID: ab2399a3
Chunk: 1/2
Generated: 2025-10-28 11:09:35

Metadata:
workflow_mode: research_assembly
iterations: 5
final_decision: max_iterations_reached
confidence_threshold: 0.95
total_chars: 32898

[Content follows...]
```

### Result Dictionary
```python
{
    'workflow_id': 'ab2399a3',
    'iterations': 5,
    'final_decision': 'max_iterations_reached',
    'total_chars': 32898,
    'chunked_files': ['file1.txt', 'file2.txt'],
    'all_responses': [...],  # All iteration responses
    'context_summary': '...' # Final context state
}
```

## 🔬 How It Works

### Ternary Decision Process

1. **Generate Actions**: Analyze content with workflow-specific metrics
   ```python
   # Research: Quality gaps, citation depth, methodology coverage
   # News: Depth analysis, perspective breadth, factual verification
   ```

2. **DDM Simulation**: Evidence accumulation across simulated trials
   ```python
   outcome = ddm.simulate_decision(actions)
   ```

3. **Decision Logic**: Select among ternary options based on confidence
   ```python
   if confidence > threshold: complete()
   elif selected == "enhance": continue_loop()
   else: terminate()
   ```

### Workflow-Specific Logic

#### Research Assembly
- **Quality Assessment**: Citation density, methodology rigor, evidence gaps
- **Enhancement Prompts**: "Conduct deeper validation of scientific claims..."
- **Termination**: Only when comprehensive evidence coverage achieved

#### News Analysis
- **Depth Metrics**: Stakeholder perspectives, historical context, impact analysis
- **Enhancement Prompts**: "Add background and multiple viewpoints..."
- **Termination**: When balanced coverage and verification completed

## 🧪 Testing

### Run Examples
```bash
# Test research assembly
python examples/research_assembly_demo.py

# Test news analysis
python examples/news_analysis_demo.py
```

### Manual Testing
```python
# Quick validation
from addm_loopregulator import LoopRegulator

regulator = LoopRegulator("test_key", "research_assembly")
print("✓ Initialization successful")
```

## 🤝 Contributing

### Repository Structure
```
standalone/
├── src/addm_loopregulator/    # Core package
├── examples/                  # Usage demos
├── docs/                     # Documentation
├── requirements.txt          # Dependencies
└── README.md                 # This file
```

### Development Setup
```bash
# Fork and clone
git clone https://github.com/MushroomFleet/ADDM-Agentic-Loop-Regulator
cd ADDM-Agentic-Loop-Regulator

# Set up environment (same as installation)
python -m venv venv && venv\Scripts\activate
pip install -r requirements.txt

# Run tests
python -m pytest tests/
```

## 📄 License

MIT License - see [LICENSE](LICENSE) for details.

## 🔗 Links

- [ADDM Framework (Parent)](https://github.com/MushroomFleet/Agentic-DDM-Framework)
- [OpenRouter API](https://openrouter.ai/)
- [Research Paper](https://example.com/admd-research)

## 🎓 Citation

If you use this software in research:

```bibtex
@software{addm_loopregulator,
  title={ADDM Loop Regulator: Cognitive Loop Control for LLM Chaining},
  author={Drift Johnson},
  url={https://github.com/MushroomFleet/ADDM-Agentic-Loop-Regulator},
  version={1.0.0},
  year={2025}
}
```
### Donate:


[![Ko-Fi](https://cdn.ko-fi.com/cdn/kofi3.png?v=3)](https://ko-fi.com/driftjohnson)
---

**ADDM Loop Regulator**: Because AI decision-making should be as thoughtful as AI reasoning. 🧠✨
