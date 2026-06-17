# Lessons Learned

Updated after every correction from Anmol. Read at session start for relevant cluster/task.
Format: date | agent | what went wrong | rule to prevent it.

---

## Rules (Auto-Generated From Corrections)

<!-- Entries added here by agents after any correction -->

---

## How to Add a Lesson
When Anmol corrects any agent output:
1. Identify the root cause (not just the symptom)
2. Write a concrete rule that would have prevented the mistake
3. Add entry: `YYYY-MM-DD | <agent> | <what happened> | <rule>`
4. The next session reading this file applies the rule proactively

## Examples of Good Lessons
- `2026-02-20 | ml/architecture | Proposed DDPM without checking if flow matching was already in repo | Always grep target repo for existing implementations before proposing architecture`
- `2026-02-21 | proposal | Used "passionate about" in Why Me section | Never use passion language — show depth through technical specifics instead`
- `2026-02-22 | notebook_formatter | Submitted with absolute path /home/anmol/data | Always grep for absolute paths before finalizing notebook`
