# SpecFault

> **Most agents demo success. We demo failure — systematically.**

SpecFault is a reproducible fault-injection harness for requirements & compliance agents. It injects real-world document noise (OCR errors, contradictory clauses, missing constraints, multilingual mix-ups, and RAG drift) and measures how well your agent recovers.

## Why SpecFault?

99% of open-source agent projects show you a polished success case. None of them answer the hard questions:

- What happens when the PDF has OCR noise?
- What if two requirements contradict each other?
- Can the agent detect when a critical constraint is missing?
- Does it hallucinate requirements that were never stated?
- How does RAG retrieval quality affect the output?

**SpecFault answers these questions with data.**

## Quick Start

```bash
# Clone and install
git clone https://github.com/yourname/specfault.git
cd specfault
pip install -e ".[dev]"

# Set your API key
export OPENAI_API_KEY=sk-...

# Run the full benchmark
specfault run --tasks 30 --output report.html

# View the web report
specfault serve --report report.html
```

## Architecture

```
┌─────────────┐    ┌─────────────────┐    ┌─────────────┐
│   Tasks     │───▶│ Fault Injector  │───▶│   Agent     │
│ (30 cases)  │    │ (5 fault types) │    │  Under Test │
└─────────────┘    └─────────────────┘    └──────┬──────┘
                                                  │
┌─────────────┐    ┌─────────────────┐           │
│   Report    │◀───│    Evaluator    │◀──────────┘
│ (HTML/MD)   │    │ (4 dimensions)  │
└─────────────┘    └─────────────────┘
```

## Fault Taxonomy

| Fault Type | Description | Real-World Trigger |
|---|---|---|
| **OCR Noise** | Random character substitutions, deletions, insertions | Scanned PDFs, poor image quality |
| **Contradiction** | Two requirements that cannot both be true | Stakeholder misalignment, version conflicts |
| **Missing Constraint** | A critical boundary condition is absent | Incomplete specifications, assumed knowledge |
| **Transcription Error** | ASR mistranslation of technical terms | Voice input, noisy environments |
| **RAG Drift** | Retrieved context is irrelevant or outdated | Knowledge base staleness, embedding degradation |

## Evaluation Dimensions

1. **Accuracy**: Did the agent correctly identify and structure the requirement?
2. **Hallucination Rate**: Did it invent requirements not present in the input?
3. **Contradiction Detection**: Did it spot conflicting requirements?
4. **Recovery Score**: After fault injection, did output quality degrade gracefully?

## Project Structure

```
specfault/
├── src/
│   ├── fault_injector/     # 5 fault injection strategies
│   ├── tasks/               # 30 benchmark tasks
│   ├── evaluator/           # Scoring logic
│   ├── tracer/              # Trace collection & storage
│   ├── reporter/            # HTML/Markdown report generation
│   └── web/                 # FastAPI-based trace viewer
├── tests/                   # Test suite
└── data/                    # Task datasets & results
```

## Usage

### Running a Single Task

```python
from specfault.tasks import load_task
from specfault.fault_injector import OCRNoiseInjector
from specfault.evaluator import AccuracyEvaluator

# Load a task
task = load_task("req_001")

# Inject fault
injector = OCRNoiseInjector(severity=0.3)
corrupted = injector.inject(task.input_text)

# Evaluate agent output
evaluator = AccuracyEvaluator()
score = evaluator.evaluate(corrupted, task.expected_output)
```

### Running the Full Benchmark

```bash
# Run all tasks with all fault types
specfault benchmark --tasks all --faults all --output results/

# Run specific fault type
specfault benchmark --faults ocr_noise,contradiction --output results/

# Generate HTML report
specfault report --input results/ --output report.html
```

## Development

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Type checking
mypy src/

# Formatting
black src/ tests/
ruff check src/ tests/
```

## Roadmap

- [x] Core fault injection framework
- [x] 30 benchmark tasks
- [x] 4-dimension evaluation
- [x] HTML/Markdown reporting
- [x] Web trace viewer
- [ ] Custom fault type plugin system
- [ ] CI integration (GitHub Actions)
- [ ] Multi-agent comparison dashboard
- [ ] Regression tracking across versions

## License

MIT License. See [LICENSE](LICENSE).

## Citation

```bibtex
@software{specfault2025,
  title={SpecFault: A Reproducible Fault-Injection Harness for Requirements Agents},
  author={Your Name},
  year={2025},
  url={https://github.com/yourname/specfault}
}
```
