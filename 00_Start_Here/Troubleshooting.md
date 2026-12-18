# Troubleshooting

**No account or PDF?** [Read a complete conversation](First_Conversation.md) or [inspect Mia’s fictional table](Check_One_Answer.md). If copying fails, select the text manually and save it in a new document. If no file changed, [check where edits appear](../01_Setup_Guides/Set_Up_A_Coding_Agent.md#where-did-the-edit-go).

## "It gave me a reference that doesn't exist"

This is the most common and most dangerous failure. Don't ask it to "double-check"; it may confirm its own invention.

- Search the title in Google Scholar, Semantic Scholar, OpenAlex or RePEc yourself.
- From now on, find references in a database first and give the AI the real list to sort or summarize ([Literature review](../02_RA_Workflows/01_Literature_Review.md)).
- Add to your instructions: *"Never list a reference from memory. Mark anything you have not seen in my files or a search result as UNVERIFIED."*

## "The number is wrong" or "The number changed between answers"

The figure may lack evidence. Check how it was obtained.

- Ask for code that computes it, and run the code yourself.
- If it read the number from a PDF, ask for the table and page, and look.

## "It forgot what we agreed earlier"

Long chats push early details out of view, and a new chat may have different context.

- Put lasting facts and rules in the **project instructions**, not in a chat message.
- Start a fresh chat for each new task; paste a short summary of decisions so far.
- Keep a `decisions.md` file in your project and upload the latest version.

## "It changed things I didn't ask it to change"

Common when editing writing or code.

- Say what must not change: *"Do not change numbers, variable names, citations or equations."*
- Ask it to show changes only, or to list every change it made.
- For code, have the agent work on a **branch** and review the changes before accepting ([Set up a coding agent](../01_Setup_Guides/Set_Up_A_Coding_Agent.md)).

## "The code runs but the result looks off"

- Check the row count before and after every merge, filter and reshape.
- Run it on a tiny example where you know the answer.
- Ask: *"List every assumption this code makes about the data."* Then check each one.

## "It refuses, or the answer is vague"

- Give it the context and files it needs; vague answers often mean it is guessing.
- Break the task into a smaller first step.
- Say who the answer is for: *"Explain to a first-year PhD student."*

## "It agrees with everything I say"

Assistants tend to agree with the person they are talking to.

- Ask for the opposite case: *"Argue that my identification strategy fails. Give the three strongest objections."*
- Don't reveal which answer you hope for when you ask a factual question.

## "I can't find the feature the guide mentions"

AI apps rename and move features often. Search the app's official help for the feature's purpose (for example "project instructions" or "upload files") rather than the exact name used here.

Still stuck? Write down what you asked, what you got and what you expected, then try a fresh chat with a smaller task.
