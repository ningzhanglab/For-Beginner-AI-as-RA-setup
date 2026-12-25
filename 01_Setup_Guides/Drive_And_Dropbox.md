# Drive and Dropbox

**How do I use AI with Google Drive or Dropbox?**

*Steps checked against the official help pages on December 24, 2026. We have not tried them with a real account.*

**Before this page:** [May I share this?](Privacy_And_Data.md) To follow the steps you need an account. You can read and practice without one.

**The short answer:** for one file, upload a copy. Connect your whole Drive or Dropbox only if you often need it, and know what the AI may change there.

## You will learn

- Choose between a copy and a connection.
- Find out whether the AI has your newest version.
- Protect files that also exist on your other devices.

## Three ways

| | A. Upload a copy | B. Add one file from the cloud | C. Connect and let it search |
| --- | --- | --- | --- |
| **What you do** | Attach a file from your computer | Pick one file in Drive | Ask "Find my notes on..." |
| **What it can reach** | That file | Your account is connected, but you choose the file | Files your account can open |
| **Your original** | Stays as it is | Stays as it is when you only add it | May be changed, if the service allows it |
| **Good for** | Most tasks | A document you already keep in Drive | Many files, often |

**Start with A.** It is the easiest one to understand and to stop.

<div data-econ-kit>
<div class="warn"><b>"Files your account can open" is a lot</b><p>It can include folders that other people shared with you, such as a coauthor's data or student work. You may be allowed to read a file and still not be allowed to share it with an AI company. If you are not sure, use Way A with a file you may share.</p></div>
</div>

## Connect Google Drive

<div data-econ-kit>
<div class="tabs"><fieldset><legend class="sr">Which app do you use?</legend><label><input type="radio" name="drive" value="a" checked>ChatGPT</label><label><input type="radio" name="drive" value="b">Claude</label></fieldset>
<p class="pa"><b>1.</b> Open <b>Plugins</b>, find <b>Google Drive</b> and choose to connect. <b>2.</b> Sign in to the right Google account. <b>3.</b> Read the list of permissions before you agree. <b>4.</b> Back in the chat, paste the link of one file and ask about that file only.</p><p class="pb"><b>1.</b> In a chat, select the plus sign, then <b>Add from Google Drive</b>. Sign in to Google if it asks. <b>2.</b> Search for the file or paste its link. <b>3.</b> In a project, open <b>Files</b>, select the plus sign and choose <b>Drive</b>.</p></div>
</div>

A school or work account may need permission from an administrator.

## Connect Dropbox

<div data-econ-kit>
<div class="tabs"><fieldset><legend class="sr">Which app do you use?</legend><label><input type="radio" name="dropbox" value="a" checked>ChatGPT</label><label><input type="radio" name="dropbox" value="b">Claude</label></fieldset>
<p class="pa"><b>1.</b> Open <b>Plugins</b> in the left sidebar. <b>2.</b> Select <b>Dropbox</b>, then <b>Install plugin</b>. <b>3.</b> Sign in. If you have a personal and a work account, choose the right one.</p><p class="pb"><b>1.</b> Select the plus sign, then <b>Add connectors</b>. <b>2.</b> Select the plus sign next to <b>Dropbox</b>. <b>3.</b> Sign in and select <b>Continue</b>.</p></div>
</div>

## Can it change or delete my files?

Do not assume that a connection is "read only".

| | ChatGPT | Claude |
| --- | --- | --- |
| **Google Drive** | It can create, change, move, share and delete files if you gave Google permission. It may ask you first | It can change, move or delete only files that it created |
| **Dropbox** | It can move, copy, delete and restore files. Dropbox says it asks before a change | It can organize folders and, if file transfer is on, save an edit back to the original |

Read every question that asks for permission. Look for three things: **which file, what happens to it, and who will see it.** If one of them is not clear, say no.

## Does it see my newest version?

Not always. This is a common reason for an answer that looks out of date.

| What you did | When you change the original |
| --- | --- |
| Uploaded a file | The AI still has the old copy. Upload it again |
| Added a Google Doc to a **chat** in Claude | Old copy. Add it again |
| Added a Google Doc to a **project** in Claude | It updates, but this can take hours |
| Added a Drive file to a **project** in ChatGPT | It does not update by itself |
| Asked it to search the connected account | Ask it to name the file and the date, then check |

**A quick test:** change one word near the top of your document. Then ask:

```text
Copy the first sentence of the file "seminar notes" exactly.
Tell me the name of the file you used. Do not change anything.
```

If your new word is missing, it has an old copy.

## A folder on your computer that syncs

Dropbox and Google Drive can also keep a normal folder on your computer. Some desktop AI tools can work in such a folder. **If the AI deletes a file there, the change can travel to your other devices and to your coauthors.**

Before you let AI work on local files:

1. Copy the files to a practice folder **outside** the synced folder.
2. Let the AI work there.
3. Look at the result, then copy back only what you want.

If something does go wrong, look for older versions and deleted files on the Drive or Dropbox website. How long they are kept depends on the service and your plan.

## Disconnect when you are done

| Service | Where |
| --- | --- |
| **Google** | Your Google account's page for connected apps: [myaccount.google.com/connections](https://myaccount.google.com/connections) |
| **Dropbox** | On the website: your picture, **Settings**, **Apps**, then **Disconnect** |

Disconnecting stops new access. It does not remove text that is already in your old chats.

## Practice

**1. Choose A, B or C.**

- a) You want comments on one paragraph of your own essay.
- b) You want a summary of a Google Doc that you wrote yourself.
- c) Your Drive holds interview files that a coauthor shared. You want help with a public article.

<details><summary>Solution 1</summary>
<p>a) A, or simply paste the paragraph. b) A or B. c) A, with the article only. A connection could also reach the interviews.</p>
</details>

**2. Read the question.** The AI asks: "Share *thesis draft* with anyone who has the link?" You had asked for a summary. What do you do?

<details><summary>Solution 2</summary>
<p>Say no. A summary does not need sharing, and "anyone with the link" is not only you. Then ask why it wanted to do this.</p>
</details>

**3. Find the cause.** You corrected a date in your Google Doc an hour ago. In the same Claude chat, the AI still uses the old date. Why?

<details><summary>Solution 3</summary>
<p>The chat has a copy from the moment you added the document. Add it again. Then ask for the sentence with the date and check it.</p>
</details>

## Common problems

**I cannot find Drive or Dropbox in the list.** Your plan, country or school may not offer it. Use Way A.

**It connected the wrong account.** Disconnect, sign out of the other Google or Dropbox account, and connect again.

**It cannot find my file.** Give the exact name or paste the link. Check that this account can open the file.

**It missed a chart in my document.** Some connections read only the text. Add the chart as a picture, if you may share it.

## Remember

- One file: upload a copy.
- A connection can reach more than you think, and may change files.
- Test for the newest version. Work outside the synced folder.

**Next:** [Website, desktop app or phone?](Web_Desktop_Or_Phone.md)
