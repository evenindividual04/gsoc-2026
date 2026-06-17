# Shared Session Protocol

## Session Start (every agent, every session)
1. Read `state/master.json` — current status of all tracks
2. Read `state/clusters/<cluster>.json` — cluster-specific context
3. Read most recent file in `logs/` — what happened last session
4. Read `tasks/lessons.md` — rules from past corrections. Apply them proactively.
5. Read your own `agents/<path>/CLAUDE.md` for specialized instructions
6. Proceed with task

## Session End (every agent, every session)
1. Update `state/master.json` if any status changed
2. Update relevant cluster/mentor/experiment files
3. Write `logs/YYYY-MM-DD-<agent>-<description>.md`
4. If Anmol corrected anything this session: add a lesson to `tasks/lessons.md`

## File Conventions
- All paths relative to project root (`~/gsoc-agent-system/`)
- All dates ISO format: YYYY-MM-DD
- Never delete state — mark as superseded instead
