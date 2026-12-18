# Exercise 02 — First Card in Code

In article.py, USER_PROMPT was one fixed request written for a single article, but USER_PROMPT_TEMPLATE has a {candidate_profile} placeholder that the script replaces with each candidate's profile text from candidates.txt before sending the request. This means one template and one system prompt can be applied to many candidates, so every card is produced in the same format without rewriting the prompt each time.

Note: the original model in profile.py (llama-3.3-70b-versatile) is no longer available on Groq, so I changed GROQ_MODEL to openai/gpt-oss-20b, a model from my account's list.

Note: I also raised MAX_TOKENS from 400 to 1500, because openai/gpt-oss-20b is a thinking model and sometimes returned an empty card with 400.
