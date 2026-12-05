# Evaluation and tracing design

*Written 2026-10-23, from a review of the evaluation work in an earlier project, Werewolf Agent Sim
(`werewolf-agent-sim`, called "werewolf" below). Nothing here is built yet.*

## The decision in one paragraph

This project is built on Langfuse from day one: traces, prompts, datasets, experiments, scores and
annotation queues. Werewolf kept its prompts in code and used Langfuse only for traces, because a
werewolf trace does not carry what a reviewer needs to judge a call: the board, the roles, what
each seat knew. A RAG or tool-use trace does carry it: the question, the retrieved chunks, the tool
calls and the answer are all in the trace, which is what Langfuse's UI is built to show. Git stays
the source of truth for prompts, test cases and human labels. Langfuse holds copies of them, plus
the traces and scores.

## The four pain points from werewolf, and the answer here

| Pain point | What happened in werewolf | This project |
|---|---|---|
| Prompt iteration and versioning | Prompts are code, built from game state. A `prompt_bundle_hash` and the git SHA go in each trace (`Agents/run_fingerprint.py`), but no version history exists in Langfuse. The one Langfuse prompt (`SITUATION_SUMMARY_PROMPT` v1, May 2026) is out of date. | Prompts are written in Langfuse syntax (`{{var}}`) in git. A sync script publishes each changed prompt as a new Langfuse version, with the git SHA as its commit message. The app fetches by label and falls back to the git copy if Langfuse is down. Each generation is linked to its prompt version. |
| Collecting test cases | Frozen cases built by scripts (the hallucination bench's case format), run from the command line, results in files. | Cases in git, synced to Langfuse datasets by case id (with source path, SHA and content hash). New cases are promoted from interesting production traces. |
| Evaluating decisions | Mostly uncalibrated LLM judges and model readers; few human labels. | Code checks wherever a correct answer can be computed; a judge only for meaning, calibrated against human labels before any number is published. |
| Golden labels | Labelled ad hoc, outside any tool. | Human labels first, in Langfuse annotation queues, exported back to git. Then a judge calibrated against them, run at scale, with a sample of its verdicts re-read. |

## Where each thing lives

| Thing | Source of truth | In Langfuse |
|---|---|---|
| Prompts | Git (Langfuse syntax; any logic stays in code, so a prompt is an outline with named blocks) | A copy, versioned and labelled (`production`, `candidate`) |
| Test cases | Git (`cases.jsonl` per suite) | A dataset, upserted by case id |
| Human labels | Git (exported) | Annotation queue scores |
| Document index | A build record written when the index is built (see below) | The build id, on each run and each trace |
| Traces | Langfuse | Langfuse |
| Scores from runs | Langfuse (also saved with the run record) | Langfuse |

**The index build record** (added 2026-11-16). The index is an input that changes without any
change to code or prompts: a document is added, and the same question gets different search
results. So each build writes one record, and each evaluation run stores only that build's id.

```json
{"build_id": "2026-12-03-a", "embedding_model": "…", "chunking": {"size": 800, "overlap": 100},
 "documents": [{"path": "cv.md", "sha256": "3fa9…"}], "documents_hash": "b71c…"}
```

- Each document's hash is taken over its content (the file's bytes), not its name or date. It is
  always 64 characters, whatever the file's size.
- `documents_hash` is a hash of the sorted list of document hashes: one value that says whether
  two builds hold the same documents.
- The embedding model and the chunking settings belong in the record too, because changing
  either changes what is retrieved.
- The same per-document hashes let the next build skip documents that did not change.

Two runs are comparable on retrieval only if their build ids match.

UI edits to a prompt are allowed for exploring. A version that wins is pulled back into git, the
diff is reviewed, and only then does it go to production.

## Provenance: what each run and each trace carries

*Added 2026-11-16. A proposal, to be settled when this is built. The method is five questions; this
section gives the project's answers.*

**1. The questions the records must answer.** "Is version B better than version A on the fixed
cases?" for an evaluation run, and "what produced this one bad answer?" for a trace.

**2 and 3. What can change the output, and how each is identified.**

| Ingredient | How a run identifies it | Can it change without a commit? |
|---|---|---|
| Code, including the tool definitions | Git commit and a dirty flag | No |
| Prompts | The Langfuse prompt version, linked to each generation | Yes: the app fetches by label, so a prompt can change with no deploy |
| Model and settings | The values actually used, on each generation and in the run record | Yes: settings come from the environment, and the provider can change the model behind a name |
| Test cases | The dataset's name and a content hash of `cases.jsonl` | Yes: the file can be regenerated under the same name |
| Document index | The index build id (above) | Yes: a document is added |
| Live sources (job postings) | A case uses a saved response, never a live call | Yes: they change daily, so a live call would make two runs incomparable |
| The measuring | The judge's prompt version and model; the scorers by commit | Yes, for the judge's prompt |

**4. Where each value is read from.** From the code that acts on it, at the start of the run: the
model name from the function that builds the client, the prompt version from the fetched prompt
object, the build id from the index that was opened. Werewolf's stamp worked out its backend
field separately from the code that routed the call, and labelled every Claude game "vertex" for
months.

**5. What reads the stamp.**

- The script that compares two runs stops if their case hashes or index build ids differ, and
  prints every other field that differs before it prints a score.
- A run whose numbers go in the README must start from a clean commit.

**On each production trace:** the code's release, the prompt version (by the link), the model
(recorded by the tracing), and the index build id. These answer "did the complaints start with a
change?" The trace itself answers "what happened in this one case?"

**What the stamp does not do.** A stamp makes drift visible. It does not make a run repeatable: the
model can answer differently on two tries, and the provider can change what serves a model name. So
the claim is that the setup is known and a rerun is comparable, not that a result can be reproduced
exactly.

**Who writes it.** The owner decides the answers above. A coding agent writes the stamping code,
which is about 30 lines. The owner reviews it against question 4, and decides what the check in
question 5 does.

## Secrets and settings

*Added 2026-11-16, from a secrets review of werewolf.*

- All configuration in one `pydantic-settings` class. Every secret is typed `SecretStr`, so it
  prints as `**********` whether the object is logged, dumped or shown in a traceback. The real
  value comes out only through `.get_secret_value()`, which marks each place a secret is handled.
- The settings object is built once at start-up and passed in where it is needed. Nothing reads
  the environment at import time, and nothing looks a client up through a global or a context
  variable: a client is a core dependency and is passed explicitly.
- `.env` in `.gitignore` and a `.dockerignore`, both from the first commit.
- The project uses only the owner's own keys, so there is no entrusted key to handle. If that
  changes, an entrusted key is held in memory only, used only for the party that supplied it, and
  dropped with the work.
- One planted-key test: a made-up key, the provider replaced by a stand-in that raises an error
  containing it, and every sink searched for the string.

## Untrusted text in prompts

*Added 2026-11-17, from a prompt-injection review of werewolf. This project has all the parts
werewolf lacks: retrieved documents, tools, and an MCP client.*

**Decide before the first prompt is written:**

- **Use the real message roles wherever they fit.** The app's instructions in the system message,
  the user's text in a human message, a tool's result in a tool message. The provider marks those
  boundaries with special tokens that typed text cannot produce, so they cannot be forged. Never
  paste outside text into the system prompt string.
- **One section per trust level.** Text from different sources is not mixed in one block. In
  werewolf the game master's announcements sit in the same block as players' speech, with the
  same `label: text` form, and a person could type a line break and forge an announcement. The
  fix there was to stop a message spanning lines; in a new design the two would be separate
  sections from the start.
- **A text marker needs an escaping step.** Each retrieved chunk goes in
  `<document source="..." page="...">...</document>`. Before wrapping, code removes or escapes
  `<document` and `</document>` inside the chunk. A marker the content can imitate protects
  nothing. The system message says once that text inside these tags is material to analyse.
- **The label is written by code.** The source and page in the tag come from the index record,
  never from the chunk's own text.

**The controls that limit damage:**

- Each tool takes the narrowest arguments possible and checks them in its own code. Who the
  user is comes from the graph's runtime context, never from an argument the model fills in.
- `interrupt()` before any tool that sends, pays or deletes, showing the real arguments.
- Code decides what may be saved to memory; saved text is treated as untrusted when read back.
- An MCP server supplies tool descriptions as well as results, and descriptions enter the
  prompt looking like the app's own instructions. Connect only to trusted servers; treat what
  they return as outside content.
- Run the three-part check once on the finished design: does the agent hold private data, read
  text someone else wrote, and have a way to send text out? If all three, remove one.

**The reference frame:** the OWASP Top 10 for LLM Applications. The design is checked against it,
and the result is described as "checked against", not "compliant with".

## The harness shape (portable across projects)

Checked on the installed SDK (langfuse 3.14.6), `Langfuse.run_experiment` takes:

- `task(*, item) -> output`: runs the app on one case;
- `evaluator(*, input, output, expected_output, metadata) -> Evaluation`: one score per case;
- `run_evaluator(*, item_results) -> Evaluation`: totals over the run, such as a rate;
- `data`: either Langfuse dataset items or local items. Not yet confirmed: the side-by-side run
  comparison view appears to need dataset items; local items give traces and scores only.

Write every task and scorer in this shape. They then run under `run_experiment` or under a small
loop of our own, so the backend can be chosen per project.

A case freezes the state before the call, not the rendered prompt. For RAG: the question, the user
profile, and a corpus snapshot id. Each prompt version renders its own prompt from the same state.
Limit to state in any write-up: a frozen-case replay tests one call in isolation. Effects that
spread across a conversation need end-to-end runs.

## Choosing the instrument

From werewolf's `evidence/evaluation/report.md` ("Choosing the instrument: two rules the record
supports").

**Code checks what has a ground truth it can compute.** For this project:

- retrieval: hit@k and NDCG@k against labelled relevant chunks (unjudged chunks count as 0, so
  report the pooling depth);
- tool calls: the right tool, arguments valid against the schema, required fields present;
- scraped records: field formats, dates, salary ranges, duplicates;
- citations: each one points at a chunk that was actually retrieved;
- forbidden content: terms that must never appear.

**Expect extrinsic errors, not intrinsic ones.** The werewolf game is a closed world: the engine
records every event, so an invented statement contradicts the record and code can find the candidates
(see werewolf's `evidence/evaluation/factual_errors/report.md`, "What counts as a factual error"). A
document Q&A app is the opposite: the retrieved passages cover a small slice of what an answer might
say, so the main risk is an answer adding a plausible fact the documents never state. That cannot be
caught by contradiction; check groundedness instead (is each claim supported by a retrieved passage),
which needs a reader.

**Meaning needs a reader:** whether the answer is supported by the retrieved text, whether it
answers the question, and how well it is tailored to the user. In werewolf, keyword counts of
meaning disagreed with readers (32 vs 4 of 124 messages), and a regex tagger agreed with readers
63% of the time.

**When a model screens for a human, set it to catch too much.** Code narrows the scope, a cheap
model flags at high recall, a strong model or a human confirms, and a sample of the rejections is
read to find misses. In the werewolf census, 2–3 of 15 rejections were real errors, so the counts
were floors.

**A value that cannot be computed reads as missing, never as zero.**

**Calibrate before publishing.** Any judge whose number goes on a public page gets a blind
human-labelled sample first: 50–100 cases, stratified flagged and unflagged, with agreement
(true and false alarm rates, kappa) reported with intervals.

## API or MCP

- **API scripts** for anything repeated or anything that writes the record: syncing cases,
  publishing prompts, exporting labels, running experiments.
- **MCP** for exploring and one-off changes while a human watches. Not yet confirmed: Langfuse keys
  appear to be per project with no read-only scope, so an MCP session holds write access.
- The self-hosted Langfuse server used during the review exposes only prompt tools over MCP.
  Datasets, scores and annotation queues over MCP need the May 2026 release. The REST API and SDK
  already cover them.

## Job-listing sources

An initial position; the choice of sources is still open.

Indeed has no open job-search API, and scraping it breaks its terms. Sanctioned sources:

- Greenhouse, Lever and Ashby public job-board APIs (no key; e.g.
  `boards-api.greenhouse.io/v1/boards/<company>/jobs`);
- the Adzuna API (free developer key);
- government job boards with official APIs;
- company career pages only after checking robots.txt and terms, with rate limits and caching.

## Glue to write

| Glue | Effort |
|---|---|
| Tracing setup (SDK decorator or LangChain callback) | Under an hour |
| Prompt sync script (git to Langfuse) and fetch-with-fallback in the app | Small |
| Case builder and dataset sync (upsert by case id) | Small |
| Index build record (document hashes, embedding model, chunking), and the build id on each run | Small |
| The run stamp (commit, dirty flag, case hash, index build id) and the check that refuses to mix two runs | Small; agent-written, reviewed by the owner |
| Task function and scorers | The real work: this is where the domain lives |
| Label export (annotation queue scores to git) | Small |
| Score write-back from offline checks | Small |

## Open items

- Langfuse upgrade to the May 2026 release, if MCP access to datasets and queues is wanted. Needs
  the owner's yes and a database backup first.
- Self-host or Langfuse Cloud. Self-hosting keeps uploaded documents off a third party; check what
  the traces would contain either way.
