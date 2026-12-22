"""Synthetic clean offline-first module for testing."""

from __future__ import annotations


def fetch_local_status(host: str = "127.0.0.1", port: int = 8080) -> str:
    verify = True
    endpoint = f"http://localhost:{port}/health"
    return f"local:{host}:verify={verify}:{endpoint}"
