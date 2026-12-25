# Words explained

*Product details checked on December 24, 2026.*

**You do not need to learn these words first.** Come here when one stops you. Read the short line. Open "More" only if you need it.

## Six words that get mixed up

Suppose you want AI to check the grammar of your course essay.

| Word | In this example |
| --- | --- |
| **Prompt** | "Check the grammar. Do not change my argument." What you ask now |
| **Context** | Your request, the essay and the earlier messages. What it can use now |
| **Token** | The small pieces that all this text is cut into |
| **AGENTS.md** | A note in your essay folder: "Always use American spelling." Rules for this folder |
| **Skill** | Saved steps for checking an essay, to use again. How to do one kind of job |
| **Permission** | "May I change essay.docx?" What it is allowed to do |

If you only chat in a browser, the first three are enough.

## Words you meet in every chat

### Prompt

**What you type to the AI.** A question, an instruction or a pasted text can all be a prompt.

<details><summary>More: do I need special prompts?</summary>
<p>No. Say what you want, give the material and name the limits. For example: "Shorten this paragraph to 100 words. Keep both numbers." There are no secret words.</p>
</details>

### Context

**Everything the AI can use for this answer.** This includes your messages, its replies, the files you added and saved instructions.

<details><summary>More: why does it forget what I said?</summary>
<p>Think of a desk. The AI works with the papers on the desk. The desk has a limited size, called the <strong>context window</strong>.</p>
<ul>
<li><strong>A new chat is mostly an empty desk.</strong> It may not know what you said in another chat, unless the app uses memory or a project.</li>
<li><strong>A very long chat fills the desk.</strong> Early details can be shortened, left out or missed.</li>
<li><strong>More paper is not always better.</strong> The right three pages often work better than 300 pages.</li>
</ul>
<p>What to do: start a new chat for a new task, and paste the few facts it needs.</p>
</details>

### Token

**A small piece of text.** It can be a word, a part of a word or a punctuation mark. AI companies measure text in tokens.

<details><summary>More: how many tokens is my text?</summary>
<p>For English, 100 tokens are about 75 words, by OpenAI's rough estimate. A 1,500-word essay is about 2,000 tokens. Other languages and other models give different counts.</p>
<p>You meet the word in two places: how much fits in the context, and what developers pay. You do not have to count tokens to use a chat app. Just remember: <strong>long texts and long chats use more.</strong></p>
<p>A "token" can also be a secret key that lets a program into an account, for example on GitHub. That is a different thing. <strong>Never paste that kind of token into a chat.</strong></p>
</details>

### Memory

**Facts the app saves and may use in later chats.** Context is the desk for today. Memory is a small notebook that stays.

<details><summary>More: can I see and delete it?</summary>
<p>Look for memory in the app's settings. Check it now and then, because an old fact can lead to a wrong answer. Deleting a chat does not always delete a saved memory.</p>
</details>

## Words you meet when AI works on your files

### Agent

**An AI that takes steps, not only writes answers.** It can open files, run commands, look at the result and go on. Codex and Claude Code are examples.

### Local permission

**Your answer to "May the AI do this on my computer?"** Reading a file, changing a file, running a command and using the internet are different things. You can allow one and refuse another.

<details><summary>Should I click Allow?</summary>
<p>Ask three questions: <strong>What will it do? To which file or folder? Can I undo it?</strong></p>
<table>
<thead>
<tr>
<th>It wants to</th>
<th>What to do</th>
</tr>
</thead>
<tbody>
<tr>
<td>Read a file in your practice folder</td>
<td>Usually fine, if you may share that file with the AI company</td>
</tr>
<tr>
<td>Change a file in your practice folder</td>
<td>Fine if you have a copy. Look at the change afterwards</td>
</tr>
<tr>
<td>Run a command you do not understand</td>
<td>Not yet. Ask: "Explain this in plain words. What will change?"</td>
</tr>
<tr>
<td>Delete files, or work outside the folder</td>
<td>Say no, unless you asked for exactly this</td>
</tr>
<tr>
<td>Install something, send something or use a password</td>
<td>Stop. Find out why it is needed</td>
</tr>
</tbody>
</table>
<p><strong>"Allow once" and "always allow" are different.</strong> Choose once while you are learning.</p>
<p>Reading matters too. When a cloud AI reads a local file, the text it reads is normally sent to the company. "Local" tells you where the file is, not that the text stays there.</p>
</details>

<details><summary>More: what are permission modes?</summary>
<p>They decide how often the tool asks. Names and defaults differ, and they change.</p>
<ul>
<li><strong>Claude Code:</strong> in the manual mode it can read in your folder, and asks before it changes files. Other modes ask less often.</li>
<li><strong>Codex:</strong> in its Auto setting it can read, change files and run commands in your folder without asking. It asks before it changes files outside the folder or uses the internet for a command. There is also a read-only mode.</li>
</ul>
<p>Avoid any mode that skips all checks. Claude's own guide keeps it for isolated machines. Details: <a href="https://code.claude.com/docs/en/permission-modes">Claude Code</a>, <a href="https://learn.chatgpt.com/docs/agent-approvals-security">Codex</a>.</p>
</details>

### AGENTS.md

**A plain text file with standing rules for AI in one folder.** It saves you from repeating them. You write it in normal sentences.

<details><summary>More: what do I write in it?</summary>
<p>For a course essay, this is enough:</p>
<pre><code>This folder holds my essay for a course.
Use American spelling.
Do not change files in the folder &quot;original&quot;.
Tell me which files you changed.
</code></pre>
<ul>
<li><strong>Codex</strong> reads AGENTS.md before it starts to work. <strong>Claude Code</strong> uses a file called CLAUDE.md, and can also read AGENTS.md instead.</li>
<li>It is for tools that work in folders. In a normal chat, use the instructions of a project.</li>
<li><strong>It is a request, not a lock.</strong> The AI can miss a rule. To protect a file, keep a copy elsewhere or refuse permission.</li>
<li>Do not put passwords or private data in it.</li>
</ul>
</details>

### Skill

**Saved instructions for one kind of job.** The AI can open them when the job comes up. A skill can also hold examples and small programs.

<details><summary>More: when is a skill worth it?</summary>
<p>When you have explained the same steps three times. For example: "How I format my reference list."</p>
<p>Skills do not make the model smarter, and you do not need any to start. They work in Claude and Codex. In ChatGPT, whether you have them depends on your account. A skill from the internet can contain programs, so install only from a source you trust.</p>
</details>

## Prompt, project, AGENTS.md or skill?

| You want to say | Put it in |
| --- | --- |
| "Shorten this paragraph." Only now | A **prompt** |
| "This is my labor economics course." For all chats about it | The instructions of a **project** |
| "Do not touch the folder *original*." For AI working in this folder | **AGENTS.md** |
| "Follow these five steps for every reference list." In many places | A **skill** |

**Start with a prompt.** Move it to one of the others only when you are tired of repeating it.

<div data-econ-kit>
<fieldset class="quiz"><legend>AGENTS.md says "Never delete files." The AI asks for permission to delete one. What does this show?</legend>
<div><label><input type="radio" name="rule"> It cannot happen. The rule makes it impossible</label><p><b>No.</b> The rule is text that the AI reads. It can still get it wrong.</p></div>
<div><label><input type="radio" name="rule"> The rule guides it, but your answer to the question still matters</label><p class="ok"><b>Yes.</b> Say no, and ask why it wanted to delete the file.</p></div>
<div><label><input type="radio" name="rule"> You should allow it, because the AI knows the rule</label><p><b>No.</b> Knowing a rule is not the same as following it.</p></div></fieldset>
</div>

## Other words you may see

| Word | Short meaning |
| --- | --- |
| **Connector**, **app**, **plugin** | An addition that links the AI to another service, such as Google Drive. A plugin can also bring skills |
| **MCP** | A shared standard for making such links. You can use a connector without knowing it |
| **API** | A way for programs to use a service. It is usually paid separately from your chat plan |
| **Terminal**, **command line** | A window where you type commands instead of clicking |
| **Repository** | A project folder whose history is kept, often on GitHub |
| **Sandbox** | A closed area that limits what a program can reach |
| **Reasoning**, **thinking**, **effort** | How much work the model does before it answers |
| **Hallucination** | A made-up statement that sounds true |

## Remember

- Prompt: what you ask. Context: what it can use. Token: how text is measured.
- AGENTS.md and skills guide the AI. Permissions limit it.
- If you do not understand a request for permission, do not allow it yet.

**Go back to:** [What is AI?](What_An_AI_RA_Can_Do.md), or look at the [cheat sheet](../03_Templates/Cheat_Sheet.md)

Sources: [tokens](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens), [context](https://platform.claude.com/docs/en/build-with-claude/context-windows), [AGENTS.md](https://agents.md/), [AGENTS.md in Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [CLAUDE.md and AGENTS.md in Claude Code](https://code.claude.com/docs/en/memory), skills in [Claude](https://support.claude.com/en/articles/12512176-what-are-skills) and [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), [MCP](https://modelcontextprotocol.io/docs/getting-started/intro).
