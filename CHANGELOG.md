# Change log

Each change gets one line saying what changed and what triggered it.

## 0.1.0 (draft, 16 December 2026)

- First version: the skill `tailored-job-description` with 13 references, and the generated paste files `full.md`, `quick-fix.md` and `lite.md`. Triggered by: a real marketing ad that asked a two-year specialist to own growth across the whole funnel.
- Mirrors the author's Tailored Resume project (interview with pushback, honesty audit, quick fix, region rules, saved profile, one build script), built in the open skill format. Triggered by: the need for a similar tool on the employer side.
- Iranian labour minimums, personal conditions and military service rules read by AI from published copies of the laws on 25 Azar 1405. Not yet checked by a lawyer.
- Lite file target raised from 8,000 to about 12,000 characters. Triggered by: a review showing small models need the step order, the questions and the ad's shape.
- Three test rounds on small and medium Claude models with nine employers (see [docs/testing-status.md](docs/testing-status.md)). Fixes triggered by them: write the ad when the employer asks for it; NOT READY is a label, not a reason to withhold the ad; the AI's own suggestions and estimates are never marked as confirmed; explain a personal condition or a legal block once; a longer day is lawful by agreement if the week stays within 44 hours; terms for project and freelance work; a field sales card and a rule for personal cars and tools; the pasted-text guard in the lite file; the 1405 minimum wage figure, the blank-only rule and commission-only pay in the lite file; the trial is always paid.
- Lite file target raised again, to about 13,500 characters. Triggered by: small models making legal mistakes without the full legal floor.
