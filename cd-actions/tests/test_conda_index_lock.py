"""conda-index-lock.yml masks its token input before any other step."""

import json
import os
import subprocess
from pathlib import Path

import yaml

WORKFLOW = Path(__file__).parents[2] / ".github" / "workflows" / "conda-index-lock.yml"


def test_the_first_step_masks_the_token_input(tmp_path):
    steps = yaml.safe_load(WORKFLOW.read_text())["jobs"]["index"]["steps"]
    assert "env" not in steps[0]
    assert "inputs.nexus_token" not in str(steps[0])

    event = tmp_path / "event.json"
    event.write_text(json.dumps({"inputs": {"nexus_token": "user:pa%ss\r\n"}}))
    result = subprocess.run(
        ["bash", "-eo", "pipefail", "-c", steps[0]["run"]],
        env={**os.environ, "GITHUB_EVENT_PATH": str(event)},
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout.splitlines() == [
        "::add-mask::user:pa%25ss%0D%0A",
        "::add-mask::pa%25ss%0D%0A",
    ]
