"""FastAPI web application for trace viewer."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from specfault.models import Trace
from specfault.tracer import TraceStore


def create_app(report_path: str | None = None) -> FastAPI:
    app = FastAPI(title="SpecFault Trace Viewer")

    trace_store = TraceStore()

    @app.get("/", response_class=HTMLResponse)
    async def index() -> str:
        if report_path and Path(report_path).exists():
            return Path(report_path).read_text()
        return "<h1>SpecFault Trace Viewer</h1><p>Use /traces to view all traces.</p>"

    @app.get("/api/traces")
    async def list_traces() -> list[dict]:
        traces = trace_store.load_all()
        return [{"trace_id": t.trace_id, "task_id": t.task_id, "fault_type": t.fault_type.value} for t in traces]

    @app.get("/api/traces/{trace_id}")
    async def get_trace(trace_id: str) -> dict:
        trace = trace_store.load(trace_id)
        if not trace:
            raise HTTPException(status_code=404, detail="Trace not found")
        return trace.model_dump()

    return app
