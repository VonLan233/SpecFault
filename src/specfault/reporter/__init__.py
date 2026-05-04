"""Report generation (HTML and Markdown)."""

from __future__ import annotations

from pathlib import Path

from jinja2 import Template

from specfault.models import BenchmarkReport, EvaluationDimension, FaultType


HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>SpecFault Report</title>
    <style>
        body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; max-width: 1200px; margin: 0 auto; padding: 20px; background: #f5f5f5; }
        .header { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; border-radius: 8px; margin-bottom: 20px; }
        .header h1 { margin: 0; font-size: 2em; }
        .stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px; margin-bottom: 20px; }
        .stat-card { background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
        .stat-value { font-size: 2em; font-weight: bold; color: #667eea; }
        .stat-label { color: #666; font-size: 0.9em; }
        .dimension-scores { background: white; padding: 20px; border-radius: 8px; margin-bottom: 20px; }
        .dimension-bar { display: flex; align-items: center; margin: 10px 0; }
        .dimension-label { width: 200px; font-weight: 500; }
        .dimension-track { flex: 1; height: 24px; background: #e0e0e0; border-radius: 12px; overflow: hidden; }
        .dimension-fill { height: 100%; border-radius: 12px; transition: width 0.3s ease; }
        .dimension-fill.high { background: #4caf50; }
        .dimension-fill.medium { background: #ff9800; }
        .dimension-fill.low { background: #f44336; }
        .dimension-value { width: 60px; text-align: right; font-weight: bold; }
        .fault-breakdown { background: white; padding: 20px; border-radius: 8px; margin-bottom: 20px; }
        .fault-item { display: flex; justify-content: space-between; padding: 8px 0; border-bottom: 1px solid #eee; }
        .traces { background: white; padding: 20px; border-radius: 8px; }
        .trace-item { padding: 15px; margin: 10px 0; border-left: 4px solid #667eea; background: #f9f9f9; }
        .trace-passed { border-left-color: #4caf50; }
        .trace-failed { border-left-color: #f44336; }
        .trace-header { display: flex; justify-content: space-between; margin-bottom: 8px; }
        .trace-score { font-weight: bold; }
        .pass-badge { background: #4caf50; color: white; padding: 2px 8px; border-radius: 12px; font-size: 0.8em; }
        .fail-badge { background: #f44336; color: white; padding: 2px 8px; border-radius: 12px; font-size: 0.8em; }
    </style>
</head>
<body>
    <div class="header">
        <h1>SpecFault Report</h1>
        <p>Generated at {{ report.generated_at }}</p>
        <p>Report ID: {{ report.report_id }}</p>
    </div>

    <div class="stats">
        <div class="stat-card">
            <div class="stat-value">{{ report.total_tasks }}</div>
            <div class="stat-label">Total Tasks</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">{{ "%.1f" % (report.overall_pass_rate * 100) }}%</div>
            <div class="stat-label">Pass Rate</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">{{ report.traces | length }}</div>
            <div class="stat-label">Traces</div>
        </div>
    </div>

    <div class="dimension-scores">
        <h2>Dimension Scores</h2>
        {% for dim, score in report.dimension_averages.items() %}
        <div class="dimension-bar">
            <div class="dimension-label">{{ dim.value.replace('_', ' ').title() }}</div>
            <div class="dimension-track">
                <div class="dimension-fill {{ 'high' if score >= 0.7 else 'medium' if score >= 0.4 else 'low' }}" style="width: {{ score * 100 }}%"></div>
            </div>
            <div class="dimension-value">{{ "%.2f" % score }}</div>
        </div>
        {% endfor %}
    </div>

    <div class="fault-breakdown">
        <h2>Fault Type Breakdown</h2>
        {% for fault, count in report.fault_breakdown.items() %}
        <div class="fault-item">
            <span>{{ fault.value.replace('_', ' ').title() }}</span>
            <span>{{ count }} tasks</span>
        </div>
        {% endfor %}
    </div>

    <div class="traces">
        <h2>Execution Traces</h2>
        {% for trace in report.traces %}
        <div class="trace-item {{ 'trace-passed' if trace.evaluation and trace.evaluation.passed else 'trace-failed' }}">
            <div class="trace-header">
                <span><strong>{{ trace.task_id }}</strong> — {{ trace.fault_type.value.replace('_', ' ').title() }} ({{ trace.severity.value }})</span>
                <span>
                    {% if trace.evaluation %}
                        <span class="trace-score">{{ "%.2f" % trace.evaluation.overall_score }}</span>
                        <span class="{{ 'pass-badge' if trace.evaluation.passed else 'fail-badge' }}">
                            {{ 'PASS' if trace.evaluation.passed else 'FAIL' }}
                        </span>
                    {% else %}
                        <em>No evaluation</em>
                    {% endif %}
                </span>
            </div>
            <div>Trace ID: {{ trace.trace_id }}</div>
            {% if trace.evaluation %}
            <div style="margin-top: 8px; font-size: 0.9em; color: #666;">
                {% for ds in trace.evaluation.dimension_scores %}
                {{ ds.dimension.value.replace('_', ' ').title() }}: {{ "%.2f" % ds.score }}
                {% if not loop.last %} | {% endif %}
                {% endfor %}
            </div>
            {% endif %}
        </div>
        {% endfor %}
    </div>
</body>
</html>
"""


class HTMLReporter:
    """Generates HTML reports from benchmark results."""

    def generate(self, report: BenchmarkReport, output_path: Path) -> None:
        template = Template(HTML_TEMPLATE)
        html = template.render(report=report)
        output_path.write_text(html, encoding="utf-8")


class MarkdownReporter:
    """Generates Markdown reports from benchmark results."""

    def generate(self, report: BenchmarkReport, output_path: Path) -> None:
        lines = [
            "# SpecFault Benchmark Report",
            "",
            f"**Report ID:** {report.report_id}",
            f"**Generated:** {report.generated_at}",
            f"**Total Tasks:** {report.total_tasks}",
            f"**Pass Rate:** {report.overall_pass_rate * 100:.1f}%",
            "",
            "## Dimension Averages",
            "",
        ]

        for dim, score in report.dimension_averages.items():
            bar = "█" * int(score * 20) + "░" * (20 - int(score * 20))
            lines.append(f"- **{dim.value.replace('_', ' ').title()}:** {score:.2f} {bar}")

        lines.extend(["", "## Fault Type Breakdown", ""])
        for fault, count in report.fault_breakdown.items():
            lines.append(f"- {fault.value.replace('_', ' ').title()}: {count} tasks")

        lines.extend(["", "## Trace Summary", ""])
        for trace in report.traces:
            status = "✅ PASS" if trace.evaluation and trace.evaluation.passed else "❌ FAIL"
            score = f"{trace.evaluation.overall_score:.2f}" if trace.evaluation else "N/A"
            lines.append(f"- `{trace.task_id}` ({trace.fault_type.value}, {trace.severity.value}): {status} ({score})")

        output_path.write_text("\n".join(lines), encoding="utf-8")
