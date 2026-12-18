# Set Up a Chat Project

**Before sharing** · Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.

For one question, a chat may be enough. Before adding anything, [check settings and sharing permissions](Privacy_And_Data.md). Keep your own copy of decisions.

A project is the AI's desk for one piece of research: standing instructions, the key files, and every chat about it. Set up one project per research question, not one for everything.

Menu names differ by app (*project*, *workspace*, *skill*). See [Choose your tools](Choose_Your_Tools.md) for each app's help page.

## Step 1: Name it after the question

Good: `Min wage and teen employment`. Too broad: `Research`. A narrow project keeps the instructions and files relevant, so answers stay focused.

## Step 2: Write the instructions

Copy [RA Project Instructions](../03_Templates/RA_Project_Instructions.md), fill in the brackets, and paste it into the project's instructions box. It has four parts:

| Part | What goes in it | Example |
|---|---|---|
| **Who you are and the project** | Your level, field, the research question | "Second-year econ PhD. Question: effect of state minimum wage increases on teen employment, county panel 2010 to 2019." |
| **How to work** | Tools, languages, conventions | "Code in R with `fixest`. Variable names in snake_case. Cluster standard errors by state." |
| **Rules** | What it must never do | "Never invent references or numbers. Say 'not in the files' when it isn't." |
| **How to answer** | Format and length | "Short answers first, then detail. Give page numbers for claims from PDFs." |

Keep it under one page. Long instructions get followed less reliably than short ones.

## Step 3: Add only the files that matter

| Add | Don't add |
|---|---|
| The 3 to 10 papers closest to your question | Every PDF you have ever downloaded |
| Your current draft or research proposal | Old drafts that contradict the current one |
| A codebook or data dictionary | Restricted or licensed data (see [Privacy and data](Privacy_And_Data.md)) |
| A `decisions.md` file: choices you have made and why | Files you can't share with this company |

Name files clearly: `Card_Krueger_1994_AER.pdf`, not `download (3).pdf`. The AI uses file names to find things.

## Step 4: Keep a decisions file

Create a short Markdown file and update it when you decide something:

```markdown
# Decisions: min wage project

- 2026-11-02: Sample is counties with population over 20,000 (small counties have noisy teen counts).
- 2026-11-09: Treatment = first year a state raises its minimum above the federal level.
- 2026-11-20: Use Callaway-Sant'Anna estimator as the main spec; TWFE as a comparison.
```

Re-upload it when it changes. This is the single best fix for "it forgot what we agreed".

## Step 5: One chat per task

Start a new chat in the project for each task ("summarize Neumark-Wascher", "draft data cleaning code"). Short, focused chats stay accurate. When a chat produces a decision, copy it into `decisions.md`.

## Step 6: Improve the instructions every week

When the AI makes the same mistake twice, add one rule. When a rule is never needed, delete it. Five minutes a week keeps the project sharp.

## Memory features

Some apps can remember facts about you across all chats. That is convenient, but check what it stored (usually under the app's settings) and turn it off for anything sensitive. Project instructions are more predictable: you wrote them and can see them.

## Checklist

- [ ] One project per research question
- [ ] Instructions filled in from the template, under one page
- [ ] 3 to 10 key files, clearly named, nothing restricted
- [ ] A `decisions.md` file
- [ ] Model training and memory settings checked ([Privacy and data](Privacy_And_Data.md))

Next: [Set up a coding agent](Set_Up_A_Coding_Agent.md), or go straight to the [RA workflows](../02_RA_Workflows/).
