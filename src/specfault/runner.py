"""CLI entry point for SpecFault."""

from __future__ import annotations

import asyncio
from pathlib import Path

import click
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table

from specfault.config import get_settings
from specfault.evaluator import Evaluator
from specfault.fault_injector.contradiction import ContradictionInjector
from specfault.fault_injector.missing_constraint import MissingConstraintInjector
from specfault.fault_injector.ocr_noise import OCRNoiseInjector
from specfault.fault_injector.rag_drift import RAGDriftInjector
from specfault.fault_injector.transcription_error import TranscriptionErrorInjector
from specfault.models import BenchmarkReport, FaultType, Severity
from specfault.reporter import HTMLReporter, MarkdownReporter
from specfault.tasks.dataset import load_all_tasks, load_task
from specfault.tracer import TraceStore, Tracer
from specfault.web.app import create_app

console = Console()

FAULT_INJECTORS = {
    FaultType.OCR_NOISE: OCRNoiseInjector,
    FaultType.CONTRADICTION: ContradictionInjector,
    FaultType.MISSING_CONSTRAINT: MissingConstraintInjector,
    FaultType.TRANSCRIPTION_ERROR: TranscriptionErrorInjector,
    FaultType.RAG_DRIFT: RAGDriftInjector,
}


@click.group()
def cli() -> None:
    """SpecFault: A reproducible fault-injection harness for requirements agents."""
    pass


@cli.command()
@click.option("--tasks", "task_ids", multiple=True, help="Task IDs to run (default: all)")
@click.option("--faults", "fault_types", multiple=True, help="Fault types to inject (default: all)")
@click.option("--severity", default="medium", help="Fault severity (light/medium/severe)")
@click.option("--output", "output_dir", default="results", help="Output directory")
def benchmark(task_ids: tuple, fault_types: tuple, severity: str, output_dir: str) -> None:
    """Run the full benchmark suite."""
    settings = get_settings()
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    tasks = [load_task(tid) for tid in task_ids] if task_ids else load_all_tasks()
    faults = [FaultType(ft) for ft in fault_types] if fault_types else list(FaultType)
    sev = Severity(severity)

    console.print(f"[bold blue]Running benchmark:[/] {len(tasks)} tasks × {len(faults)} fault types")

    evaluator = Evaluator()
    trace_store = TraceStore(output_path / "traces")
    trace_store.clear()

    traces = []

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console,
    ) as progress:
        total = len(tasks) * len(faults)
        task_progress = progress.add_task("Running benchmark...", total=total)

        for task in tasks:
            for fault_type in faults:
                progress.update(task_progress, advance=1, description=f"Processing {task.id} with {fault_type.value}")

                injector_cls = FAULT_INJECTORS[fault_type]
                injector = injector_cls(severity=sev)
                injected = injector.inject(task)

                tracer = Tracer(task.id, fault_type.value, sev.value)
                tracer.add_step("inject", {"fault_type": fault_type.value}, {"corrupted_input": injected.corrupted_input[:200]})

                # Simulate agent execution (placeholder)
                agent_output = {"requirements": task.expected_output.get("requirements", [])}
                tracer.set_output(agent_output)
                tracer.add_step("agent", {"input": injected.corrupted_input[:200]}, {"output": agent_output})

                evaluation = evaluator.evaluate(injected, agent_output)
                tracer.set_evaluation(evaluation)

                trace = tracer.to_trace()
                trace_store.save(trace)
                traces.append(trace)

    # Generate report
    fault_breakdown = {}
    dim_sums: dict = {}
    dim_counts: dict = {}
    passed_count = 0

    for trace in traces:
        fault_breakdown[trace.fault_type] = fault_breakdown.get(trace.fault_type, 0) + 1
        if trace.evaluation:
            if trace.evaluation.passed:
                passed_count += 1
            for ds in trace.evaluation.dimension_scores:
                dim_sums[ds.dimension] = dim_sums.get(ds.dimension, 0.0) + ds.score
                dim_counts[ds.dimension] = dim_counts.get(ds.dimension, 0) + 1

    dim_averages = {dim: (dim_sums[dim] / dim_counts[dim] if dim_counts[dim] > 0 else 0.0) for dim in dim_sums}

    report = BenchmarkReport(
        total_tasks=len(traces),
        fault_breakdown=fault_breakdown,
        dimension_averages=dim_averages,
        overall_pass_rate=passed_count / len(traces) if traces else 0.0,
        traces=traces,
    )

    HTMLReporter().generate(report, output_path / "report.html")
    MarkdownReporter().generate(report, output_path / "report.md")

    console.print(f"[bold green]Benchmark complete![/]")
    console.print(f"  HTML report: {output_path / 'report.html'}")
    console.print(f"  Markdown report: {output_path / 'report.md'}")
    console.print(f"  Pass rate: {report.overall_pass_rate * 100:.1f}%")


@cli.command()
@click.option("--report", "report_path", required=True, help="Path to report HTML file")
@click.option("--host", default="127.0.0.1", help="Host to bind")
@click.option("--port", default=8080, help="Port to listen on")
def serve(report_path: str, host: str, port: int) -> None:
    """Serve the web report viewer."""
    app = create_app(report_path)
    console.print(f"[bold green]Starting server at http://{host}:{port}[/]")
    import uvicorn
    uvicorn.run(app, host=host, port=port)


@cli.command()
def list_tasks() -> None:
    """List all available benchmark tasks."""
    tasks = load_all_tasks()
    table = Table(title="Benchmark Tasks")
    table.add_column("ID", style="cyan")
    table.add_column("Name", style="green")
    table.add_column("Category", style="yellow")

    for task in tasks:
        table.add_row(task.id, task.name, task.category)

    console.print(table)


if __name__ == "__main__":
    cli()
