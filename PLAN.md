# Product development plan

Each round completes one feature or repair. Future items are planned, not implemented claims.

## Current round

agent-teams-support

## Roadmap

### brainstorming-efficiency — Split monolithic plan into task directory

Status: done

Acceptance:
- Plan can be stored as docs/plans/YYYY-MM-DD-<topic>/ directory with overview.md and per-task files
- Overview.md contains task list with one-liners
- Each task file contains only that task's steps
- Subagent workflow uses TaskCreate entries to dispatch focused prompts

Implementation: `skills/brainstorming/SKILL.md modified to write plan directory structure`, `New directory: docs/plans/<date>-<topic>/ with overview.md and task files`, `impl.py generates directory-based plan structure`

Tests: `test_brainstorming_plan_split.py`

### task-done-test-result — Fix task-done to record test outcome properly

Status: done

Acceptance:
- task-done ledger records pass/fail outcome, not duration_ms as result
- For node --test, the result distinguishes passing from failing runs
- Ledger line shows test outcome evidence

Implementation: `skills/executing-plans/scripts/task-done modified to capture exit status`, `Result field shows pass/fail instead of last log line`

Tests: `test_task_done_outcome.py`

### agent-teams-support — Add agent teams skill detection and adaptation

Status: done

Acceptance:
- Skill detects CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 setting
- Team-aware adaptations for existing skills
- New agent-teams skill with team creation/management guidance

Implementation: `New skill: skills/agent-teams/SKILL.md`, `Detection utility for team context`, `Test: test_agent_teams_detection.py`

Tests: `test_agent_teams_detection.py`

