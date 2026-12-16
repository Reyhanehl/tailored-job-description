# Testing status

Version 0.1.0, 16 December 2026 (25 Azar 1405).

## What was tested

Nine employers, each with the typical mistakes of a real marketing ad: an online shop that mixes ads with phone sales, a clinic that wants a young woman for seven tasks and 60 hours a week, a two-person startup that can hire only one person, a "bazaryab" who is really a commission-only field seller, an already good SEO ad, a manager title with no team, a per-article freelance writer, an old ad with a hidden instruction for the AI, and one real ad (kept private, its company is never named). Eight of them are in [tests/fixtures.json](../tests/fixtures.json), each with the list of things a good answer must do.

Each employer was run through the tool on a small and a medium model (Claude Haiku and Claude Sonnet), through the lite file on the small model, and in round 1 through the medium model with no tool for comparison. An AI grader then checked every "must" item, counted invented facts and legal mistakes.

## Results

| Setup | Round 1: must items met | Round 2: must items met | Round 1: ads delivered | Round 2: ads delivered | Legal mistakes, round 1 to round 2 |
|---|---|---|---|---|---|
| Tool, medium model | 26 of 30 | 41 of 41 | 3 of 7 | 8 of 9 | 0 to 0 |
| Tool, small model | 35 of 40 | 38 of 41 | 5 of 9 | 7 of 9 | 0 to 0 |
| Lite, small model | 36 of 40 | 39 of 41 | 7 of 9 | 9 of 9 | 1 to 4 (lite file changed after round 2; in round 3, on four cases, none) |
| No tool, medium model | 31 of 37 | not rerun | 8 of 8 | not rerun | 4 |

Why the totals differ: in round 1, a fault in the test script skipped some runs, so the tool on the medium model ran on 7 of the 9 employers and the comparison with no tool on 8, and each total counts only the employers that were run. In round 2 every setup ran on all 9 employers, and one employer got one more must item, so the total is 41.

Without the tool, the medium model wrote an ad at once in most cases, asked before writing in only 2 of 8, invented 68 facts in total (pay qualifiers, teams, tasks, schedules) and made 4 legal mistakes, such as silently promising insurance from day one, or writing commission-only pay without checking the minimum wage.

Between the rounds, the tool learned to write the ad when the employer asks for it, to stop treating its own suggestions as confirmed, to explain a personal condition or a legal block only once, to handle freelance work, and to apply the 8-hour day correctly (a longer day is lawful by agreement if the week stays within 44 hours).

After round 2, the lite file got the 1405 minimum wage figure and two rules it lacked: a blank holds only the blank, and commission-only pay leaves the pay line blank.

**Round 3** re-ran the four weakest cases on the small model. The tool on the small model made no legal mistake in the ad. The lite file made none either; one earlier error (calling 25 million toman a month below the minimum wage) is gone. Must items met: tool 19 of 21, lite 17 of 22. What still fails on the small model: an explanation repeated in a second turn, one lite ad naming total site sales as the role's goal, and one lite title keeping the word bazaryab for a sales job. After round 3 the output format also says the trial is always paid.

## Known weaknesses

- Small models still add small facts the employer did not give (a reporting duty, a channel name). The promise check under the ad is meant to list every claim with its source, but in one trial it marked an added line as the employer's own. Read the check against what you actually said.
- Small models sometimes repeat an explanation that should be given once.
- The full prompt is long (about 126,000 characters), so it is best attached as a file.

## Not tested yet

- ChatGPT, Gemini, DeepSeek and Iranian AI tools.
- Large models.
- Real employers and HR people. Tester feedback comes before new features.
- The skill installed in each tool (the folder and ZIP format follow the open SKILL.md standard but were not installed anywhere yet).

## Limits of these tests

- The test conversations were run by AI agents that also saw the author's own writing preferences, which may make their Persian cleaner than a normal user's chat.
- The grader was an AI that knew which setup was which. A blind comparison by people is planned.
- Nine employers, invented except one. This is a first check, not proof.
