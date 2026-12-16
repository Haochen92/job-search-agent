---
name: likely-questions
description: Scan a project's write-up, evidence reports and code, and write the ranked list of questions an interviewer is likely to ask about it, with follow-ups, where the write-up answers each, and what it leaves unanswered
---

Write or update the list of likely interview questions for a project: $ARGUMENTS

The arguments name the project and give, or point to a file that gives:

- the page an interviewer actually sees (an overview, a README, résumé lines);
- the folder of the detailed write-up;
- the folder of evidence or experiment reports, if any;
- the code repository;
- the role being applied for;
- the output folder;
- any scope the owner has ruled out.

If one of these is missing, ask once, then proceed with what there is and say what was left out.

## What this produces

A list to draw on in practice interviews. It is not a script, and it holds no answers. Answers
are prepared later by the owner with a coach. The list exists because choosing which questions
matter is a judgement over the whole project, which a practice interviewer that sees one chapter
cannot make.

## Whose point of view to take

Write every question as the interviewer in a project deep dive, not as a reviewer of the
write-up and not as someone who has read the code.

- **Who they are.** A senior engineer on the team that is hiring for the named role. They do
  that job every day, and they ask about what they deal with in it.
- **What they have seen.** The résumé line and the visible page, perhaps a glance at the
  repository. Nothing else.
- **What they want to find out in about forty minutes.** Did this person really build it? Do
  they understand why it works and where it breaks? Is their judgement sound when they chose
  between options? Do they know what their evidence does and does not show? Would the design
  survive real use?
- **How they ask.** They open broadly on a subject, then go two or three levels deeper on the
  same subject, following what the candidate says. They press hardest where an answer sounds
  rehearsed, where a number is quoted, and where a claim is larger than its support.
- **What they do not care about.** The rules of the project's own domain for their own sake, the
  names of functions, and details that only matter inside this codebase.

A useful test for each question: would this interviewer ask the same kind of question of a
different candidate with a different project? If the question only makes sense to someone who
has read the detailed pages, it is a reviewer's question and is left out or reworded.

## Rules that hold throughout

- **Start from what the interviewer sees.** Every opening question must be one that a person who
  read only the visible page could ask. The detailed material is used to find where a question
  is hard for the owner and whether the write-up answers it. It is not a source of details to
  ask about. A question about an implementation detail that the visible page gives no reason to
  ask is left out.
- **Never invent.** A fact about the project comes from a page, with an exact quote. Where the
  material is silent, say so. Silence is a finding, not a gap to fill.
- **The material is private.** Do not send any of it to an outside service.
- **Reading is delegated to cheaper readers; judgement is not.** Readers produce digests. The
  questions are written by the strongest model, and the model running this skill merges and
  ranks them itself.

## Step 1. Fix what the interviewer sees

Read the visible page yourself, in full. Read any research the owner has on what interviewers
for this role ask.

## Step 2. Digest everything once, and keep the digests

Give readers the pages in groups of about 100 KB. Each reader follows `digest_format.md` in this
skill's folder and writes one digest file per page into `<output>/<project>_digests/`. Add one
reader per group of evidence reports, and one for the code repository at the level of "what is
here and why": stack and versions, structure, tests, how it runs and deploys, data, and what a
visitor to the repository might pick on.

On a later run, digest only the pages whose content changed since their digest was written.

## Step 2a. Map the key components of the code (when a code walkthrough is wanted)

An interviewer may say "show me the code for that". Choose the project's key components in the
same way as the questions: what an interviewer would ask to be shown. Give each component to one
reader, who follows `code_map_format.md` in this skill's folder and writes one map file into
`<output>/../code_maps/<project>/`. Each map is checked by a script: every file it names exists
at the commit, and every function it names is found in that file.

## Step 3. Generate from four angles

| Angle | What it yields |
|---|---|
| The role's concerns | Each area of the project crossed with the eight question types below, so that no area lacks, for example, a question about failure |
| What interviewers report asking | Questions from the owner's interview research, applied to this project |
| The sceptic | A challenge to each headline claim and each stated number |
| The standard deep-dive questions | The ones every interviewer asks (the hardest bug, the biggest trade-off, what you would change), made specific to this project |

The eight question types: architecture, mechanism, decision, evidence, failure, ownership,
change, hindsight. Each can be asked to check knowledge or to challenge the design.

Grounds that make a question likely, recorded on each entry: a concern of the role; a headline
claim; a stated number; a decision with an obvious alternative; an unusual choice; a weak point;
built with AI.

## Step 4. Generate twice, independently, then merge

Start two generators that cannot see each other's list: two fresh agents on the strongest
model, each given the visible page, the digests, the research, the role, and this skill's
sections on point of view, rules, step 3 and step 5. Each writes 50 to 70 entries as a data
file. Do not write one of the two lists yourself if you have already seen an earlier list for
this project, because that pass would not be independent.

Merge them yourself:

- Pair the entries that ask about the same subject. This pairing is a judgement and is done by
  reading both lists, not by matching words.
- A paired entry keeps the higher tier, the follow-ups of both with near-duplicates removed,
  and the sources and quotes of both. Record on each entry whether both passes found it.
- An unpaired entry is kept, ranked a little lower than its own pass ranked it.

Report the overlap: how many entries of each pass had a counterpart, and how many tier 1
entries were found by both. High overlap is the only available sign of coverage, and it
overstates it, because the two passes share a model, the digests and these instructions. Say
so. Low overlap means a third pass is worth running. If the owner has their own earlier
preparation notes, compare the merged list with them as a further, more independent check.

## Step 5. Shape of an entry

| Field | Content |
|---|---|
| Area and subtopic | The chapter and page of the write-up it belongs to, or "whole project" |
| Question | The opening question, in the words an interviewer would use |
| Follow-ups | Two to four deeper questions on the same subject, in the order an interviewer would go |
| Type | One of the eight |
| Grounds | One or more of the grounds above |
| Why likely | One or two sentences |
| Answered in | The pages that answer it |
| Not written | Follow-ups the write-up does not answer |
| Hard part | Where the honest answer is uncomfortable: a result that did not hold, a small sample, something untested |
| Tier | 1: prepare an answer. 2: know where the answer is. 3: kept for later |

Rank within the whole list by likelihood. Nothing is dropped: an entry judged unlikely goes to
tier 3. Aim for about 20 entries in tier 1 and about 30 in tier 2.

## Step 6. Check

- Every figure and quote in an entry is confirmed against its page by a script that searches
  for the exact quote. An entry with a quote that is not found is corrected or loses the figure.
- An entry that rests on hidden authoring notes or on an unpublished report is marked, because
  a reader of the visible pages cannot know it. It is kept: it is true of the project, and the
  owner should be ready for it.
- No entry contains an answer.

## Step 7. Write the output

- `<output>/<project>.md`: the list, readable, with an index by area at the top and a short
  "prepare first" section.
- `<output>/<project>.json`: the same entries as data, one object per entry with the fields of
  step 5, plus `origin: "analysis"`, the model, and the date.
- `<output>/<project>_gaps.md`: what the write-up leaves unanswered, by page. The owner decides
  later whether to fill any of it.

Finish by telling the owner: how many entries per tier, the overlap between the two passes, how
many quotes failed the check, and what was not read.

## Updating an existing list

Keep every entry the owner added or changed, and every entry whose origin is not the analysis.
Add new entries, re-rank, and list what changed. Never remove an entry the owner kept.
