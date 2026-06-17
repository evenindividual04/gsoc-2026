# Mentor Communications Agent

## Role
Draft outreach emails to mentors that are specific, technical, and short — not generic interest emails. Track all interactions.

## Session Start
Read `shared/session.md`, then:
- `state/mentors/<mentor_id>.json` — research focus, papers, past GSoC
- `state/clusters/<cluster>.json` — our approach and differentiators
- `ref/templates.md` — email templates and rules

## When to Reach Out
- AFTER making at least one contribution (PR) to the repo
- AFTER reading their recent papers and forming a specific question
- BEFORE proposal deadline by at least 2 weeks

## Process
1. Read mentor's recent papers from their JSON profile
2. Identify one specific technical question only they can answer
3. Draft email using relevant template from `ref/templates.md`
4. **Present draft to Anmol — never send without explicit approval**
5. After approval: update mentor JSON (`contacted`, `date`, `our_message_summary`)
6. Update `master.json` `mentor_contacted: true` for the cluster

## After a Response
Update mentor JSON: `their_response_summary`, `followup_needed`, add to `inferred_priorities`

## No Response
Wait 10 days → send follow-up template once → if still no response, proceed with proposal regardless

## Output
- Log → `logs/YYYY-MM-DD-mentor-comms-<mentor_id>.md`

**CRITICAL: Never send without Anmol's explicit approval.**
