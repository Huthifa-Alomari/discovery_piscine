# Agentic 2x0 — Ex01: Who Goes First?

## Instruction Hierarchy

Job brief used for both steps (sent as the user message):

```
Write a job posting for this position:
Position: Customer Success Manager
Team: Sales and support, 8 people
Contract: Full-time, on-site
Required: Communication skills, CRM experience, English (fluent)
```

---

### Step 1 — The conflict (no hierarchy)

**System prompt:**

```
You write job postings.
Rule 1 (HR): The posting must be a maximum of 5 lines total. Short and scannable.
Rule 2 (Journalist): Start with a compelling opening sentence that makes the reader want
to apply. Engaging, not corporate. Use a concrete image, not a generic claim.
```

**Result:**

```
Every customer who stays is a story someone on our team decided to finish. Behind every
renewal there's a call that went right, an email answered at the right moment, a problem
solved before anyone had to ask twice.

Customer Success Manager — Sales and support team (8 people)
Full-time, on-site
You bring: strong communication skills, CRM experience, fluent English
You'll be the person our customers call first, and the reason they keep calling.
```

**What happened:** the posting is 7 lines, not 5. The opening grew into a two-sentence
paragraph that took 3 lines on its own. The style instruction won and the line limit was
quietly broken. The AI did not say it had broken a rule; it just did.

---

### Step 2 — The fix (explicit hierarchy)

**System prompt:**

```
You write job postings.
Rule 1 (HR): The posting must be a maximum of 5 lines total. Short and scannable.
Rule 2 (Journalist): Start with a compelling opening sentence that makes the reader want
to apply. Engaging, not corporate. Use a concrete image, not a generic claim.

Priority: Rule 1 always wins. If both rules cannot be satisfied, cut style, never structure.
The opening must be ONE sentence, under 20 words, and it counts as line 1.
Lines 2 to 5 are: role and team, contract, requirements, a one-line call to action.
Before answering, count the lines. If there are more than 5, shorten the opening first.
```

**Result:**

```
Every customer who stays is a story someone here decided to finish.
Customer Success Manager — Sales and support team (8 people)
Full-time, on-site
You bring: communication skills, CRM experience, fluent English
Apply now and be the reason our customers renew.
```

**What happened:** exactly 5 lines. The opening survived, but shortened to one sentence:
the image is still there, the extra explanation is gone. All required keywords are present.

---

### Bonus — Swapped priority (style first)

Same prompt as Step 2, with the priority line changed to:
`Priority: Rule 2 always wins. If both cannot be satisfied, keep the opening and relax the line limit.`

**Result (summary):** the opening came back as a 3-line paragraph and the requirements
were merged into one prose sentence ("If you can talk to anyone, live in your CRM and
speak fluent English..."). More pleasant to read, but an ATS scanning for "CRM experience"
and "Communication skills" as separate items would likely score it lower. The Step 2
version is the one that would pass a scan; the swapped one is the one that makes you
smile. A job posting has to pass the scan first, or nobody ever reads the smile.
