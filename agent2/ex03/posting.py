"""
posting.py
----------
Base script for Agentic 2x0 - Two Minds, One Voice

This script:
  1. Loads your API key from the .env file
  2. Reads job briefs from jobs.txt
  3. Sends each brief to the AI with your combined prompts
  4. Injects the results into index.html as job postings

Unlike profile.py from the previous project, this script has THREE sections
to fill in: a system prompt, a style reference, and a user prompt.

Your only task: fill in those three sections below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 posting.py
"""

import html
import os
import re
import sys
import time

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-20b"
TEMPERATURE    = 0.5   # Balanced: consistent structure, some creative flexibility
MAX_TOKENS     = 2500   # gpt-oss thinks before answering; Arabic needs more tokens

SCRIPT_DIR            = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE      = os.path.join(SCRIPT_DIR, "index.html")
HTML_EN_PLACEHOLDER   = "<!-- JOB_POSTINGS_EN -->"
HTML_AR_PLACEHOLDER   = "<!-- JOB_POSTINGS_AR -->"
JOBS_FILE             = os.path.join(SCRIPT_DIR, "jobs.txt")
JOB_SEPARATOR         = "---"

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Job Postings</title>
    <link rel="stylesheet" href="style.css">
    <style>
        .language-section { margin-bottom: 3rem; }
        .language-title {
            font-size: 0.8rem; letter-spacing: 0.15em; text-transform: uppercase;
            margin: 2rem 0 1rem; opacity: 0.7;
        }
        .language-section[dir="rtl"] .posting {
            text-align: right;
            font-family: "Noto Naskh Arabic", "Amiri", "Segoe UI", Tahoma, sans-serif;
            line-height: 1.9;
        }
    </style>
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Communications</p>
            <h1 class="publication-name">We're Hiring</h1>
            <p class="publication-tagline">Come build something worth building.</p>
        </div>
    </header>

    <main class="container">
        <section class="language-section" lang="en" dir="ltr">
            <h2 class="language-title">English</h2>
            <div class="postings-list">
                <!-- JOB_POSTINGS_EN -->
            </div>
        </section>

        <section class="language-section" lang="ar" dir="rtl">
            <h2 class="language-title">العربية &mdash; Arabic</h2>
            <div class="postings-list">
                <!-- JOB_POSTINGS_AR -->
            </div>
        </section>
    </main>

    <footer class="site-footer">
        <p>Agentic 2x0 &mdash; Two Minds, One Voice &mdash; Discovery Piscine AI</p>
    </footer>

</body>
</html>
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not valid. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""
    key = os.environ.get("GROQ_API_KEY", "").strip()

    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)

    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """
    Send a system prompt and a user prompt to the AI via Groq.

    Note: temperature is set to 0.5 here — a balance between
    the creativity needed for engaging copy (higher temp)
    and the consistency needed for structured output (lower temp).
    """
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
        "reasoning_effort": "low",
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Read job briefs from file
# ============================================================

def load_jobs(filepath: str = JOBS_FILE) -> list:
    """
    Read job briefs from a text file.
    Briefs are separated by '---' on its own line.
    Returns a list of brief strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as posting.py.")
        print(f"  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Split only on '---' that stands alone on its own line; ignore comment lines
    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    jobs = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            jobs.append(clean)

    if not jobs:
        print(f"  [ERROR] No job briefs found in '{filepath}'.")
        sys.exit(1)

    return jobs


# ============================================================
# Generate index.html
# ============================================================

def clean_line(line: str) -> str:
    """Strip stray Markdown the model may add, then escape for HTML."""
    line = line.strip()
    line = re.sub(r"^#+\s*", "", line)          # headings
    line = line.replace("**", "").replace("__", "")
    line = re.sub(r"^[-*]\s+", "• ", line)       # Markdown bullets -> •
    return html.escape(line)


def format_postings(postings: list, label: str) -> str:
    """Turn a list of postings into the HTML blocks used by style.css."""
    blocks = []
    for i, posting_content in enumerate(postings, start=1):
        formatted_lines = "\n".join(
            f"                <p>{clean_line(line)}</p>" if line.strip() else "                <br>"
            for line in posting_content.split("\n")
        )
        blocks.append(
            f'                <div class="posting">\n'
            f'                <div class="posting-number">{label} {i}</div>\n'
            f'{formatted_lines}\n'
            f'                </div>'
        )
    return "\n\n".join(blocks)


def generate_html(postings_en: list, postings_ar: list, html_file: str = HTML_OUTPUT_FILE) -> None:
    """
    Regenerate index.html from HTML_TEMPLATE with two sections:
    English postings first, then the Arabic versions.
    Overwrites any existing file — safe to run multiple times.
    """
    page = HTML_TEMPLATE.replace(HTML_EN_PLACEHOLDER, format_postings(postings_en, "Position"))
    page = page.replace(HTML_AR_PLACEHOLDER, format_postings(postings_ar, "الوظيفة"))

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(page)

    print(f"  {len(postings_en)} English + {len(postings_ar)} Arabic posting(s) written to '{html_file}'.")
    print(f"  Open '{html_file}' in your browser to see the results.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# This script has THREE sections to fill in:
#
# SYSTEM_PROMPT      The rules the AI must follow: structure constraints
#                    from your HR SKILLS.md and your hierarchy instruction
#                    (which takes priority when style and structure conflict).
#
# STYLE_REFERENCE    Paste the most relevant part of your journalist
#                    SKILLS.md here — your bio, persona description, or
#                    the system prompt you used in the first project.
#                    This excerpt is added directly to the system prompt,
#                    giving the AI a concrete example to model from.
#
# USER_PROMPT_TEMPLATE  The actual request for each job brief.
#                    Like in the previous project, {job_brief} is replaced
#                    automatically with each brief at runtime.
#
# Reminder: temperature is 0.5 — balanced between style and structure.
#           You have 50 free API calls per day.
# ============================================================

SYSTEM_PROMPT = """
You are the voice of our company's careers page. You write job postings that read like
good journalism and work like HR documents. Every posting you write must sound like the
same person wrote it, for the same company, whatever the role.

STRUCTURE (always required, in this exact order, plain text):
Line 1 - Title: one line, max 10 words. It must contain the exact position name from the brief.
(blank line)
Company pitch: exactly 2 short sentences, on one line.
Sentence 1 is a concrete picture of the work, built only from facts in the brief
(what is being rebuilt, refreshed or defined, and by whom).
Sentence 2 tells the reader, as "you", what they will own.
(blank line)
What you need:
• one required skill per line, skill names exactly as written in the brief
(blank line)
Nice to have:
• one item per line, exactly as written in the brief
(blank line)
The details:
• Team: ...
• Contract: ...
• Start: ...
• Salary: ... (only if the brief gives one)
(blank line)
Last line - Closing: one short sentence that names what the reader will own and why
now is the moment. Do not start it with "Apply now".

STYLE:
Short sentences. Active verbs. Talk to the reader as "you".
Be specific: name the real thing they will work on, never a vague promise.
No clichés: never write "fast-paced environment", "rockstar", "ninja", "passionate team
player", "dynamic", "exciting opportunity", "we are seeking".

HIERARCHY (when style and structure conflict):
Structure always wins. If they cannot both be satisfied, cut style, never structure.
- Never exceed a length limit to fit a nicer sentence.
- Never merge requirements into prose: one item per line, always.
- Never invent facts (salary figures, benefits, company name, location) not in the brief.

FORMAT:
Plain text only. No Markdown: no asterisks, no #, no bold. Use "• " for list items.
Output the posting only: no introduction, no comments, no notes after it.
"""

STYLE_REFERENCE = """
This is how I write. Imitate the voice, the rhythm and the sentence length, not the topic.

From my journalist persona:
"I'm Lina, a features writer. I open with something you can see, never with a definition.
I write short sentences. I cut every word that doesn't work. My reader is busy and
skeptical, so every line has to earn the next one. I end on a line that sticks."

A paragraph I wrote:
"At 6 a.m. the bakery on Rainbow Street already smells of cardamom. Abu Sami has been up
since three. He doesn't call it passion. He calls it Tuesday. Forty years, one oven, and a
queue that starts before the shutters lift. Ask him the secret and he shrugs: show up,
do it right, do it again."
"""

USER_PROMPT_TEMPLATE = """
Here is the job brief to turn into a posting:

{job_brief}

Apply the structure and the hierarchy from your instructions, in the voice of the style
reference. Use only the facts in this brief.
The posting must feel like it was written by the same person as all the others.
"""


LANGUAGE_RULE = """
LANGUAGE VERSION: ARABIC
You now write the Arabic version of a posting that already exists in English.
Same content, same voice, same structure, line for line, with the same blank lines.

TRANSLATE EVERYTHING into Modern Standard Arabic: the title, the pitch, every list
item, every detail value and the closing.
The ONLY words that stay in Latin script are names of tools, programming languages
and products: Python, Go, REST APIs, Docker, Kubernetes, Figma, CRM, B2B SaaS, CSM.

Title line: the Arabic job title, then the English position name in parentheses.
Example: "مطوّر Backend (Backend Developer)"

Labels, exactly:
"What you need:" -> "ما تحتاجه:"    "Nice to have:" -> "ميزة إضافية:"    "The details:" -> "التفاصيل:"
"Team:" -> "الفريق:"   "Contract:" -> "العقد:"   "Start:" -> "البدء:"   "Salary:" -> "الراتب:"

Examples of list items:
"• basic knowledge of Docker" -> "• معرفة أساسية بـ Docker"
"• Python or Go" -> "• Python أو Go"
"• Team: Infrastructure, 6 engineers" -> "• الفريق: البنية التحتية، 6 مهندسين"
"• Start: ASAP" -> "• البدء: في أقرب وقت ممكن"

VOICE: modern magazine Arabic, not an official letter. Short sentences, active verbs,
talk to the reader as "أنت". No ornate phrases like "يسرّنا أن نعلن".
Output the Arabic posting only: no English sentences, no notes.
"""

LANGUAGE_USER_TEMPLATE = """
Here is the original job brief:

{job_brief}

Here is the English posting you wrote for it:

{english_posting}

Write the Arabic version of this posting, following your language rules.
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    jobs = load_jobs()
    print(f"\n  Found {len(jobs)} job brief(s) in '{JOBS_FILE}'.")

    # Build the full system prompts combining rules and style reference
    full_system_prompt = SYSTEM_PROMPT.strip() + "\n\nStyle reference:\n" + STYLE_REFERENCE.strip()
    arabic_system_prompt = full_system_prompt + "\n\n" + LANGUAGE_RULE.strip()

    # Exercise 03: all jobs, in English then in Arabic (3 jobs x 2 = 6 API calls).
    postings_en = []
    postings_ar = []
    for i, job in enumerate(jobs, start=1):
        print(f"  Processing job {i}/{len(jobs)} in English...")
        english = call_ai(full_system_prompt, USER_PROMPT_TEMPLATE.format(job_brief=job))
        postings_en.append(english)
        time.sleep(2)   # be gentle with the free-tier rate limit

        print(f"  Processing job {i}/{len(jobs)} in Arabic...")
        arabic = call_ai(
            arabic_system_prompt,
            LANGUAGE_USER_TEMPLATE.format(job_brief=job, english_posting=english),
        )
        postings_ar.append(arabic)
        time.sleep(2)

    print()
    generate_html(postings_en, postings_ar)
