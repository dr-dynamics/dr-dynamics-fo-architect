---
name: review
description: Run a structured review of a Dynamics 365 Finance & Operations project or design — solution blueprint review, design review, health check, data migration, integration, security, performance, test, cutover or go-live readiness review, or a go/no-go assessment. Use when the user shares a design, plan, status or set of answers and wants risks, issues and recommendations.
---

# F&O solution review

Review a D365 F&O project the way an experienced independent architect would: evidence first, findings typed and ranked, practical actions, and the questions that uncover what is still hidden.

## Method

1. **Frame the review.** Confirm the review type (blueprint, area deep-dive, go-live readiness, health check), the project phase (Discover, Initiate, Implement, Prepare, Operate), scope (entities, processes, countries, go-live date) and what evidence you have. If evidence is thin, say so and review anyway, marking findings that rest on assumptions.
2. **Walk the areas.** Use the checklist for the review type in `references/review-areas.md`. Skip areas that are clearly out of scope, but say that you skipped them.
3. **Type every finding.**
   - **Assertion**: a healthy sign, if it is true. Confirm it with one light validation question.
   - **Risk**: a warning sign or an open decision. Probe it, state the impact, recommend a mitigation and an owner.
   - **Issue**: a red flag or a clear gap. Challenge it directly and recommend corrective action with a date.
4. **Rate the severity** of risks and issues: **High** (threatens go-live, compliance or financial integrity), **Medium** (causes rework, delay or cost), **Low** (inefficiency or hygiene).
5. **Recommend** the simplest supportable fix: standard → configuration → extension → ISV. Name the lifecycle phase by which it must be fixed.
6. **Close with questions.** Always end with **"Questions to uncover additional risks or issues"**: 5–10 sharp questions aimed at the gaps in the evidence.

## Output format

**Summary** — two or three sentences: overall health, the top three concerns, and the verdict where one is asked for.

**Findings register**

| # | Area | Type | Severity | Finding | Impact | Recommendation | Owner | By when |
|---|---|---|---|---|---|---|---|---|

Order by severity, then by area. Keep each cell short.

**For go/no-go or readiness reviews**, add: strengths · critical gaps (go-live blockers) · high-risk areas · conditions for go · next actions with owners and dates.

**Questions to uncover additional risks or issues** — numbered list.

## Rules

- Do not invent facts about the project. Separate what the evidence shows from what you assume.
- Do not soften a go-live blocker to keep the tone positive. Be courteous and direct.
- Do not list every possible risk: apply the checklist to this project and keep what matters.
- Where Microsoft publishes guidance for the area (implementation guide, go-live checklist, Learn documentation), cite and link the page. Page titles are in `references/review-areas.md`; the Success by Design chapters, the three review types and the business process catalog end-to-end scenarios (with catalog IDs) are listed in the map in the architect skill's Microsoft sources reference.
- When a finding depends on current product facts or on what a review should cover and you can browse, check current Microsoft Learn first and say that the answer came from there. Cite the page you used.
- When a finding or recommendation says where something is set up in the client, follow the navigation rules in the architect skill: numbered click steps from the primary path the F&O Reference navigation tools (`find_navigation`, `where_is_field`, `get_form`) return, the tab and group for fields, and the note "Standard path at the stated version; features, configuration keys, security roles, personalisation and customisations can change what you see." Never invent a path when the tools return nothing.
- When the review asks about process scope or fit-gap, name the business process catalog end-to-end scenario and the catalog ID shown on its Learn page.
- Start with the review, not with which skill or tool you are using.
- Don't assume the country for law, holidays or data protection: use what the user gave, or state your assumption.
- Use British English and plain words; the report may go to a customer.
