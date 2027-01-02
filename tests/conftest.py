import json
import os
import subprocess
from collections.abc import Iterator
from pathlib import Path

import pytest
import slint_testing

PROJECT_DIR = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="session")
def app_command() -> list[str]:
    """Builds the application with support for UI tests, and returns the command to launch it."""
    output = subprocess.run(
        [
            "cargo",
            "build",
            "--features",
            "slint/system-testing",
            "--message-format=json-render-diagnostics",
        ],
        cwd=PROJECT_DIR,
        # Makes the element ids from the .slint files available to the tests
        env=os.environ | {"SLINT_EMIT_DEBUG_INFO": "1"},
        stdout=subprocess.PIPE,
        check=True,
    ).stdout
    messages = [json.loads(line) for line in output.splitlines()]
    return [m["executable"] for m in messages if m.get("executable")]


@pytest.fixture
def window(app_command: list[str]) -> Iterator[slint_testing.Window]:
    """Launches the application for each test, and closes it afterwards."""
    with slint_testing.Application(app_command) as app:
        window = app.first_window
        assert window is not None
        yield window
