# agent-teams Skill

**Purpose**: Detect Claude Code Agent Teams context and provide team-aware adaptations.

**Detection**:
- Checks for `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` environment variable setting
- Detects presence of team configuration at `~/.claude/teams/{team-name}/config.json`
- Identifies available Agent Teams tools: `Teammate`, `SendMessage`, `TaskList`, `TaskCreate`, `TaskUpdate`, `TaskGet`

**Documentation**:
- Skill detects whether Agent Teams experimental feature is enabled via `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`
- When enabled, provides team context awareness for downstream skills
- Reports available team tools and configuration status

**Usage**:
```
/agent-teams status
```

**Output when enabled**:
```
Agent Teams: enabled (CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1)
Team config: <path or "not found")
Available tools: Teammate, SendMessage, TaskList, TaskCreate, TaskUpdate, TaskGet
```

**Output when disabled**:
```
Agent Teams: disabled (CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS not set or set to 0)
Team config: <path or "not found")
Available tools: (none - subagent tools only)
