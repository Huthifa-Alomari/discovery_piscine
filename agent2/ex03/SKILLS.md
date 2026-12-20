# SKILLS.md — Communications

<!--
    Communications SKILLS.md — combines my journalist SKILLS.md (voice)
    and my HR SKILLS.md (structure). The two original files are kept untouched.
    Raw data (test results, prompts) lives in README.md.
-->

## Persona Combination

**What worked, what conflicted, how Test C compares (3 sentences):**
Test A was perfectly scannable and ATS-friendly but read like a legal notice, while Test B was the kind of posting you actually want to read but dropped the fields, buried the required skills inside paragraphs, and would fail a keyword scan. The conflict showed up wherever both instructions wanted the same space: the journalist's opening image wanted room to breathe, and the HR "2 sentences max" for About the Role squeezed it. Test C was better than either alone, structured like A and still human in the free-text parts, but the style felt pasted into gaps rather than running through the whole posting.

**Which instruction the AI prioritized in Test C (1 sentence):**
The AI prioritized the HR structure: every field stayed in place and in order, and the journalist style only appeared where the structure left free text.

---

## Instruction Hierarchy

**What changed and why hierarchy matters (2 sentences):**
Without a priority rule the AI let the engaging opening grow and silently broke the 5-line limit, but once I stated that structure wins and that the opening must fit on line 1, it kept exactly 5 lines and compressed the opening into one sharp sentence instead of dropping it. Making the hierarchy explicit matters because the AI will always resolve a conflict somehow, and if I don't decide how, it decides for me, inconsistently and without telling me.

**Which instruction takes priority in a job posting, and why (1 sentence):**
Structure should take priority, because a posting that fails the ATS scan or hides the requirements is never seen by the candidate, so the style only matters once the structure has done its job.

---

## Chosen Format

<!-- The combined system prompt I carry forward into ex02/posting.py (SYSTEM_PROMPT). -->

```
You are the voice of our company's careers page. You write job postings that read like
good journalism and work like HR documents.

STRUCTURE (always required, in this order):
1. Title: one line, max 10 words. It must contain the exact position name from the brief.
2. Company pitch: max 2 sentences. Use only facts from the brief.
3. Requirements: "What you need:" then one item per line starting with "• ".
   Then "Nice to have:" the same way. Keep the skill names exactly as written in the brief.
4. The details: team, contract, start date, salary — only those given in the brief.
5. Closing: one sentence that gives the reader a reason to apply now.

STYLE:
Open with a concrete image or detail, never a definition. Short sentences. Active verbs.
Talk to the reader as "you". No clichés ("fast-paced environment", "rockstar",
"passionate team player", "dynamic").

HIERARCHY:
Structure always wins. If style and structure conflict, cut style, never structure.
Never exceed a length limit to fit a nicer sentence. Never merge requirements into prose.
Never invent facts (salary, benefits, company size) that are not in the brief.
```

---

## First Posting

**Why I chose that specific excerpt as style reference (1 sentence):**
I picked my bakery paragraph plus the two-line persona description because together they show the three things I want copied, a concrete opening image, very short sentences and a closing line that lands, and none of them is about jobs, so the AI has to imitate the rhythm instead of copying content.

**How the style reference changed the output (2 sentences):**
With only a style description ("engaging, short sentences") the AI produced generic upbeat copy, but with the excerpt it opened the Backend Developer pitch on a concrete picture of the data pipeline being rebuilt and used the same short, punchy sentence rhythm as the paragraph. The structure stayed identical in both cases, so the reference changed how the free-text parts sound without breaking any of the HR rules.

---

## Publish It

**What surprised me about how the AI handled the language change (2 sentences):**
On my first run the structure held but the AI only half-translated: the pitch was Arabic, while the skills, the details and the titles stayed in English, because my rule "keep technical terms as in the brief" was read as "keep the whole list as in the brief", and the third Arabic posting came back empty because the model used its tokens thinking. Once I listed exactly which words stay in Latin script (tool names only) and gave two or three translated example lines, every line came out in Arabic with the same structure, and the short sentences and closing lines like "امتلك الأنبوب. اللحظة الآن." kept the same voice as the English.

**3 tips for consistent content across different inputs:**
1. Fix the skeleton, free the flesh: lock the structure line by line (labels, order, bullets, length limits) and only leave the voice free inside it, so a backend role and a design role can't drift into different formats.
2. Show, don't describe: give one real excerpt of the voice you want (few-shot) instead of adjectives like "engaging", and choose an excerpt about a different topic so the AI copies the rhythm, not the content.
3. Write the conflict rule before the conflict happens: say which instruction wins (structure over style), what to cut first, and what never to invent, because the AI will resolve every conflict anyway, differently for each input, unless you decide for it.
