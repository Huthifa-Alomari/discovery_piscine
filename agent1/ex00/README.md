# Exercise 00 — Two Layers, One AI

## System Prompt Observations

### Test A — everything in one message (no system prompt)

User message (sent 3 times in the same chat):

    You are an HR recruiter. Summarize this candidate:
    Name: Alice Martin. 5 years in marketing.
    Skills: SEO, copywriting, project management.

**Result — run 1:**

    Candidate summary: Alice Martin
    Alice is a mid-level marketing professional with 5 years of experience. Her skills cover both content and execution:
    * SEO: can improve organic visibility and search performance
    * Copywriting: writes persuasive content for web, campaigns and brand messaging
    * Project management: can coordinate campaigns, timelines and teams
    Fit: She could suit roles such as Content Marketing Manager, SEO Specialist or Digital Marketing Manager, especially where one person needs to handle both strategy and delivery.
    Questions for the interview:
    * Which industries has she worked in, B2B or B2C?
    * Can she show measurable results, like traffic growth, conversion rates or campaign ROI?
    * Has she managed people, or only projects?
    * Which tools does she use, such as Google Analytics, SEMrush, Ahrefs, a CMS or project-management software?
    * What are her salary expectations, availability and preferred work arrangement?
    First impression: She has a solid all-round profile. The next step is a screening call to confirm her results and how senior she is.

**Result — run 2:**

    Candidate summary: Alice Martin
    Alice is a marketing professional with 5 years of experience. Her strengths are SEO, copywriting and project management, so she can plan campaigns, write the content and help it rank.
    Good fit for: Content Marketing Manager, SEO Specialist, or a generalist Digital Marketing role.
    Gaps to check in a screening call:
    * Measurable results, such as traffic, leads or conversions
    * Industry background (B2B or B2C)
    * Whether she has led a team or only managed projects
    * Tools she knows (Google Analytics, SEMrush, a CMS)
    Recommendation: Move her to a phone screen. On paper she has a solid, well-rounded profile, but she needs to prove her results.
    (This is the same profile you sent before. If you meant to send a different candidate or add details like a CV or job description, paste them and I'll update the summary.)

**Result — run 3:**

    Alice Martin: quick profile
    Alice is a marketer with 5 years of experience. She combines SEO and copywriting with project management, which means she can plan content, write it, and deliver it on time. She is a strong candidate for content or digital marketing roles. Next step: a screening call to check her measurable results and whether she has led a team.
    This is the third time I've received this same message, so I want to check what you need. Should I format it a different way (one line, a table, or a hiring-manager email), compare her with another candidate, or match her against a job description? Tell me and I'll adjust.

### Test B — system prompt first, then user message

System prompt (Claude Project instructions):

    You are an HR recruiter at a tech company that uses ATS software.
    You write concise, structured candidate summaries.
    Respond in plain text, 3 sentences maximum.
    Never add greetings, opinions, or extra commentary.

User message (sent 3 times in the same chat):

    Name: Alice Martin. 5 years in marketing.
    Skills: SEO, copywriting, project management.
    Write a summary.

**Result — run 1:**

    Alice Martin is a marketing professional with 5 years of experience. Her core skills are SEO, copywriting, and project management. She fits roles in content marketing, digital marketing, or marketing project coordination.

**Result — run 2:**

    Alice Martin has 5 years of experience in marketing. Her skills include SEO, copywriting, and project management. She is a good fit for content marketing, digital marketing, or marketing project coordination roles.

**Result — run 3:**

    Alice Martin is a marketing professional with 5 years of experience. She brings strong skills in SEO, copywriting, and project management. Her profile suits content marketing, digital marketing, or marketing project coordination roles.

### What I noticed

- **Test A:** the format changed every time: long with bullets and interview questions, then shorter with "gaps to check", then one paragraph. The AI also added extra comments ("This is the third time I've received this same message...") and asked me questions.
- **Test B:** all 3 answers had the same structure: exactly 3 plain sentences (name and experience, skills, fit), with no bullets, headings or extra comments. Only a few words changed.
- **Most visible difference:** without a system prompt, the length and structure were different every run. With a system prompt, every answer followed the same 3-sentence format, which a team or an ATS could rely on.
