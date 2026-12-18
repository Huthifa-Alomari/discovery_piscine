# Exercise 01 — Format as a Constraint

## Format Tests

Profile used for all 3 tests (user message):

    Name: Sophie Bernard
    Experience: 3 years as customer support manager
    Skills: conflict resolution, CRM tools, English (fluent)
    Education: Bachelor in Business Administration

### Format A — Labeled fields (ATS-friendly)

System prompt:

    You are an HR recruiter. Always respond using these exact fields:
    PROFILE: [one sentence]
    STRENGTHS: [one sentence]
    WATCH OUT: [one gap or missing information]
    Never add anything outside these three fields.

Result:

    PROFILE: Sophie Bernard is a customer support manager with 3 years of experience and a Bachelor's degree in Business Administration.
    STRENGTHS: She brings conflict resolution, hands-on experience with CRM tools, and fluent English, which suit client-facing and team-lead roles.
    WATCH OUT: Her profile doesn't say how big a team she managed or give results like CSAT scores, resolution times or retention numbers, so her real impact as a manager is unclear.

### Format B — Bullet list

System prompt:

    You are an HR recruiter. Always respond with a bullet list only.
    No introduction, no conclusion.
    Each bullet is one sentence maximum.

Result:

    * Candidate: Sophie Bernard brings 3 years of customer support management experience, which suits mid-level support or customer success roles.
    * Strength: Her conflict resolution skills make her a strong fit for jobs that involve escalations and difficult customers.
    * Strength: Her CRM experience means she will need less onboarding on support tools like Salesforce, Zendesk or HubSpot.
    * Strength: Fluent English lets her work with international customers and English-speaking teams.
    * Education: A Bachelor in Business Administration gives her a good base for team management, budgets and KPIs.
    * Gap to check: The profile does not say how big her team was, so ask how many people she managed.
    * Gap to check: No results are listed, so ask for numbers like CSAT, response times or ticket resolution rates.
    * Gap to check: The profile does not name her CRM tools, so confirm which ones she has used.
    * Gap to check: Ask whether she speaks other languages, since that matters for multilingual support roles.
    * Interview question: "Tell me about a time you calmed down an angry customer and kept their business."
    * Interview question: "How did you measure and improve your team's performance?"
    * Recommendation: Move her to a first-round interview for customer support manager or team lead roles.

### Format C — One-line verdict

System prompt:

    You are an HR recruiter. Respond with exactly one sentence.
    Start with SHORTLIST or PASS followed by a colon and your reason.

Result:

    SHORTLIST: Sophie Bernard has three years of experience as a customer support manager, skills in conflict resolution and CRM tools, fluent English and a Bachelor's in Business Administration, which makes her a solid candidate for customer-facing or support leadership roles.

### Recommendation

I recommend Format A (labeled fields), because it always has the same three field names in the same order, so an ATS or a script can find each piece of information. Format B had no limit and produced 12 bullets with different labels, and Format C packs everything into one long sentence that is hard to parse automatically.
