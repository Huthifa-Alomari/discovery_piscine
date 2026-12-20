# Agentic 2x0 — Ex03: Publish It

Run with `python3 posting.py`. It makes 6 API calls (3 jobs × English + Arabic) and writes
both versions to `index.html`: an English section, then an Arabic section displayed right-to-left.

## Publish It

### Which job was hardest to adapt to the combined style, and why

The **Head of Customer Success** was the hardest. Management roles pull the AI straight
toward corporate language ("strategic", "stakeholders", "drive excellence"), which is
exactly what the journalist voice forbids, and the brief gives very little concrete
material to build an opening image on: no product, no pipeline, just "define the CS
processes for the next phase of growth". The Backend Developer had a ready-made image
(rebuilding the data pipeline, owning it from day one) and the Brand Designer had one too
(refreshing the visual identity), but for the CS role the AI had to find the image in the
people side: five CSMs and the processes they will work with. Keeping "English and French"
and "Paris" exact also mattered here, since they are real filters for candidates.

### What I changed in my system prompt to add the language version

- I kept the English `SYSTEM_PROMPT` and `STYLE_REFERENCE` unchanged and appended a
  `LANGUAGE_RULE` block for Arabic, so both versions share the same rules and voice.
- The rule asks for Modern Standard Arabic in a modern magazine register, and explicitly
  forbids the formal, ornate style that Arabic job ads often slip into.
- It gives the exact Arabic labels for each section (ما تحتاجه: / ميزة إضافية: / التفاصيل:)
  so the structure is identical line for line.
- Only tool, language and product names (Python, Go, REST APIs, Docker, Kubernetes, Figma,
  CRM, B2B SaaS) stay in Latin script, because that is what candidates search for and what
  an ATS matches. My first version said "keep technical terms as in the brief", and the AI
  left whole requirement lines in English, so I added translated example lines
  ("• basic knowledge of Docker" -> "• معرفة أساسية بـ Docker").
- Each Arabic title keeps the English position name in parentheses, for search and ATS.
- The Arabic call receives the brief **and** the English posting
  (`LANGUAGE_USER_TEMPLATE`), so it adapts the same posting instead of writing a new one.

### How I modified posting.py

- The main block loops over all 3 jobs: one English call, then one Arabic call using the
  English result.
- `HTML_TEMPLATE` has two sections (`lang="en"` and `lang="ar" dir="rtl"`), each with its own
  placeholder, plus a small `<style>` block for right-to-left Arabic text.
- `generate_html` now takes both lists, escapes HTML, and strips any stray Markdown
  (`**`, `#`, `-` bullets) the model might add.
- `GROQ_MODEL` changed to `openai/gpt-oss-20b` (llama-3.3-70b-versatile is not available on
  my account). It is a reasoning model, so I raised `MAX_TOKENS` from 600 to 2500 and set
  `reasoning_effort` to "low": on my first run the third Arabic posting came back empty.
- I used my AI to help write these changes, then tested the page layout with a fake
  response before spending real API calls.
