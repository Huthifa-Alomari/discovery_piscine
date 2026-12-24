# Three-Way Week Planner

## Task Name
Three-Way Week Planner

## Context
At the start of each week, I plan my time between my CS degree, the 42 common core and the 42 AI training.
The three have different deadlines, so I need to decide what to do first and see early if the work does not fit.

## Input
Two things, typed in the terminal:
- My tasks: for each one, the place (University, Common core or AI training), the name, the deadline and the hours it needs.
  Format: place | task name | deadline | hours
- My free hours for each of the next 7 days, starting today.

## Expected Output
Plain text in simple English, direct tone, max 200 words:
- One line per day, with max 3 tasks and the hours for each one.
- If the work does not fit, one line that starts with "DOES NOT FIT:" and the missing hours.
- If a task has no deadline or no hours, one line that starts with "MISSING INFORMATION:".
- One last line that starts with "BIGGEST RISK:" and names the task most likely to be late, and why.

## Constraints
- Never invent a task, a deadline or a number of hours.
- Never plan more hours in a day than my free hours.
- Put the tasks with the closest deadline first.
- If the work does not fit in the week, say it clearly and say how many hours are missing.
- If a task has no deadline or no hours, write its name in the MISSING INFORMATION line.
- Do not add motivation, a greeting or a closing sentence.

## Example
**Input:**
Tasks:
University | AI project | Tue 29 Dec | (no hours)
Common core | DataDeck | (no deadline) | 7
AI training | Finish Agentic 4x0 | (no deadline) | 4

Free hours:
Thu 24 Dec: 0, Fri 25 Dec: 5, Sat 26 Dec: 8, Sun 27 Dec: 3, Mon 28 Dec: 9, Tue 29 Dec: 5, Wed 30 Dec: 5

**Ideal output:**
Thu 24 Dec: no work planned
Fri 25 Dec: Finish Agentic 4x0 (4h), DataDeck (1h)
Sat 26 Dec: DataDeck (6h)
Sun 27 Dec: no work planned
Mon 28 Dec: no work planned
Tue 29 Dec: no work planned
Wed 30 Dec: no work planned
MISSING INFORMATION: AI project (hours), DataDeck (deadline), Finish Agentic 4x0 (deadline)
BIGGEST RISK: AI project, because it is due on Tue 29 Dec and I do not know how many hours it needs.
