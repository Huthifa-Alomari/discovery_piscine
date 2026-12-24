# Project Brief to Action Plan

## Task Name
Project Brief to Action Plan

## Context
I study CS at university, and I am also a 42 common core student and a 42 AI training student, so I often start new projects with long briefs.
I use this tool at the start of each project, because each place has its own rules and one missing file can give me a 0.

## Input
Text copied from a project subject or a university assignment, pasted in the terminal.
It can be the full brief or only one exercise.

## Expected Output
Plain text in simple English, direct tone, max 250 words, with these 4 parts in this order:

1. FILES TO SUBMIT: every file name, exactly as written in the brief.
2. STEPS: what to do, in order, max 8 steps, one short sentence each.
3. RULES THAT CAN FAIL ME: forbidden things, limits and warnings.
4. REVIEWER QUESTIONS: 3 questions a reviewer may ask me.

## Constraints
- Never invent a file, rule, step or deadline.
- Only write a rule if a sentence in the brief says it. Do not guess rules from the file list.
- If a part has no information in the brief, write "Not in the brief".
- Never change file names, commands or section titles.
- Do not give the solution or any code.
- Do not use Markdown symbols such as ** or #, except when they are part of a name in the brief.
- Do not add a greeting or a closing sentence.

## Example
**Input:**
Exercise 01: Build Tool One. Files to submit: tool_01.py, task_01.md.
Generate a Python script with your AI, based on your first SKILLS.md. Run it with python3 tool_01.py. The result must appear in dashboard/index.html.
Add a section ## Tool 01 to your task_01.md with: the exact prompt you used, what you had to fix and how many iterations it took, and in 2 sentences what makes this tool useful for you.

**Ideal output:**
FILES TO SUBMIT
- tool_01.py
- task_01.md

STEPS
1. Write a prompt based on your first SKILLS.md.
2. Generate the Python script with your AI.
3. Run python3 tool_01.py.
4. Fix errors until the result appears in dashboard/index.html.
5. Add the section ## Tool 01 to task_01.md.

RULES THAT CAN FAIL ME
- The prompt in ## Tool 01 must be the exact one you used.
- You must say what you fixed and how many iterations it took.
- The explanation of why the tool is useful must be 2 sentences.

REVIEWER QUESTIONS
1. What did you change after the first version?
2. How does your prompt use your SKILLS.md?
3. Why is this tool useful for you?
