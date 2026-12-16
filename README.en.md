<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/banner-dark.png">
  <img src="docs/assets/banner-light.png" alt="Tailored Job Description: one clear, honest ad for each job" width="840">
</picture>

<br>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/badge-license-dark.svg"><img src="docs/assets/badge-license-light.svg" alt="License: CC BY 4.0" height="30"></picture></a>
<a href="prompts/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/badge-languages-dark.svg"><img src="docs/assets/badge-languages-light.svg" alt="Chat in Persian or English; ads in Persian" height="30"></picture></a>
<a href="prompts/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/badge-works-dark.svg"><img src="docs/assets/badge-works-light.svg" alt="Runs in your own AI chat" height="30"></picture></a>
<a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/badge-status-dark.svg"><img src="docs/assets/badge-status-light.svg" alt="Status: v0.1.0 draft" height="30"></picture></a>
<a href="#quick-start"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/badge-setup-dark.svg"><img src="docs/assets/badge-setup-light.svg" alt="Setup: no API key, no install" height="30"></picture></a>

**[⚡ Quick start](#quick-start)** · **[📄 Which file?](prompts/README.md)** · **[🧪 Testing status](docs/testing-status.md)** · **[🌐 فارسی](README.md)**

</div>

Tailored Job Description is a set of instructions you give to your own AI tool. It then works with you like a marketing hiring specialist: it reads your old ad or notes, works out which job this really is and at what level, asks only for what is still missing, and writes one ad for one job. Marketing, growth and performance roles first, Iran first, ads in Persian.

It is the employer-side twin of Tailored Resume, which does the same for job seekers.

```mermaid
flowchart LR
    A["Old ad, notes or a manager's message"] --> B["Work out the job and level"]
    B --> C["A few short questions"]
    C --> D["One ad for one job"]
    D --> E["Checklist under the ad"]
```

## Rules it is built to follow

- It invents nothing: no pay, benefits, team size or budget you did not state. Unknown facts stay as visible blanks.
- It never writes a working condition below the Iranian legal minimum, such as insurance only after the trial (our reading of several articles) or a fixed schedule above 44 hours a week. It leaves a visible blank, explains once with the law article, and marks the ad not ready until the real condition changes.
- It never writes age, gender, marital status or appearance as a condition or a preference. If part of the work truly needs something, it writes that need itself.
- It does not read resumes, and it does not judge or rank applicants.

These are instructions to the AI, not guarantees. In tests, small models sometimes still added small details; the table under the ad shows the source of each line, but it does not always catch them. Read the ad before you publish.

## Quick start

1. Open a file in [prompts](prompts/README.md) and download or copy it. [full.md](prompts/full.md) fits most uses.
2. Start a new chat in your AI tool and attach the file. full.md and quick-fix.md are large, so attach them; lite.md can be pasted in one message.
3. Write whom you want to hire, or paste your old ad, in Persian or English.

Have an ad already? [quick-fix.md](prompts/quick-fix.md) gives a list of ready-to-paste edits and a corrected ad.

To install it as a skill, use the folder [skills/tailored-job-description](skills/tailored-job-description/SKILL.md) or the ZIP in this project's [Releases](https://github.com/Reyhanehl/tailored-job-description/releases/latest) on GitHub. Installing it as a skill has not been tested in any tool yet.

## Status and limits

- A draft. So far tested only on two Claude models (Haiku and Sonnet), with eight invented employers and one real ad whose company is never named. ChatGPT, Gemini, DeepSeek and other tools are not tested yet.
- The legal points were read by AI from unofficial published copies (not the official gazette) on 25 Azar 1405 (16 December 2026), including the Labour Law, the Social Security Act, the Public Conscription Law and the 1405 minimum-wage decision. No lawyer has checked them yet. This is not legal advice.
- The levels and job borders were drafted with AI help from occupational classifications, are not yet fully reviewed by the author, and are not official definitions.
- We found no study showing that ads written to rules like these lead to better hires in Iran. The goal is a clearer, more honest ad.

## Feedback

If you use it, share your experience in this project's [GitHub Issues](https://github.com/Reyhanehl/tailored-job-description/issues). Please do not post a real ad or any real company's details there, not even your own; an invented example is enough.

## Author and licence

Created by Reyhaneh Laam, built through AI-assisted development. Licence: [CC BY 4.0](LICENSE). Anyone, including companies, may use and adapt it with credit.

Copyright (c) 2026 Reyhaneh Laam. Provided as is, without warranties; not legal advice.
