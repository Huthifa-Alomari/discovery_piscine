# Exercise 03 — Three Profiles, One Format

## Format Robustness

**Which candidate broke my format and what happened:**
On my first run, the prose version broke for all 3 candidates: instead of plain sentences, the AI returned markdown with ** bold labels and bullet points (Current role, Experience, Skills...), because my prose system prompt had not been written into profile.py yet. Candidate 3 broke it the most, with a list of "Name: Unknown", "Skills: Unknown" lines. On the second run, labeled candidate 1 came back as an empty card: the model (openai/gpt-oss-20b) is a thinking model, and it used all 400 MAX_TOKENS on thinking, so no answer was left. I raised MAX_TOKENS to 1500, and all 6 cards were full.

**How I handled the incomplete profile:**
Candidate 3 has only "unknown" values. I added a rule to SYSTEM_PROMPT_LABELED: never invent information, write "Not provided" for any missing detail, and, if the profile has no usable information, still use the same lines with one bullet "• Not provided" and the verdict "Insufficient information — request a complete profile." The card keeps the same format as the other two, and the committee can see at once that the profile must be requested again.

**How I adapted my system prompt for the prose version (Legal's message):**
Legal said we cannot use field labels like PROFILE or STRENGTHS, so I wrote SYSTEM_PROMPT_PROSE with the same information in plain sentences. Removing the labels was not enough: the labels were what gave the structure, so I replaced them with sentence positions (sentence 1 = name and role, sentence 2 = three skills in one sentence, sentence 3 = recommendation). I also had to forbid colons, bullets, asterisks and markdown by name, and rewrite the missing-data rule as a sentence ("say plainly that the profile is incomplete") instead of "Not provided".

Note: llama-3.3-70b-versatile is no longer available on Groq, so I set GROQ_MODEL to openai/gpt-oss-20b, and I raised MAX_TOKENS from 400 to 1500 so the thinking model has room to answer.

**Last fix:** sentence 1 of the prose was sometimes not a full sentence ("Sophie Bernard Customer Support Manager Her key skills..."), so I gave the AI the exact pattern "[Full name] is [a/an] [role]." That fixed candidates 1 and 2, but candidate 3 became "Unknown is unknown." I added an exact sentence for missing data ("The candidate's name and role were not provided."), and all 3 prose cards were correct. Lesson: every fix must be tested again on the empty profile.
