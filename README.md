# Job search agent (working name)

A single-user assistant for a job search: interview practice grounded in the owner's own notes,
write-ups and codebases, and job-search support (listings, company research, cover letters).

Status: design stage. No code yet.

## Configuration and personal data

Nothing personal is tracked in this repository. The owner's profile, the criteria used to rank
companies, and the personal prompt wording for cover letters and company research live in a private
folder outside it. The app reads that folder's location from an environment variable and falls back
to the fictional example config and sample corpus in `examples/`, so the project runs without any
private material.
