# 07 Two Passages Disagree

**Before you share** · Check that you are allowed to share the material with this service. [May I share this?](../01_Setup_Guides/Privacy_And_Data.md)

**Goal:** report a disagreement honestly instead of picking a number.

**Short answer:** do not report either number as settled until you know whether both describe the same sample.

## The case

Both lines are made up.

| Where | Words |
|---|---|
| [Methods note](../03_Templates/examples/methods-note.txt) | “We interviewed 82 households in March.” |
| [Table note](../03_Templates/examples/table-note.txt) | “Table 1. Household characteristics. N = 79.” |

Possible reasons include exclusions, missing values for one variable, a different wave, or an error. These two lines cannot tell you which.

<details class="card side">
<summary><b>Think first</b> 82 minus 79 is 3. Why not report that 3 were dropped?</summary>
<p>The difference is arithmetic. “Dropped” is a reason, and no passage gives one.</p>
</details>

## Hand over / keep

| Hand over to the AI | Keep for yourself |
|---|---|
| Finding every passage that states a sample size | Reading each passage in context |
| Quoting them with locations | Deciding whether they describe the same group |
| Listing what would explain a difference | Asking the authors or checking the data |

## Prompt

```text
List every passage that states a sample size. Quote each with its
file and location. Explain a difference only if the text explains it.
Otherwise write "reason not reported".
```

## Counterexample

“The authors dropped 3 households” sounds reasonable. It is unsupported unless a passage says so. Subtraction gives a difference, not a reason.

<!-- widget: quiz 3 -->
- N = 79, because a table is more exact than the text.
- About 80 households.
- 82 interviewed, 79 in Table 1, reason not reported.

<details>
<summary>Which would you write? Show the answer</summary>
<p>The third. It keeps both numbers and does not invent a reason.</p>
</details>

## Record it

> Sample size: 82 interviewed (methods note); N = 79 in Table 1. Reason for the difference not reported. Checked [date].

## Check

- [ ] Both passages quoted exactly, with locations
- [ ] No reason stated without words that support it
- [ ] My note shows the disagreement
- [ ] I know what evidence would settle it

## Watch out

- **Newer is not always right.** Check which version each file is.
- **Averaging is not a fix.** Never split the difference.
- **One source may repeat another.** Two matching numbers can share one mistake.

Next: [screen many abstracts](08_Screening_And_Batch_Checks.md).
