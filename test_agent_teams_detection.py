"""Test for agent teams skill detection of CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 setting."""

import subprocess
import os


def test_detection_without_env_var():
    """Without CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS, skill should report disabled."""
    result = subprocess.run(
        ["bash", "skills/agent-teams/detect.sh"],
        capture_output=True,
        text=True,
    )
    assert result.returncode != 0, "Should not be enabled without env var"
    assert "Enabled: false" in result.stdout, "Should report disabled"


def test_detection_with_env_var_set_to_one():
    """With CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1, skill should report enabled."""
    env = os.environ.copy()
    env["CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS"] = "1"
    result = subprocess.run(
        ["bash", "skills/agent-teams/detect.sh"],
        capture_output=True,
        text=True,
        env=env,
    )
    assert result.returncode == 0, "Should be enabled with env var set to 1"
    assert "Enabled: true" in result.stdout, "Should report enabled"


def test_detection_with_env_var_set_to_zero():
    """With CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=0, skill should report disabled."""
    env = os.environ.copy()
    env["CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS"] = "0"
    result = subprocess.run(
        ["bash", "skills/agent-teams/detect.sh"],
        capture_output=True,
        text=True,
        env=env,
    )
    assert result.returncode != 0, "Should not be enabled with env var set to 0"
    assert "Enabled: false" in result.stdout, "Should report disabled"
