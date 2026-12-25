# Screen many items

**Before you share** · Check that you are allowed to share the material with this service. [May I share this?](../01_Setup_Guides/Privacy_And_Data.md)

**Goal:** use an assistant to sort many abstracts or short answers, and measure how often it disagrees with you.

**Practice file** (fictional): [twelve abstracts](../03_Templates/examples/abstracts.csv). Real screening starts from a list you exported from a database.

## Hand over / keep

| Hand over to the AI | Keep for yourself |
|---|---|
| Applying your written rule to each item | Writing the inclusion rule |
| Quoting the words behind each decision | Labelling a sample before you see its labels |
| Marking unclear items | Deciding every unclear item |

## Write the rule first

```text
Include a study if it reports an employment outcome for people aged
16 to 19. Exclude it if it studies only adults. If the abstract does
not say, mark UNCLEAR.
```

## Label a sample yourself

Label some items before you read any AI label. Keep them aside. This is your comparison set.

## Run in small batches

```text
Apply the rule below to each row. Return: id | INCLUDE, EXCLUDE or
UNCLEAR | the exact words that decided it. Keep every id. Do not add
rows.
[paste the rule and one batch]
```

## Count before you trust

<details class="card side">
<summary><b>Side path</b> Why check the excluded items?</summary>
<p>You will read the included studies later, so wrong inclusions tend to surface. A wrongly excluded study may never be seen again.</p>
</details>

1. Rows out equals rows in, and every id appears once.
2. Compare its labels with your comparison set. List every disagreement.
3. For each one, decide: the assistant is wrong, you are wrong, or the rule is unclear.
4. If the rule was unclear, rewrite it and test on **new** items.
5. Check a random sample of the excluded items. A missed study is easy to overlook.

There is no universal pass mark. State your sample size and disagreements when you report the method.

## Check

- [ ] The rule was written and saved before the run
- [ ] Row counts and ids match
- [ ] Disagreements are recorded
- [ ] All UNCLEAR items decided by me
- [ ] A sample of exclusions checked

## Watch out

- **Lost rows.** Long batches may skip or repeat items.
- **Rule drift.** A new chat may apply the rule differently. Record when you ran each batch.
- **Tuning on the test set.** Improving the rule on the same sample overstates agreement.

If something goes wrong, see [What went wrong?](../00_Start_Here/Troubleshooting.md)
