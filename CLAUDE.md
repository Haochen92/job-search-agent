# Job search agent (working name)

Early build. See the README for set-up.

## What lives where

- This repository is public. It holds code, tests, schema, generic prompt templates, design docs, and
  a fictional example config and sample corpus in `examples/`.
- Nothing personal is tracked here: no profile, criteria, résumé text, personal prompt wording or
  private evaluation cases. Those live in a private folder outside this repository. The app reads
  that folder's location from an environment variable and falls back to `examples/`.
- Fetched listings, scores, application tracking, embeddings and practice sessions live in the
  database, never in git. Keys live in an untracked `.env`.

## Rules

- Never commit personal content or absolute paths to local folders.
- Planning context and the owner's directions are private: they load from `CLAUDE.local.md` (untracked).
