# Code map format

Purpose: the project's author will be asked, in a practice interview, to walk through how a
component works and to show the code that matters. This map tells the practice tool which files
belong to the component and where an interviewer would look. It must be faithful. Never invent.
The material is private: do not send it to any outside service. Read only; do not run the
application or change the repository.

Write ONE map file for your component, at most 1,000 words, plain markdown. State the commit
you read (`git rev-parse --short HEAD`). Give every file as a path from the repository root,
and every place as `path:line` or `path:start-end`.

Sections, exactly:

```
# <component>
Commit: <short hash>
## What it does
Three or four lines, at the level you would say aloud.
## Features
A table: feature | what it does in one line | entry point (path:line, function or class name)
## The path through the code
For the one or two most important flows (for example "one agent's turn" or "one request"), an
ordered list of steps: what happens | path:line | function. Six to twelve steps each.
## State
What this component reads and writes, and where that is defined (path:line).
## Tests that cover it
Test files, with one line each on what they check. Say what is plainly not tested.
## Places an interviewer would ask to see
Five to eight places: path:start-end | what is there | the question it invites.
## Awkward to explain
Anything that would be hard to justify on screen: a very long function, a workaround, duplicated
logic, a comment admitting a problem. Path and line for each. Leave empty if none.
```

Before you finish, check with grep or by reading that every file exists and every function or
class you name is in the file you name. Fix or remove anything that fails.

Reply with only the path written and at most three lines on anything that went wrong.
