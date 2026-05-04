# DECISIONS.md

## Why this project exists

Most agent demos show success. We need to systematically study failure — specifically for requirements/compliance agents that process messy enterprise documents. This is the gap SpecFault fills.

## Architecture Decisions

### 1. Fault Injection as First-Class Citizen

**Decision**: Faults are not an afterthought. They are a core abstraction with a plugin-style base class.

**Rationale**: We want to easily add new fault types. A clean base class with `inject()` and `restore()` methods makes this straightforward.

**Trade-off**: Slightly more boilerplate than inline string manipulation, but enables systematic extension.

### 2. Task-Centric Design

**Decision**: Everything revolves around `Task` objects that encapsulate input, expected output, and metadata.

**Rationale**: Makes it easy to add new benchmark scenarios without touching core logic.

### 3. Multi-Dimensional Scoring

**Decision**: Four dimensions — Accuracy, Hallucination, Contradiction Detection, Recovery — rather than a single pass/fail score.

**Rationale**: A single score hides important failure modes. We want granular insight.

### 4. Trace-First Observability

**Decision**: Every run produces a structured trace with full decision chain, not just a score.

**Rationale**: When an agent fails, you need to know *why*. Traces enable debugging and improvement.

### 5. HTML + Markdown Dual Reporting

**Decision**: Generate both HTML (for demos) and Markdown (for GitHub/docs) reports.

**Rationale**: Different audiences need different formats. HTML is good for sharing; Markdown is good for version control.

## Tech Stack Decisions

### Python 3.11+

**Why**: Type hints, pattern matching, better asyncio support. AgenticAI already uses it.

### LangGraph for Agent Under Test

**Why**: We need a real agent pipeline to evaluate. LangGraph provides stateful, observable workflows. We reuse AgenticAI's proven architecture.

### Pydantic v2 for Models

**Why**: Runtime validation, JSON serialization, type safety. Essential for reproducible experiments.

### FastAPI + Jinja2 for Web Viewer

**Why**: Lightweight, fast to develop, good async support. Jinja2 templates are easy to customize.

### Click + Rich for CLI

**Why**: Click provides robust CLI structure. Rich gives beautiful terminal output for reports.

## What We Deliberately Did NOT Build

1. **Custom Agent Framework**: We use LangGraph, not a from-scratch framework. We are evaluating agents, not building yet another framework.

2. **Production Deployment**: This is a research/evaluation tool, not a SaaS. No auth, no multi-tenancy, no billing.

3. **Real-Time Streaming**: The web viewer shows completed traces, not live runs. Keeps scope manageable.

## Future Decisions to Revisit

1. **Fault Severity Levels**: Currently 0.0-1.0 float. May need discrete levels (light/medium/severe) for better interpretability.

2. **Task Format**: Currently text-based. May need structured formats (JSON, tables) for more complex scenarios.

3. **Evaluation Automation**: Currently LLM-as-judge for some dimensions. May need deterministic metrics where possible.
