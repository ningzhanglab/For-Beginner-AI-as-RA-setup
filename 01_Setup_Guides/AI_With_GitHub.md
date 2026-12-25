# AI with GitHub

**How do I use AI with GitHub?**

*Checked against the official help pages on December 24, 2026. We have not tried the steps with a real account.*

**Optional page.** Skip it if you do not use GitHub. New to GitHub? Start with [GitHub for Research](https://econ101.net/github/).

**Before this page:** [Google Drive and Dropbox](Drive_And_Dropbox.md) To follow the steps you need a GitHub account and a practice repository.

**The short answer:** let the AI **read** first. When it should **change** something, let it work on a separate branch, look at every change, and only then accept it.

## You will learn

- Tell reading from changing.
- Give access to one repository, not to all.
- Check an answer about your files.

## Four words

| Word | Meaning |
| --- | --- |
| **Repository** | A project folder on GitHub, with its history |
| **Commit** | A saved step in that history |
| **Branch** | A separate line of work. The main version stays as it is |
| **Pull request** | A proposal: "Here are my changes. Do you want them?" |

## Reading or changing?

| | Reading | Changing |
| --- | --- | --- |
| **You ask** | "Where is the average calculated?" | "Correct the average in this file" |
| **Where** | The normal chat | A coding tool: Codex or Claude Code |
| **What can go wrong** | A wrong explanation | A wrong file in your project |
| **Your check** | Open the file and look | Look at every changed line |

## Let it read one repository

**No connection is needed for one file.** Open it on GitHub, copy the text and paste it into the chat. Start like this.

To connect GitHub:

<div data-econ-kit>
<div class="tabs"><fieldset><legend class="sr">Which app do you use?</legend><label><input type="radio" name="app10" value="a" checked>ChatGPT</label><label><input type="radio" name="app10" value="b">Claude</label></fieldset>
<p class="pa"><b>1.</b> Open <b>Settings</b>, then <b>Plugins</b>, and select <b>GitHub</b>. <b>2.</b> GitHub opens. Choose <b>only the repositories you want</b>. <b>3.</b> Go back to the chat and name the repository in your question. A new repository can take about five minutes to appear. Some plans do not offer this in the normal chat.</p><p class="pb"><b>1.</b> In a chat, select the plus sign, then <b>Add from GitHub</b>. Sign in to GitHub if it asks. <b>2.</b> Search for the repository or paste its address, then select <b>Add repository</b>. <b>3.</b> In a project you can pick single files and folders. Select <b>Sync</b> when the repository has changed.</p></div>
</div>

**When GitHub asks "All repositories" or "Only select repositories", choose the second.** Pick your practice repository.

## Ask something you can check

```text
Look at the repository [name]. Do not change anything.
1. What is this project for? Copy the sentence that says so.
2. Which file would I open first? Give its full name.
3. What can you not tell from the files?
```

**You should see** a sentence that really is in the README file, and a file name that really exists. Open both on GitHub.

## Let it propose a change

Read [Let AI change files](Set_Up_A_Coding_Agent.md) first. Then the safe way is always the same:

1. **One small task.** "Correct the two spelling mistakes in README.md."
2. **A new branch.** The main version does not change.
3. **A pull request.** You see old and new next to each other.
4. **Look at the tab "Files changed".** Only the files you expected? Every line right?
5. **You decide.** Merge it, ask for a correction, or close it.

Reading changes line by line is explained in [GitHub for Research](https://econ101.net/github/).

<div data-econ-kit>
<div class="warn"><b>A repository is not a place for private data</b><p>Everybody can read a public repository. A private one is safer, but the AI and everybody you invited can read it too. Deleting a file does not remove it from the history. Never put passwords, keys or restricted data there.</p></div>
</div>

<div data-econ-kit>
<fieldset class="quiz"><legend>You asked for one spelling correction. The pull request changes four files. What now?</legend>
<div><label><input type="radio" name="pr"> Merge it. More corrections are better</label><p><b>No.</b> You do not know yet what the other changes do.</p></div>
<div><label><input type="radio" name="pr"> Look at the files, and ask to keep only the one correction</label><p class="ok"><b>Yes.</b> A small change is easy to check. A mixed one is not.</p></div>
<div><label><input type="radio" name="pr"> Delete the repository</label><p><b>No.</b> Nothing has happened to your main version. You can simply close the pull request.</p></div></fieldset>
</div>

## Practice

**1. Reading or changing?**

- a) "Which files mention the year 2019?"
- b) "Replace 2019 with 2020 everywhere."
- c) "Explain the last change in words."

<details><summary>Solution 1</summary>
<p>a) Reading. b) Changing, and risky: some of the 2019s may be right. Ask for a list first. c) Reading. The normal chat may not see the history, so you may have to paste the change.</p>
</details>

**2. Check an answer.** The AI says: "The data are cleaned in `clean_data.py`." How do you check it?

<details><summary>Solution 2</summary>
<p>Look for the file in the repository. If it exists, open it and see whether it really cleans the data. A likely file name can be made up, just like a reference.</p>
</details>

## Common problems

**My repository is not in the list.** Did you give access to it? Is it the right GitHub account? An organization may have to approve it first.

**It describes an old version.** In a Claude project, select Sync. Then ask for the first line of a file you changed.

**It cannot tell me who changed what.** Claude's GitHub connection does not read the history. Look at the commits on GitHub.

**I no longer want the connection.** Remove it in the AI app, and check on GitHub under **Settings**, then **Applications**.

## Remember

- Read first. Change later.
- One repository, one small task, one branch.
- You look at every line, and you press the button.

**Next:** [Let AI change files](Set_Up_A_Coding_Agent.md)

Sources: [GitHub in ChatGPT](https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt), [GitHub in Claude](https://support.claude.com/en/articles/10167454-use-the-github-integration).
