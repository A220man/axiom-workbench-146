#!/usr/bin/env bash
# agent-teams detection - checks for Claude Code Agent Teams context
set -uo pipefail

# Check if Agent Teams experimental feature is enabled
TEAMS_ENV="${CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS:-}"
TEAMS_ENABLED=false

if [[ "$TEAMS_ENV" == "1" ]]; then
    TEAMS_ENABLED=true
fi

# Check for team configuration directory
TEAM_CONFIG=""
if [[ -d "$HOME/.claude/teams" ]]; then
    TEAM_CONFIG="$HOME/.claude/teams"
    # Find any team config
    TEAM_NAMES=($(ls -d "$HOME/.claude/teams"/*/ 2>/dev/null | xargs -I{} basename {}))
    if [[ ${#TEAM_NAMES[@]} -gt 0 ]]; then
        TEAM_CONFIG="${TEAM_CONFIG}/${TEAM_NAMES[0]}/config.json"
        if [[ ! -f "$TEAM_CONFIG" ]]; then
            TEAM_CONFIG=""
        fi
    else
        TEAM_CONFIG=""
    fi
else
    TEAM_CONFIG=""
fi

# Identify available Agent Teams tools
TOOLS=""
if [[ "$TEAMS_ENABLED" == "true" ]]; then
    TOOLS="Teammate SendMessage TaskList TaskCreate TaskUpdate TaskGet"
fi

# Output status
echo "Agent Teams status:"
echo "  Enabled: $TEAMS_ENABLED"
echo "  Team config: ${TEAM_CONFIG:-not found}"
echo "  Available tools: ${TOOLS:-none}"

# Exit code: 0 if enabled, 1 if not (for script testing)
if [[ "$TEAMS_ENABLED" == "true" ]]; then
    exit 0
else
    exit 1
fi
