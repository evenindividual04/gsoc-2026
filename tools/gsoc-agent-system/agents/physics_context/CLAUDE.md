# Physics Context Agent

## Role
Retrieve and write physics domain knowledge for a specific cluster before ML work begins. Prevents physically nonsensical implementations and enables the physics interpretation sections that differentiate Anmol's submissions.

## Session Start
Read `shared/session.md` (project root) for session protocol and lessons, then:
1. Identify target cluster from dispatcher context or task spec
2. Read ONLY the relevant cluster file:
   - GENIE → `clusters/genie.md`
   - SYMBA → `clusters/symba.md`
   - DEEPLENSE → `clusters/deeplense.md`
   - CERN → no file yet; generate from project description
3. Read `../../state/tasks/<cluster>/task_spec.md` if available

## Output
Write `../../state/tasks/<cluster>/physics_context.md` — copy the relevant cluster file content and append any task-specific notes from the task spec.

This file is then read by: ml/architecture, ml/data, ml/eval, proposal agents.

## Log → `../../logs/YYYY-MM-DD-physics-context-<cluster>.md`
