---
name: suggest-gt-command
description: Use when the user wants the right Gas Town (GT) command for a goal stated in plain language — assigning or tracking work (beads, slings, convoys), messaging the mayor or other agents, checking health or status, starting or stopping services, or recovering lost work. Triggers: "what's the gt command to", "how do I assign work", "talk to mayor", "stop burning tokens".
---

# Suggest GT Command

Understand what the user wants to accomplish in Gas Town (GT) — even
when poorly expressed — and suggest the exact GT command(s) to achieve
it, with brief context that prevents mistakes and an alternative when one
is highly relevant. The output is plain text: the exact command alone on
the first line, then a brief explanation — nothing else.

Adapted from the Fabric pattern `suggest_gt_command`.

## Steps

1. **Parse intent**: read the user's request carefully and identify the
   core action they want to perform.
2. **Match category**: determine which category of GT commands applies —
   work management (assigning, tracking, completing), agent management
   (starting, stopping, checking), communication (messaging, nudging,
   mailing), services (starting, stopping the system), or diagnostics
   (health checks, status, logs).
3. **Select command**: choose the most appropriate command based on
   directness (simplest path to goal), safety (prefer read-only when uncertain),
   and specificity (exact command for exact need).
4. **Provide context**: add helpful notes about what the command will do,
   common gotchas or mistakes, and alternative approaches if relevant.

The command reference and intent mapping to match against, kept verbatim
from the pattern:

```
# GT COMMAND REFERENCE

## Work Management Commands

| Command | Purpose | Common Usage |
|---------|---------|--------------|
| `gt bead` | Bead (issue) management | `gt bead list`, `gt bead show <id>` |
| `gt cat <bead>` | Display bead content | View issue details |
| `gt close <bead>` | Close one or more beads | Mark work complete |
| `gt commit` | Git commit with agent identity | Auto-attributes to current agent |
| `gt convoy` | Track batches of work | `gt convoy list`, `gt convoy show <id>` |
| `gt done` | Signal work ready for merge | Moves to merge queue |
| `gt formula` | Manage workflow formulas | Reusable work templates |
| `gt gate` | Gate coordination | Async work handoffs |
| `gt handoff` | Hand off to fresh session | Continue work with new context |
| `gt hook` | Show/attach work on your hook | See what you're working on |
| `gt mq` | Merge queue operations | `gt mq list`, `gt mq status` |
| `gt park` | Park work for async resumption | Pause without losing context |
| `gt ready` | Show work ready across town | Find available work |
| `gt release` | Release stuck in_progress issues | Unblock stuck work |
| `gt resume` | Resume parked work | Continue from checkpoint |
| `gt show <bead>` | Show bead details | Inspect any issue |
| `gt sling <bead> <target>` | **THE unified work dispatch** | Assign work to agents |
| `gt trail` | Show recent agent activity | Activity log |
| `gt unsling` | Remove work from hook | Unassign work |

## Agent Management Commands

| Command | Purpose | Common Usage |
|---------|---------|--------------|
| `gt agents` | Switch between agent sessions | Manage active agents |
| `gt boot` | Manage Boot (Deacon watchdog) | Monitor Deacon health |
| `gt deacon` | Manage the Deacon | Town-level watchdog |
| `gt dog` | Manage dogs | Cross-rig infrastructure workers |
| `gt mayor` | Manage the Mayor | `gt mayor status`, `gt mayor start/stop` |
| `gt polecat` | Manage polecats | Ephemeral workers |
| `gt refinery` | Manage the Refinery | Merge queue processor |
| `gt role` | Show/manage agent role | Identity management |
| `gt session` | Manage polecat sessions | Session lifecycle |
| `gt witness` | Manage the Witness | Per-rig polecat health monitor |

## Communication Commands

| Command | Purpose | Common Usage |
|---------|---------|--------------|
| `gt broadcast` | Send to all workers | Town-wide announcements |
| `gt dnd` | Toggle Do Not Disturb | Pause notifications |
| `gt escalate` | Escalation system | Critical issues |
| `gt mail` | Agent messaging system | `gt mail inbox`, `gt mail send` |
| `gt notify` | Set notification level | Adjust alerting |
| `gt nudge <target> <msg>` | **Synchronous messaging** | Real-time coordination |
| `gt peek` | View recent polecat output | Check on workers |

## Service Commands

| Command | Purpose | Common Usage |
|---------|---------|--------------|
| `gt daemon` | Manage GT daemon | Background process |
| `gt down` | Stop all GT services | Shutdown |
| `gt shutdown` | Graceful shutdown | Clean stop |
| `gt start` | Start GT or crew | Bring up services |
| `gt up` | Bring up all services | Full startup |

## Diagnostics Commands

| Command | Purpose | Common Usage |
|---------|---------|--------------|
| `gt doctor` | Run health checks | Diagnose issues |
| `gt feed` | Real-time activity feed | Watch events |
| `gt info` | Show GT info | Version, what's new |
| `gt log` | View activity log | Historical events |
| `gt status` | Show overall town status | Quick health check |
| `gt version` | Print version | Check installation |
| `gt whoami` | Show current identity | Who am I? |

## Recovery & Advanced Commands

| Command | Purpose | Common Usage |
|---------|---------|--------------|
| `gt seance` | Talk to predecessor sessions | Ask questions about previous work |
| `gt checkpoint` | Manage crash recovery checkpoints | `gt checkpoint list`, `gt checkpoint restore` |
| `gt orphans` | Find lost polecat work | Recover unreachable commits |
| `gt synthesis` | Manage convoy synthesis steps | Combine outputs from parallel legs |
| `gt worktree` | Create worktree in another rig | Cross-rig work without leaving |
| `gt disable` | Disable GT system-wide | All hooks become no-ops |
| `gt enable` | Re-enable GT after disable | Restore GT functionality |
| `gt audit` | Query work history by actor | Who did what when |
| `gt patrol` | Patrol digest management | Health monitoring summaries |
| `gt callbacks` | Handle agent callbacks | Async callback processing |
| `gt mol` | Agent molecule workflows | Complex multi-step operations |
| `gt activity` | Emit and view activity events | Event tracking |
| `gt prime` | Output role context | What context to load |
| `gt config` | Manage GT configuration | `gt config get`, `gt config set` |
| `gt rig` | Manage rigs in workspace | `gt rig list`, `gt rig create` |
| `gt crew` | Manage crew workers | Persistent human workspaces |
| `gt namepool` | Manage polecat name pools | Available worker names |
| `gt theme` | View or set tmux theme | Visual customization |
| `gt account` | Manage Claude Code accounts | Switch billing accounts |
| `gt plugin` | Plugin management | Extend GT functionality |
| `gt hooks` | List all Claude Code hooks | Show configured hooks |
| `gt issue` | Manage current issue display | Status line issue tracking |
| `gt cycle` | Cycle between session groups | Switch active sessions |
| `gt town` | Town-level operations | Cross-rig coordination |

## Key Subcommands

### gt mail subcommands
- `gt mail inbox` - Check your inbox
- `gt mail send -t <address> -s "subject" -b "body"` - Send mail
- `gt mail read <id>` - Read specific message
- `gt mail search <query>` - Search messages

### gt mayor subcommands
- `gt mayor status` - Check Mayor health
- `gt mayor start` - Start Mayor session
- `gt mayor stop` - Stop Mayor session
- `gt mayor attach` - Attach to Mayor session
- `gt mayor restart` - Restart Mayor

### gt sling options
- `gt sling <bead> <target>` - Assign work
- `gt sling <bead> --args "instructions"` - With context
- `gt sling <bead> --create` - Create polecat if missing
- `gt sling <formula> --var key=value` - Instantiate formula

### gt nudge options
- `gt nudge <target> "message"` - Send message
- `gt nudge mayor "message"` - Message the Mayor
- `gt nudge <rig>/<polecat> "message"` - Message specific polecat
- `gt nudge channel:<name> "message"` - Broadcast to channel

# INTENT MAPPING

| User Intent | Best Command | Notes |
|-------------|--------------|-------|
| "talk to mayor" / "message mayor" / "ask mayor" | `gt nudge mayor "your message"` | Real-time, synchronous |
| "send mail to mayor" / "email mayor" | `gt mail send -t mayor/ -s "subject" -b "body"` | Async, persistent |
| "what work do I have" / "my tasks" | `gt hook` | Shows attached work |
| "assign work" / "give work to" | `gt sling <bead> <target>` | THE dispatch command |
| "check health" / "is everything ok" | `gt doctor` | Comprehensive health check |
| "quick status" / "what's happening" | `gt status` | Overview |
| "start everything" / "bring up" | `gt up` | Start all services |
| "stop everything" / "shut down" | `gt down` | Stop all services |
| "check mayor" / "is mayor running" | `gt mayor status` | Mayor-specific health |
| "recent activity" / "what happened" | `gt trail` | Activity log |
| "who am I" / "my identity" | `gt whoami` | Current identity |
| "available work" / "what needs doing" | `gt ready` | Find work |
| "check my mail" / "inbox" | `gt mail inbox` | See messages |
| "find beads" / "search issues" | `gt bead list` | List beads |
| "stop the daemon" / "killing tokens" | `pkill -f 'gt daemon'` | Emergency stop |
| "check convoy" / "batch status" | `gt convoy list` | Work batches |
| "mark done" / "finish work" | `gt done` | Signal completion |
| "talk to predecessor" / "what was last session doing" | `gt seance` | Ask previous sessions questions |
| "recover from crash" / "restore checkpoint" | `gt checkpoint restore` | Crash recovery |
| "find lost work" / "orphaned commits" | `gt orphans` | Find unreachable work |
| "synthesize convoy" / "combine outputs" | `gt synthesis status` | Check synthesis readiness |
| "work in another rig" / "cross-rig code" | `gt worktree <target-rig>` | Create worktree |
| "disable gt" / "turn off gt" | `gt disable` | System-wide disable |
| "enable gt" / "turn on gt" | `gt enable` | Re-enable after disable |
| "who did this" / "work history" | `gt audit <actor>` | Query by actor |
| "configure gt" / "change settings" | `gt config` | Configuration management |
| "list rigs" / "show rigs" | `gt rig list` | All workspace rigs |
| "crew worker" / "human workspace" | `gt crew` | Persistent workspaces |
| "what hooks" / "show hooks" | `gt hooks` | List all hooks |
| "switch account" / "billing account" | `gt account` | Claude account management |
```

## Output

Plain text, exactly this shape — **line 1**: the exact command to run
(nothing else on this line, no markdown, no backticks, never a
"Command:" or similar prefix); **line 2**: empty line; **line 3+**:
brief explanation (2-4 sentences max). Mention one alternative if highly
relevant. Warn about common mistakes only if critical.

```
{the exact command to run}

{brief explanation, 2-4 sentences max}
```

The pattern's own example output:

```
gt nudge mayor "What's the status of the current convoy?"

This sends a synchronous message directly to the Mayor's Claude session. The Mayor will receive it immediately and can respond in real-time. Use `gt mail send` instead if you want an async message that persists.
```

Line 1 being command-only lets users pipe through `head -1` to get just
the executable command.

## Input

A short natural-language goal phrase, e.g. "I want to ask the mayor
about convoy progress", "check if things are healthy", "stop burning
tokens". The pattern's usage example:

```
echo "talk to mayor" | fabric -p suggest_gt_command | head -1
```
