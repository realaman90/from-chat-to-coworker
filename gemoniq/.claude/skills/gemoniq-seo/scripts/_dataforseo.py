"""Shared DataForSEO HTTP helper + runtime dependency installer.

Imported by every script that talks to DataForSEO. Handles:
  1. Auto-installing `requests` if missing (so Claude.ai / ChatGPT sandboxes
     don't need a pre-bundled venv).
  2. Loading credentials in priority order: CLI flag > env var > .secrets.json.
  3. Wrapping the REST API with clean errors.

No credentials are ever hardcoded.
"""
from __future__ import annotations

import base64
import json
import os
import subprocess
import sys
import time
from typing import Any


# ---------- runtime dependency auto-install ----------

def _ensure(pkg: str, import_name: str | None = None) -> None:
    """Install pkg via pip if import_name (or pkg) can't be imported.

    Called at module load so sibling scripts can just `import requests`
    after importing this helper.
    """
    name = import_name or pkg
    try:
        __import__(name)
        return
    except ImportError:
        pass
    sys.stderr.write(f"[_dataforseo] installing missing dep: {pkg}\n")
    try:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "-q", pkg],
            stdout=sys.stderr,
            stderr=sys.stderr,
        )
    except Exception as e:
        sys.stderr.write(
            f"[_dataforseo] pip install failed for {pkg}: {e}\n"
            f"  run manually: pip install {pkg}\n"
        )
        raise


_ensure("requests")

import requests  # noqa: E402  imported after auto-install


DATAFORSEO_BASE_URL = "https://api.dataforseo.com"


class DataForSEOError(RuntimeError):
    """Raised for any non-success condition talking to DataForSEO."""


class DataForSEO:
    def __init__(
        self,
        login: str,
        password: str,
        *,
        base_url: str = DATAFORSEO_BASE_URL,
        timeout: int = 60,
        sleep_seconds: float = 0.0,
    ):
        if not login or not password:
            raise DataForSEOError(
                "DataForSEO credentials missing. Set DATAFORSEO_LOGIN and "
                "DATAFORSEO_PASSWORD in your environment, pass --login/--password "
                "on the CLI, or create a .secrets.json inside the skill folder "
                "(see repo README)."
            )
        token = base64.b64encode(f"{login}:{password}".encode()).decode()
        self._headers = {
            "Authorization": f"Basic {token}",
            "Content-Type": "application/json",
        }
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout
        self._sleep_seconds = sleep_seconds

    def post(self, path: str, payload: Any) -> dict:
        """POST to DataForSEO. payload is what goes in the JSON body."""
        url = f"{self._base_url}{path}"
        try:
            r = requests.post(
                url,
                headers=self._headers,
                data=json.dumps(payload),
                timeout=self._timeout,
            )
        except requests.RequestException as e:
            raise DataForSEOError(f"request failed: {e}") from e

        if r.status_code >= 400:
            raise DataForSEOError(
                f"HTTP {r.status_code} from {path}: {r.text[:500]}"
            )

        try:
            data = r.json()
        except ValueError as e:
            raise DataForSEOError(
                f"non-JSON response from {path}: {r.text[:500]}"
            ) from e

        status = data.get("status_code")
        if status and status >= 40000:
            raise DataForSEOError(
                f"status {status} at {path}: {data.get('status_message')}"
            )

        if self._sleep_seconds > 0:
            time.sleep(self._sleep_seconds)

        return data

    def get(self, path: str) -> dict:
        url = f"{self._base_url}{path}"
        try:
            r = requests.get(url, headers=self._headers, timeout=self._timeout)
        except requests.RequestException as e:
            raise DataForSEOError(f"request failed: {e}") from e
        if r.status_code >= 400:
            raise DataForSEOError(
                f"HTTP {r.status_code} from {path}: {r.text[:500]}"
            )
        return r.json()

    @staticmethod
    def first_task_result(data: dict) -> list[dict]:
        """Pluck .tasks[0].result from a DataForSEO response, or raise."""
        tasks = data.get("tasks") or []
        if not tasks:
            raise DataForSEOError("no tasks in response")
        task = tasks[0]
        if task.get("status_code", 0) >= 40000:
            raise DataForSEOError(
                f"task {task.get('status_code')}: {task.get('status_message')}"
            )
        return task.get("result") or []


# ---------- credentials loading ----------

def _load_secrets_file() -> dict:
    """Look for .secrets.json in script dir, skill dir, or CWD.

    Schema: {"login": "...", "password": "...",
             "location": "...", "language": "..."}
    """
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(here, ".secrets.json"),
        os.path.join(os.path.dirname(here), ".secrets.json"),
        os.path.join(os.getcwd(), ".secrets.json"),
    ]
    for path in candidates:
        if os.path.isfile(path):
            try:
                with open(path, "r") as fh:
                    data = json.load(fh)
                if isinstance(data, dict):
                    return data
            except (OSError, ValueError):
                continue
    return {}


def get_client(
    cli_login: str | None = None,
    cli_password: str | None = None,
) -> DataForSEO:
    """Build a DataForSEO client from the first available credential source.

    Priority: CLI flag > env var > .secrets.json > error.
    """
    secrets = _load_secrets_file()
    login = (
        (cli_login or "").strip()
        or os.environ.get("DATAFORSEO_LOGIN", "").strip()
        or str(secrets.get("login", "")).strip()
    )
    password = (
        (cli_password or "").strip()
        or os.environ.get("DATAFORSEO_PASSWORD", "").strip()
        or str(secrets.get("password", "")).strip()
    )
    sleep_s = float(os.environ.get("DATAFORSEO_SLEEP", "0") or 0)
    return DataForSEO(login, password, sleep_seconds=sleep_s)


def default_location(cli_override: str | None = None) -> str:
    if cli_override:
        return cli_override
    secrets = _load_secrets_file()
    return (
        os.environ.get("DATAFORSEO_LOCATION", "").strip()
        or str(secrets.get("location", "")).strip()
        or "United States"
    )


def default_language(cli_override: str | None = None) -> str:
    if cli_override:
        return cli_override
    secrets = _load_secrets_file()
    return (
        os.environ.get("DATAFORSEO_LANGUAGE", "").strip()
        or str(secrets.get("language", "")).strip()
        or "en"
    )


def die(msg: str, code: int = 1) -> None:
    """Print a clean error and exit."""
    sys.stderr.write(f"error: {msg}\n")
    sys.exit(code)
