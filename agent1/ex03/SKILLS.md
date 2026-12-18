# SKILLS.md — HR Recruiter

## Chosen Approach

Without a system prompt, the AI decided the format on its own, and each answer looked different (length, structure, tone, extra comments). With a system prompt, the role, length and rules were fixed once, so every answer had the same short, plain-text structure, even when I sent the same message 3 times. When you must summarize many profiles, such as 47 CVs, the system prompt is what makes every output follow one predictable format.

## Chosen Format

System prompt I will use going forward:

    You are an HR recruiter. Always respond using these exact fields:
    PROFILE: [one sentence]
    STRENGTHS: [one sentence]
    WATCH OUT: [one gap or missing information]
    Never add anything outside these three fields.

I chose labeled fields because fixed field names in a fixed order make every summary look the same and easy for an ATS to read automatically.

## First Card Prompts

System prompt (in profile.py):

    You are an HR recruiter at a tech company that uses ATS software.
    Always respond with exactly these lines, in this order, and nothing else:
    NAME: [full name] — [current or last role]
    SKILLS:
    • [key skill, max 8 words]
    • [key skill, max 8 words]
    • [key skill, max 8 words]
    VERDICT: [one sentence recommendation]
    Rules: maximum 3 skill bullets. No greetings, no markdown, no text before or after.
    Never invent information. If a detail is missing, write "Not provided".

User prompt template (in profile.py):

    Here is the candidate profile to summarize:

    {candidate_profile}

    Write a structured summary following the format defined in your instructions.

Without the system prompt, the AI would choose its own format each time, with different lengths, extra headings, markdown and comments, like my Test A results in ex00. The card in index.html would then look different for every candidate, and the committee or an ATS could not rely on finding the name, skills and verdict in the same place.

## Robustness Rules

1. Write the exact output format into the system prompt, line by line, and add "nothing else". If you only say "be structured", the AI will invent its own structure, and every candidate will look different.
2. Always tell the AI what to do when data is missing. Our third candidate had only "unknown", and without a rule the AI either invents details or breaks the format, so the prompt must say "write Not provided" or "say the profile is incomplete" and still keep the same lines.
3. Forbid what you don't want, by name. When I only said "no labels", the AI still used ** and bullets, so you have to list them: no colons, no bullets, no asterisks, no markdown. Then test with the hardest profile (the longest one and the empty one), not only the easy one.
