# Digest format

Purpose: these digests are read by a model that writes the questions a hiring interviewer for
the role named in your task would likely ask the project's author in a project deep dive. The digest must be faithful. Never invent. This
material is private: do not send it to any outside service; no web access is needed.

Write ONE digest file per source page, in the output folder you are given, named after the
source file (for example `evaluation__judges.md`: the path with `/` replaced by `__`). At most 450 words per digest (600 for a page over 40 KB). Plain markdown.

Many pages hold HTML comments (`<!-- ... -->`) with authoring notes and superseded drafts. A
reader of the published page does not see them. Take content from the visible page text. Use a
comment only when it holds a fact that matters and is not on the page, and mark that item
`[hidden]`.

Each digest has exactly these sections:

```
# <source path>
Visible to a reader: yes | evidence report (not published) | code
## What it covers
Two or three lines.
## Claims and numbers
One bullet each. For every number give a short EXACT quote from the page (copy the characters
exactly, 5 to 20 words, in double quotes) so a script can find it. Mark [hidden] if from a comment.
## Decisions
One bullet each: chosen | alternative named (or "none named") | reason (or "no reason written") | cost (or "none stated").
## What went wrong or is weak
Failures, incidents, reversals, things stated as untested, small samples.
## Production points
Only what the page says about: reliability, failure handling, concurrency, state, scaling,
observability, cost, latency, security, testing, deployment. Omit the section's bullets that do
not apply.
## Not answered
Obvious interviewer questions on this page's subject that the page does not answer.
```

Keep to engineering substance at the level an interviewer would ask about. Skip low-level
implementation trivia.

When you have written all your digest files, reply with only: the list of files written, and
at most three lines on anything that went wrong. Do not repeat the digests in your reply.
