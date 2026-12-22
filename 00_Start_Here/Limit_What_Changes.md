# Only change what I asked

**Before you share** · Check that you are allowed to share the material with this service. [May I share this?](../01_Setup_Guides/Privacy_And_Data.md)

**Goal:** ask for one edit, then prove that nothing else changed. You can read this page without any tool.

## Keep a copy first

Save a copy of your file under a new name. You will compare against it.

## Say what may change

```text
Change only the heading in notes.md. Do not edit any other line or file.
After the change, list every line you changed, before and after.
```

This is an instruction, not a lock. To limit what a tool can reach, change its permissions. See [what can AI actually see?](What_An_AI_RA_Can_Do.md#what-can-ai-actually-see)

## Read the changes

A **diff** shows lines before and after. A line starting with `-` was removed. A line starting with `+` was added.

```diff
- # Notes
+ # Unemployment note
- Unemployment fell from 5.0% to 4.5%.
+ Unemployment fell from 5.0% to 4.6%.
```

**You asked for** the heading only. **You got** the heading and a changed number. Decide each line. The source note says 4.5%.

<!-- widget: review -->
| Changed line | Decision | Why |
|---|---|---|
| Heading | Keep | You asked for it. |
| 4.5% to 4.6% | Reject | You did not ask. The source note says 4.5%. |

These figures are made up. The source fall from 5.0% to 4.5% is 0.5 percentage points.

## If not

- **It changed a number.** Put back the line from your copy. Check the source.
- **It changed several files.** Open each one. Keep only the edits you can explain.
- **You cannot see what changed.** Ask for before and after lines. Then compare with your copy yourself.

## Try it

Your note says `Sample: 2007, 142 countries.` You ask for a clearer title. The reply also says `Sample: 2002, 142 countries.` What do you reject?

**Reference answer.** Reject the year change. The count stayed the same, but the sample is different.

## Understand why

<details class="card side">
<summary><b>Think first</b> Does a matching row count prove nothing changed?</summary>
<p>No. A value, a year or a label can change while the count stays the same.</p>
</details>

An assistant may rewrite more than the part you named. Matching counts or a tidy layout do not show that the content is unchanged. Only a line by line comparison does.

For files under version control, see [where did the edit go?](../01_Setup_Guides/Set_Up_A_Coding_Agent.md#where-did-the-edit-go)

**Next:** [Try a new passage on your own](Try_A_New_Passage.md)
