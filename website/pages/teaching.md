title: Teaching and TA work
description: Use AI responsibly as a teaching assistant or instructor: explanations, practice problems, solutions you verify, rubrics, feedback drafts, and academic integrity.
lede: Most PhD students teach. AI can help you prepare clear explanations, practice problems and rubrics in a fraction of the time. Grading, judging students and anything with student records needs much more care.
minutes: 12
---

::: warn Before sharing
Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.
:::

**Goal:** better teaching materials in less time, without errors in solutions and without putting student data or fairness at risk.

::: warn Check your course and university rules first
Your instructor of record decides how AI may be used in the course, by students and by TAs. Many universities also have rules about student records (in the US, FERPA). **Don't upload student names, IDs, grades or submissions to an AI tool** unless your university has approved that tool for it.
:::

## Hand over / keep

| Hand over to the AI | Keep for yourself |
|---|---|
| Alternative explanations of a concept, at different levels | Deciding which explanation fits your students |
| Practice problems in the style of past problem sets | Solving them yourself before handing them out |
| Draft solutions | Checking every step and number |
| Draft rubrics from the assignment and learning goals | Final rubric, agreed with the instructor |
| Common-mistake lists for a topic | Grading, and every judgment about a student |
| Review-session plans and question banks | What happens in the room |

## Steps

::: see A fictional classroom check
An answer key calls a fall from 5.0% to 4.5% a fall of 0.5 percent. Subtract the rates yourself. The drop is **0.5 percentage points**. Correct the units before handing it out.
:::

::: step Prepare an explanation
```prompt
I'm a TA for intermediate microeconomics. Students struggle with
why a monopolist's marginal revenue is below price. Give me:
1. A two-minute verbal explanation with a numerical example.
2. A simple graph description I can draw on the board.
3. The three most common student misconceptions, and a question
   that reveals each.
```

Work through the numerical example yourself before class.
:::

::: step Make practice problems
```prompt
Here's last year's problem set 3 (attached). Write 4 new practice
problems in the same style and difficulty on [Cournot competition],
with full solutions. Use different numbers and contexts from the
originals. Mark the step where students usually go wrong.
```

::: warn Solve every problem yourself
AI solutions contain arithmetic errors, sign errors and wrong steps that look right. Solve each problem independently before you compare with the AI's solution. A wrong solution handed to 60 students costs everyone an evening.
:::
:::

::: step Draft a rubric
```prompt
Here's the assignment and its learning goals. Draft a rubric with
4 criteria, each with descriptions for full, partial and no credit,
and point values summing to 20. Include one example answer at each
level for criterion 2.
```

Share the draft with the instructor and other TAs; agree on it before grading.
:::

::: step Write feedback yourself, polish with AI if allowed
If your course allows it, you can write rough feedback notes and ask the AI to make them clearer and kinder, **without** student names or identifying details:

```prompt
Make this feedback clearer, more encouraging and more specific, in
under 80 words. Don't change the points I'm making.
"[your rough notes, no names]"
```
:::

## Grading

**Don't let an AI assign grades.** Even where policy allows some AI assistance, grading involves judgment, consistency across students, and accountability to students who may ask why they lost points. Use AI to prepare the rubric and calibrate (for example, "here are three invented sample answers; how would each score on this rubric, and why?"), then grade yourself.

## Academic integrity

- **Know your course's AI policy** and explain it to students the same way the instructor does.
- **AI detectors are unreliable.** Don't accuse a student based on a detector score or on "it sounds like AI". Follow your university's academic integrity process and talk to the instructor.
- **Design for learning.** Problems that ask students to interpret their own data, explain their reasoning orally, or critique a provided AI answer are harder to outsource and teach more.

## Check

- [ ] Course and university rules on AI and student data checked
- [ ] No student names, IDs, grades or submissions shared with an AI tool
- [ ] Every practice problem and solution solved independently by me
- [ ] Rubric agreed with the instructor
- [ ] Grades assigned by me

::: other In other fields
- **Methods courses:** ask for small simulated datasets that illustrate a concept (omitted variable bias, regression to the mean), with code. Run it and check the result shows what you want to teach.
- **Writing-intensive courses:** use AI to draft annotated examples of strong and weak paragraphs for students to critique.
- **Discussion sections:** ask for discussion questions on an assigned reading, then read the reading yourself; AIs sometimes get details of specific readings wrong.
:::
