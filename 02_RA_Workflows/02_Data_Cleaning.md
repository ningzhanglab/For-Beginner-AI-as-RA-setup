# Data and code

**How much of my data and code can I give to AI?**

*Mia, the data and the replies on this page are made up for teaching.*

**Before this page:** [What may I share?](../01_Setup_Guides/Privacy_And_Data.md) You can do the exercises without an account and without programming.

**The short answer:** ask the AI for the **steps or the code**, not for a cleaned file. You run it, you decide about odd values, and you check the number of rows.

## You will learn

- Describe your data without sending it.
- Keep the decisions that belong to you.
- Check a result with three simple tests.

## Who does what?

| | You | AI |
| --- | --- | --- |
| **The data** | Know where they come from and who may see them | Sees a description or made-up rows |
| **The rules** | Decide who counts and what is an error | Lists possible problems |
| **The code** | Run it and look at the result | Writes and explains it |
| **The result** | Say what it means | Helps you find mistakes |

**Why code and not a cleaned file?** In a cleaned file you cannot see what was changed. Code shows every step, and you can run it again next year.

## Describe the data

Mia has a survey about wages. The real file must not leave the computer. So Mia sends a description and three made-up rows:

```text
I have a survey with one row per person. The rows below are made up.
Columns: person_id, age, education, hourly_wage (dollars per hour).

12, 37, college, 15.69
13, 55, college, 21.49
14, 25, secondary, -99

Do not calculate anything yet.
Which values look odd? What must I look up before I use them?
```

**You should see** a question about −99. Nobody earns minus 99 dollars an hour. In many surveys, such a number means "no answer". **Only the description of the data, the codebook, can tell you.** The AI can guess, but it cannot know.

## Decide, then ask for code

Mia looks in the codebook. It says: "−99 = not reported." Now Mia decides: leave these people out of the average, and say how many there are.

```text
The codebook says that -99 means "not reported".
Write Python code that
1. does not change the original file,
2. treats -99 as missing,
3. prints how many wages are missing and how many are used,
4. prints the average hourly wage.
Explain each step in one simple sentence.
```

## Test it on rows you can calculate yourself

| | Calculation | Average |
| --- | --- | --- |
| **Wrong: −99 counts as a wage** | (15.69 + 21.49 − 99) / 3 | −$20.61 |
| **Right: −99 is missing** | (15.69 + 21.49) / 2 | $18.59 |

If the code gives $18.59 for the three rows and says "1 missing, 2 used", it passes this test. Then run it on the real file, on your own computer.

With only three rows, the mistake is easy to see. In a file with thousands of rows, a few codes can shift the average just a little. **The code runs without an error, and the result is still wrong.**

## Three tests for every result

1. **Count the rows** before and after each step. Can you explain every row that is missing?
2. **Look at the smallest and the largest value.** Are they possible?
3. **Calculate a small example by hand** and compare.

<div data-econ-kit>
<fieldset class="quiz"><legend>Before the code runs, the file has 1,000 rows. Afterwards it has 940. The AI says: "The data are clean." What do you ask first?</legend>
<div><label><input type="radio" name="rows"> Which 60 rows are gone, and which rule removed them?</label><p class="ok"><b>Yes.</b> Perhaps they are duplicates. Perhaps they are all people with low wages.</p></div>
<div><label><input type="radio" name="rows"> Can the code run faster?</label><p><b>Not now.</b> First you need to know whether it is right.</p></div>
<div><label><input type="radio" name="rows"> Which average is higher?</label><p><b>Not first.</b> The average depends on who is still in the file.</p></div></fieldset>
</div>

## May the AI open the file itself?

| Way | The AI sees | Use it for |
| --- | --- | --- |
| **Description only** | Names of columns, made-up rows | Anything private or restricted |
| **Upload in the chat** | The whole file | Public or made-up data |
| **Agent in a folder** | Everything it opens in this folder | Public data, with a copy, after [Let AI change files](../01_Setup_Guides/Set_Up_A_Coding_Agent.md) |

Error messages and results can also show private rows. Look at them before you paste them.

<div data-econ-kit>
<div class="warn"><b>"The file stays on my computer" may not be true</b><p>An agent runs on your computer, but the text it reads normally goes to the AI company. Do not open restricted data with it unless the people responsible for the data have approved exactly this.</p></div>
</div>

## Where do I learn the code?

This page is about working with AI. For the code itself, go to the Python course:

- [Load a data file](https://econ101.net/python/lessons/02-data/01-loading-data.html)
- [Missing values](https://econ101.net/python/topics/missing-values.html)
- [Check code that an AI wrote](https://econ101.net/python/lessons/05-workflow/04-checking-ai.html)

You do not have to write the code from memory. But you should be able to say what each step does. If you cannot, ask: "Explain line 4 to somebody who has never programmed."

## Practice

**1. Who decides?**

- a) Whether people over 65 belong in the study.
- b) How to write the command that keeps ages 16 to 65.
- c) Whether a wage of $900 an hour is a typing mistake.

<details><summary>Solution 1</summary>
<p>a) You. It depends on your question. b) The AI can write it, and you check it. c) You, with the codebook or the people who collected the data. The AI can only point it out.</p>
</details>

**2. Find the mistake.** The AI writes: "I replaced the missing wages with the average so that no rows are lost." Mia did not ask for this. Why does it matter?

<details><summary>Solution 2</summary>
<p>It invents wages for people who did not answer. The average stays the same, but the wages look more alike than they are, and later results can change. This is a decision for Mia. If Mia ever does it, the paper has to say so.</p>
</details>

## Common problems

**The code stops with an error.** Copy the whole message, without private data, and the lines around it. Say what you expected.

**It works for the AI, but not for me.** Your file may have other names or another place. Ask for the names it expects and compare.

**I get a different number each time.** Do not let the chat calculate from memory. Run code, and keep the code with the result.

**It changed the method to remove the error.** Ask: "Does this change who is counted or how the result is calculated?" If yes, you decide.

## Remember

- Code, not a cleaned file. You run it.
- The codebook decides what a value means.
- Count rows, look at the extremes, calculate a small example.

**Next:** [Say that I used AI](10_Reporting_AI_Use.md)
