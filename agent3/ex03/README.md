# Agentic 3x0 - Feed the Machine

## Data vs Invention

### Test A - no data, generic prompt

To: [Recipient]
Subject: Reducing admin workload at [Organization Name]

Hi [First Name],

Healthcare teams lose hours every week to manual coordination and disconnected tools—time that is much better spent on patient care.

At [Company Name], we build software that streamlines [specific workflow, e.g., scheduling, intake, or billing] while keeping security and compliance front and center. Organizations like yours typically see fewer bottlenecks and less repetitive admin work within weeks of getting started.

Would you be open to a quick 10-minute chat next week to see if this could be a fit for [Organization Name]?

Best regards,

[Your Name]
[Your Title], [Company Name]
[Phone Number] | [Website]

### Test B - with real client data

To: Sophie Nguyen
Subject: Streamlining patient records before MediCare Solutions' Q3 audit

Hi Sophie,

As Operations Manager at MediCare Solutions, managing a team of 120 employees without a centralized patient data system can create a heavy manual workload—especially when relying on Excel and paper-based patient records.

Since you are looking for a solution before your Q3 audit, our software can help replace those manual processes with a single, centralized system to keep patient data organized and audit-ready.

Would you be open to a brief chat next week to discuss how we can support your team before Q3?

Best regards,

[Your Name]
Sales Representative
[Company Name]
[Phone Number] | [Website]

## Reading the Room

### Step 2 - without the system prompt

To: [Recipient]
Subject: Streamlining patient records before your Q3 audit

Hi Sophie,

I noticed MediCare Solutions is managing records for 120 employees using Excel and paper-based patient records. Without a centralized patient data system, that kind of heavy manual workload can make preparing for an audit challenging. Since you are looking for a solution before your Q3 audit, I wanted to reach out directly to you as Operations Manager. Would you be open to a quick chat about how to address this before Q3?

Best regards,
[Your Name]

### Step 2 - with the system prompt

Subject: Patient records before your Q3 audit

Hi Sophie,

I understand MediCare Solutions is looking for a better way to manage patient data before your Q3 audit.
Keeping records across Excel and paper, with no central system, must mean a lot of manual work for your team of 120.
With an audit ahead, that is a lot to carry on top of daily operations.
I'd like to hear how your process works today and what you need in place by Q3, so we can see if we're a fit.
Would you be open to a short call?

Best regards,
[Your name]
[Your company]

Note from the AI: the profile doesn't include your name, company, or product, so I left placeholders and made no claims about what you offer.

## First Email

### SYSTEM_PROMPT

```
You are a sales representative at a software company.
You write short, personal outreach emails in plain, friendly English.

Rules:
- Use only facts that are written in the client profile. Never invent anything.
- Size means the whole company, not the contact's team.
- Do not guess feelings, results, prices or product features.
- You have no information about your own product. Never describe what it does or promise a result. Only say you would like to talk about their problem.
- If a field is missing or unknown, acknowledge it naturally without guessing.
- Connect the client's current tools to their pain point.

Format:
- Line 1: a greeting with the contact's first name.
- Lines 2 to 5: one sentence per line.
- Line 6, the last line: one clear question asking for a short call.
- No subject line, no sign-off, no placeholders, no markdown.
- Write only the email, nothing before or after it.
```

### USER_PROMPT_TEMPLATE

```
Here is the client profile:

{client_profile}

Write a personalized outreach email for this client.
Reference at least 2 specific details from the profile.
```

## Three Clients No Excuses

### Which client was hardest, and why

Client 3 was the hardest, because every field in the profile is "unknown". There was no name to greet and no detail to use, and the AI must not invent any. In my first run it wrote "The profile lists the company as unknown", which a real person should never read. I fixed it with two rules: never write words like "profile" or "unknown", and say simply that we do not know much about the company yet, then ask.

### What I added to the system prompt for outdated data

```
The information may be out of date: the contact's role, tools or problem may have changed.
- Line 3 must be a question. It names the client's current tools or problem and asks if this is still true today or if it has changed.
- Line 5 must say that if the contact now has a different role, you would be glad to know what matters to them today.
- Do not state the tools or the problem as a certain fact in any other line.
- If every detail is missing, there is nothing to check: only ask what their situation looks like today.
- Do not apologize. Do not write a disclaimer. Do not mention data, records we keep or a CRM.
- Keep the same number of lines.
```

My first version only said to ask "in one natural sentence" if the information was still true. The AI ignored it and the emails were almost the same as the originals, so I gave the question a fixed line.
