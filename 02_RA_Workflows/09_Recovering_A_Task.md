# 09 Recover a Task That Drifted

**Before you share** · Check that you are allowed to share the material with this service. [May I share this?](../01_Setup_Guides/Privacy_And_Data.md)

**Goal:** get back to a known state when the assistant changed too much or forgot a decision.

## Stop and save

Do not ask for more edits yet. Save the current version under a new name. Keep your earlier copy.

## Find what is true

| What happened | Look here first |
|---|---|
| It changed files or lines you did not name | Compare with your copy, or the diff |
| It forgot a decision | Your decision log |
| It answers about the wrong file | The files attached to this chat or project |
| It repeats a rejected claim | The source passage |

## Hand over / keep

| Hand over to the AI | Keep for yourself |
|---|---|
| Listing what it changed | Confirming the list against your copy |
| Summarizing the chat | Correcting the summary |
| Redoing one bounded step | Choosing what to restore |

## Restart with a hand-off note

```text
Summarize this task in five lines: goal, decisions made, files used,
what may change, open questions. Mark anything you are unsure of.
```

Check the note against your own records. Then open a new chat, paste the corrected note and ask for one small step.

## Restore only what you must

Copy back the affected lines or the affected file. Do not delete the whole project to undo one edit. If you use Git, look at the diff before you restore anything.

## Check

- [ ] Earlier copy still exists
- [ ] Every unwanted change is reversed and no wanted one is lost
- [ ] The new chat has the current files and decisions
- [ ] I wrote down what caused the drift and one rule that would help

## Watch out

- **A summary is a new claim.** It can leave out the decision you care about.
- **"Restored" is not proof.** Compare the text yourself.
- **Long chats.** Start a new one when answers ignore earlier limits.
