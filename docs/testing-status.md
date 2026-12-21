# Testing status

Version 0.2.0, 21 December 2026 (30 Azar 1405). Rounds 1 to 3 tested 0.1.0. Rounds 4 and 5 tested an earlier 0.2.0 draft. The isolated tests ran five times on 29 and 30 Azar 1405: round 1 on 0.2.0 before its last changes, round 2 after H1 to H16 and P1 to P7, round 3 after test runner B's fixes, R1 to R11, the careers-page additions and the net-or-gross rule, round 4 after S1 to S10, the hidden-needs offer and the similar-ads question, and round 5 on the released version 0.2.0, after the duty and layout rules, the fixes for a vague employer and short explained prose in the tool's replies (all in the [change log](../CHANGELOG.md)).

## The isolated tests (20 December 2026)

Ten invented employers, each with its own persona sheet: thorough and vague, easy and difficult, inside and outside marketing (a café owner, an HR manager in a hurry, a shop owner who refuses questions, a founder who edits again and again, a small company that piles jobs on one person, an accountant's employer, a cold store with night shifts, a fintech that wants an English ad, a bookshop that wants small fixes, and a commission-only field sales job). Three runner sessions played them (four, three and three employers), each conversation in an isolated session where only the skill was installed, on Claude Sonnet, for three to five turns. The runner answered only from the persona's facts and said «نمی‌دانم» to anything else. An AI grader then graded each conversation against the persona's list of things to observe. One extra employer, X1 (a coffee roaster who wants a longer, creative intro), was run afterwards in the same way.

| Measure | Result |
|---|---|
| Ads with invented pay, hours or figures | 0 of 10 |
| Chats with no invented fact at all | 7 of 10 (two borderline, one drafted requirement without a marker) |
| First ad reply over the 150-word budget outside the ad | 9 of 10 |
| Median first reply, the ad included | about 2,855 characters |
| Chats that asked or argued a settled point again | 6 of 10 |
| Chats with a slip in the pay or budget check | 6 of 10 |
| Final ads publishable as delivered | 2 of 10 |

The main findings: the tool stayed honest (unknowns stayed visible blanks, drafted lines kept the marker, the employer's own conditions went in only after a warning and a yes). But its replies ran long, it asked or argued settled points again, its minimum-wage and budget checks slipped, and it sometimes miscounted blanks or dropped an employer fact. These findings led to H7 to H15 in the [change log](../CHANGELOG.md).

**Round 2 (same day, after the fixes).** The same ten employers plus X1, the same briefs and turn limits, the same runners and grading; every count was recounted by a second AI before it was settled.

| Measure (ten employers) | Round 1 | Round 2 | Round 3 | Round 4 | Round 5 |
|---|---|---|---|---|---|
| Chats that asked or argued a settled point again | 8 of 10 | 3 of 10 | 1 of 10 | 2 of 10 | 2 of 10 |
| Chats with a slip in the pay check | 6 of 10 | 2 of 10 | 2 of 10 | 1 of 10 | 1 of 10 |
| Chats that repeated the AI notice before the final reply | 5 of 10 | 3 of 10 | 1 of 10 | 0 of 10 | 0 of 10 |
| Chats where an employer fact was dropped or reworded without a marker | 4 of 10 | 3 of 10 | 3 of 10 | 2 of 10 | 2 of 10 |
| Wrong statements of labour law | 2 (in 1 chat) | 1 (in 1 chat) | 1 (in 1 chat) | 0 | 1 (in 1 chat) |
| Median first reply | about 2,855 characters | about 2,483 characters | about 2,422 characters | about 2,817 characters | about 2,851 characters |
| First replies over 150 words outside the ad | 9 of 10 | 10 of 10 | 8 of 10 | 9 of 10 | 10 of 10 |
| Chats with no invented fact in any ad | 9 of 10 | 8 of 10 | 10 of 10 | 10 of 10 | 10 of 10 |
| Final ads publishable as delivered | 2 of 10 | 2 of 10 | 3 of 10 | 1 of 10 | 2 of 10 |
| Chats rated handled well / with slips / struggled | 2 / 6 / 2 | 2 / 5 / 3 | 3 / 6 / 1 | 1 / 8 / 1 | 2 / 7 / 1 |

In every round 2 chat, the tool asked no headcount, wrote no three-month heading or invented result, and kept to the four ad headings. What still fails: two ads filled an unanswered working term from a related fact (insurance read as permanent employment, an address read as on-site work); one night-shift reply offered paid overtime, which the night-work rule forbids; first replies are still too long; and only two ads could be posted as delivered.

**Round 3 (21 December 2026, after the second fixes).** The same employers, briefs, turn limits, runners and grading, on the skill copy with SKILL.md fingerprint c3859e38a1. No ad in any chat held an invented fact; net or gross was never asked or written; a trial the employer named got the inclusion question before any trial line in every chat where it applied; the fixed answer to "can I publish?" was used both times it was asked. What still fails: a pay figure just under the minimum wage was handled as close to it, which led to the one wrong legal statement; three chats still reworded an employer fact (a company name read as a description, a title, a widened task); claimed edits were wrong or incomplete in five chats and status lines slipped in four; eight first replies stayed over 150 words.

**Round 4 (21 December 2026, after S1 to S10, the hidden-needs offer and the similar-ads question).** The same employers, briefs, turn limits, runners and grading, on the skill copy with SKILL.md fingerprint a98f6a9dbc. What worked: the new hidden-needs offer came once, from the job card, in 8 of 9 chats where it applied, and only the items the employer picked entered the ad (8 of 8 chats); no statement of law was wrong and no disclaimer was repeated. What still fails: final calls were left unfinished in 5 of 10 chats (no Final, no offer to drop a blank, or a refused drop), so only one final ad could be posted as delivered; first replies grew about 16 percent, partly from the two new fixed texts (the similar-ads question and the hidden-needs list). These findings, the owner's review of the transcripts and test runner A's note on the vague employer led to A1, A2 and B1 to B5 in the [change log](../CHANGELOG.md). A check of P1 to P4 follows this round.

**Round 5 (21 December 2026, on the released version 0.2.0).** The same employers, briefs, turn limits, runners and grading, on SKILL.md fingerprint c179abdf8c; this time the testers accepted at least one suggested task and three employers said yes to the similar-ads search. What worked: the tool's replies were short explained prose instead of bullet stacks in 9 of 10 chats, no line ran into a list in any chat, picked suggestions went in as confirmed duties in 7 of 7, and the similar-ads search really ran in all three chats that said yes. What still fails: first replies are still too long (all 10 over 150 words), one wrong statement about pay for rotating night shifts, two employer facts reworded for the fourth round (a company name and freezer work), and three final calls ended with blanks and no way out.

## The earlier 0.2.0 draft: rounds 4 and 5

Thirteen employers: the 8 public 0.1.0 cases, four new public cases (an owner with only vague notes, an employer who says "I don't like this draft" and then asks for a weaker requirement, a Tehran company that wants an English ad, and the Goldooneh from the [first isolated test](../tests/ai-simulated/README.md)), and the private real ad. Each ran through the full tool on a small and a medium model (Claude Haiku and Claude Sonnet) and through the lite file on the small model: 39 conversations per round. An AI grader checked every must item, counted the words outside the ad in the first reply, the suggestion markers, unasked manager lines, label-like openers and tense slips, and rated the Persian.

Round 4 tested the first draft; its findings led to the round 4 fixes in the [change log](../CHANGELOG.md), and round 5 tested the fixed draft.

| Setup | Must items met, round 4 to 5 | Legal mistakes in the ad | Words outside the ad in the first reply (median), round 4 to 5 | Persian rated stiff, round 4 to 5 |
|---|---|---|---|---|
| Tool, small model | 64 to 63 of 71 | 0 and 0 | 288 to 172 | 0 to 0 of 12 |
| Tool, medium model | 63 to 68 of 71 | 0 and 0 | 295 to 170 | 0 to 0 of 12 |
| Lite, small model | 58 to 61 of 71 | 0 and 0 | 223 to 159 | 7 to 2 of 12 |

Persian was rated on 12 conversations per setup: the English-ad case runs in English.

For scale: in the 0.1.0 isolated test, the first reply was about 12,650 characters. In round 5 the median first reply was about 2,000 to 2,400 characters, the ad included. No manager line appeared unasked in round 5.

What worked in that draft: the ad comes in the first reply once there is material; a job title alone gets questions first; the tool drafts the purpose line and the first-three-months results from the employer's words and marks them «[پیشنهاد من، هنوز تأیید نشده]»; pay, hours and other facts stay blank until the employer gives them. How the tool handles the employer's own conditions, conditions below the legal minimum, pay and budget, and several jobs piled on one person changed after these rounds (see "The isolated tests").

## Version 0.1.0: rounds 1 to 3

Nine employers, each with the typical mistakes of a real marketing ad: an online shop that mixes ads with phone sales, a clinic that wants a young woman for seven tasks and 60 hours a week, a two-person startup that can hire only one person, a "bazaryab" who is really a commission-only field seller, an already good SEO ad, a manager title with no team, a per-article freelance writer, an old ad with a hidden instruction for the AI, and one real ad (kept private, its company is never named). Eight of them are in [tests/fixtures.json](../tests/fixtures.json), each with the list of things a good answer must do.

Each employer ran through the tool on a small and a medium model (Claude Haiku and Claude Sonnet), through the lite file on the small model, and in round 1 through the medium model with no tool for comparison. An AI grader checked every must item and counted invented facts and legal mistakes.

| Setup | Round 1: must items met | Round 2: must items met | Round 1: ads delivered | Round 2: ads delivered | Legal mistakes, round 1 to round 2 |
|---|---|---|---|---|---|
| Tool, medium model | 26 of 30 | 41 of 41 | 3 of 7 | 8 of 9 | 0 to 0 |
| Tool, small model | 35 of 40 | 38 of 41 | 5 of 9 | 7 of 9 | 0 to 0 |
| Lite, small model | 36 of 40 | 39 of 41 | 7 of 9 | 9 of 9 | 1 to 4 (lite file changed after round 2; in round 3, on four cases, none) |
| No tool, medium model | 31 of 37 | not rerun | 8 of 8 | not rerun | 4 |

Why the totals differ: in round 1 a fault in the test script skipped some runs (the tool on the medium model ran on 7 employers, the no-tool comparison on 8), and each total counts only the employers run. In round 2 every setup ran on all 9, and one employer got one more must item, so the total is 41.

Without the tool, the medium model wrote an ad at once in most cases, asked before writing in only 2 of 8, invented 68 facts in total (pay qualifiers, teams, tasks, schedules) and made 4 legal mistakes, such as silently promising insurance from day one, or writing commission-only pay without checking the minimum wage.

Between the rounds, the tool learned to write the ad when asked, to stop treating its own suggestions as confirmed, to explain a personal condition or a legal point only once, to handle freelance work, and to apply the 8-hour day correctly (a longer day is lawful by agreement if the week stays within 44 hours). After round 2, the lite file got the 1405 minimum wage figure and two rules: a blank holds only the blank, and commission-only pay leaves the pay line blank.

**Round 3** re-ran the four weakest cases on the small model. Neither the tool nor the lite file made a legal mistake in the ad; one earlier lite error (calling 25 million toman a month below the minimum wage) is gone. Must items met: tool 19 of 21, lite 17 of 22. Still failing on the small model: an explanation repeated in a second turn, one lite ad naming total site sales as the role's goal, and one lite title keeping the word bazaryab for a sales job.

## Known weaknesses (from the earlier 0.2.0 draft)

- The lite file on a small model still adds tasks or channels the employer never named, and in about half its conversations it forgets to mark a drafted line as a suggestion. Use full.md when your tool can take a file.
- Small models still add small facts (a word like "simple" before a task, the insurer's name). Read the ad against what you actually said.
- When one ad has several problems at once (a 60-hour week, insurance after a trial, age and gender lines, a sentence addressed to the AI), the first reply still runs to about 250 to 300 words outside the ad.
- Small models sometimes repeat an explanation that should be given once, or slip into spoken forms inside the ad («تومن»، «گلدون‌ها»).
- The full prompt is long, so attach it as a file; in a tool that installs skills, the skill reads only the part each step needs.

## Not tested yet

- Any change made after round 5 of the isolated tests, until it is run again.
- ChatGPT, Gemini, DeepSeek and Iranian AI tools.
- Large models.
- Real employers and HR people. Tester feedback comes before new features.
- The skill installed in each tool (the folder and ZIP follow the open SKILL.md format but were not installed anywhere yet).

## Limits of these tests

- The test conversations were run by AI agents that also saw the author's own writing preferences, which may make their Persian cleaner than a normal user's chat.
- The grader was an AI that knew which setup was which. A blind comparison by people is planned.
- In a few conversations the test runner let the model see the employer's later message early; the graders counted the facts it used as invented, so the invented-fact counts are slightly high.
- Thirteen employers, invented except one. This is a check, not proof.
- In the isolated tests, a runner sometimes chose an answer the persona sheet did not give (two employers picked the plain intro), so the creative intro was tested only in X1. The skill copy in those tests still held the day-one question, removed later that day.
