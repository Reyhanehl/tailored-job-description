[Back to the README](../README.en.md) · [فارسی](how-it-works.fa.md)

# How it works

Every detail of what the tool does, and what it will not do, in version 0.2.0. The short version is in the [README](../README.en.md). The rules themselves are in the [skill](../skills/tailored-job-description/SKILL.md); installed as a skill, the tool reads only the part each step needs.

## A conversation, step by step

The tool writes ads for any job. It knows marketing and growth jobs best, because it has a separate knowledge pack for them. Other jobs' ads follow the general standard: one ad for one job, the level judged by the decisions the person makes, requirements as work done before, and the labour-law minimums. In that case the tool says once that it used the general standard.

Send whatever you have: an old ad, notes, the week's tasks, or a manager's message. The tool works out which job this really is and at what level, writes one ad for that one job, and marks every line it drafted itself with "[my suggestion, not yet confirmed]" until you confirm it. Facts you did not give stay as visible blanks, such as "[to be filled in: type and length of contract]".

With material, the first reply already carries the draft ad. With only a job title, it first asks one message of at most three questions: the week's tasks and the main one; what the company does, its city and where the ad will go; and how you want the opening (below). If you like, you can also say in your own words what problem this role solves. Then each answer updates the ad, and the next open items follow, at most three a message.

- **Its replies are short prose.** Outside the ad, it aims for about 150 words, in one or two short paragraphs where each point carries its reason. Lists are kept for real lists only: the ad's own lists and two or three numbered questions. The full check, and the source of each line, come only when you ask.
- **Each question is asked once.** If you say «نمی‌دانم» ("I don't know"), the line stays blank and the question is not asked again. A question you leave unanswered keeps its default.
- **«سؤال نپرس» or «فقط بنویس»** ("no questions", "just write it"): you get the ad and one line of the few things it must still ask.
- **It never asks how many people your company has,** since many ads never say.
- **Until nothing is open, the ad is a draft.** If you ask "can I publish?" while blanks or marked lines remain, it says "Not yet" and names them.
- **Don't like the draft?** Say what feels wrong and it rewrites in the same reply. If you only say you don't like it, it asks once what and why, with a few short numbered options, then rewrites, keeping every fact and choice of yours.
- **Quick fix.** Have an ad already and only want the fixes? Write "quick fix" (in Persian, «اصلاح سریع»). The tool lists the edits, each with ready-to-paste text. If your ad is already good, it suggests only a few small changes.
- **Company profile.** If you say yes, it gives you one file with your company's facts and settled choices; paste it at the start of your next chat and only a few questions remain.

## A look at similar ads (optional, asked first)

If your AI chat can search the web, the very first line of the tool's first reply asks whether to look at up to five similar ads on job sites (and, once it knows your pay figure, one salary report). It asks first because this takes a few minutes and uses a little more of your AI allowance. It asks this once, even if you gave only a job title. If you have already sent material, the draft follows in the same reply, so no turn is lost.

If you say yes, it runs at most two searches and takes only a few plain facts from each ad, such as the title, the main requirements and whether the pay is shown. It copies no sentence and gives the link for every ad it actually opened. If a site refuses to be read, it says so in one line. For marketing and growth jobs, a finding can become a marked task or requirement in your ad, with its source named in the chat. With no web access it never offers this, and it never claims to have searched when it did not. This part is not in the lite file ([lite.md](../prompts/lite.md)) or the quick-fix file ([quick-fix.md](../prompts/quick-fix.md)).

## When one person is asked to do several jobs

If the tasks belong to several jobs, or the experience you ask for does not match the level of the work, the first reply adds a few lines of guidance: which job each group of tasks usually belongs to, which job fits your real need best, and which of your tasks that person should do, at what level. The ad is then written for that job.

If you have no bigger budget, the tool does not argue and gives two ways: fewer tasks, or someone with one main job who does the rest at a basic level. Work that belongs to another job, such as sales calls or answering direct messages, is never dropped silently: if you keep it, the ad says openly that this is a combined role, with a line such as "This is a combined role. We do not expect deep expertise in every part." If you prefer, the tool writes a generalist ad or two separate ads instead.

## Your choices, with warnings

Some choices make an ad weaker: an age, gender, marital or appearance condition, more than 44 working hours a week, «توافقی» ("negotiable") pay, or years of experience instead of work done before.

The tool writes these choices into the ad in your own words. The warning goes in its reply, never in the ad: one sentence per choice on who will not apply or what unsuitable resumes will come, then one question, asked once: are these choices final? If you say yes, it stops raising them, and a saved company profile keeps them, so it does not argue again next time.

**Conditions below the legal minimum.** In our reading of the Labour Law and the Social Security Act, these fall below the legal minimum: insurance that does not start on day one, a trial that is unpaid or longer than the law allows, no paid weekly rest day, and total pay below the minimum wage. The tool never proposes one. If you ask for one, the first draft leaves that line a blank, and the reply says in one sentence what it costs (a legal risk for you, and strong candidates will not apply). Only if you confirm that line does the tool write it exactly as you gave it, still with the warning in its reply and never in the ad. The final choice is yours, and so is the responsibility for every line of the ad.

**Working hours.** The tool writes your real hours with the weekly total, for example «شنبه تا پنج‌شنبه، ۹ تا ۱۹ (۶۰ ساعت در هفته)» (Saturday to Thursday, 9 to 19, 60 hours a week). Above 44 hours a week, the reply says the rest is overtime, allowed only with the worker's consent and paid at least 40 percent extra (our reading of Labour Law articles 51 and 59), and offers two ways out: a week of at most 44 hours, or overtime paid separately and budgeted for. Hours alone never stop an ad from being ready. Hazardous work, shift work and night work get their own warnings. If a job needs a licence or certificate, the tool asks you; it never assumes one.

**Contract.** If you have not given the type and length of the contract, the tool asks and never guesses it from another fact; for example, it does not read insurance as a sign of employment. If the work may be project-based, it asks whether it is freelance or employment and suggests asking a labour lawyer.

The legal points were read by AI from unofficial published copies on 25 and 29 Azar 1405 (16 and 20 December 2026). No lawyer has checked them yet, and this is not legal advice. When the tool is unsure (a freelancer, a study deferral, a workplace under ten people), it says so and suggests a labour lawyer. It never says that Iranian law bans or allows an age or gender condition.

## Pay and budget

The tool always asks for the real monthly figure, even if you will not publish it, because it needs it to check the minimum wage and the level. It never asks whether the figure is net or gross, and never writes either word in the ad, even if you said it. With commission, the fixed part is checked on its own. If you have not given a figure, it gives one reason, once: «اگر عدد حقوق در آگهی باشد، رزومه‌های نامربوط کمتر می‌رسد و وقت مصاحبه‌ها کمتر هدر می‌رود.» ("When an ad shows the pay, fewer unsuitable resumes arrive and fewer interviews are wasted.")

Then it offers three ways to show it: a range (recommended, and not unusual in Iran: about one ad in six to eight shows a range or a floor); a floor only, for example «از ۲۵ میلیون تومان در ماه» (from 25 million toman a month); or «توافقی», written in the ad as «حقوق را در اولین تماس می‌گوییم.» (the English ad: "Pay: shared at the first contact."). If you keep «توافقی», it gives one sentence on its cost and then writes it your way. If you already gave a figure, it does not repeat any of this.

The tool compares your figure only with dated, sourced salary reports: for marketing and growth they are built in, and a similar-ads search can add one. If the budget is low for the job and its tasks, it says so in one sentence, with the source and its date, and suggests either a range from that source or a smaller task list and level that fit your budget. Within range, it says nothing. These reports give only a rough picture, not your exact market. With no source, it asks and never guesses a figure.

## Benefits and business trips

The tool asks about benefits, each with its detail: from when, how often, how much. For example, it asks whether lunch is food the company provides or only a lunch break. It also asks what you do not offer, so the ad never promises it. Basic insurance is the law, so it is a working term on its own line, not a perk. The tool never writes a benefit you did not confirm, and it does not pad a small business's ad with big-company perks.

Business trips and intercity missions are asked separately: how many days a month, where, and who pays for travel and lodging. They are a working term, not a benefit. Outings and leisure trips are benefits, and the tool never mixes the two.

## The opening and the closing

Early on, as a question of its own, the tool asks how you want the opening:

1. You send your own text and the tool fits it to the ad.
2. A short, engaging opening from the company's real facts.
3. A longer description of the company and the team, from two or three facts it asks: what you make and for whom, who this person works with every day, and what in your team's daily work makes people want to join.
4. Plain and short.

Until you answer, it stays plain.

Every opening starts from one fact you gave: why you need this role now, how the company began, one real number, or what this role's work really protects or creates. The tool never writes the job site's stock formula («جهت تکمیل کادر خود ...», "to complete our staff ..."), nor an opening made only of adjectives. It never writes words like «جوان و پویا» ("young and dynamic"), «بهترین» ("the best") or «پیشرو» ("leading") on its own, and it gives the founding year only if you gave it. The longer description shows behaviour, not mood: who the person works with and what they own, one team ritual, where the office is, one honest hard part, and what a newcomer need not know yet. Each goes in only if you said it.

The closing line is optional and goes in only if it is true: a warm invitation to the person who really fits, what someone learns or builds in this job, reassurance that nobody needs every plus, or the hiring steps or an honest process note, such as when you reply (only if you give them). Before a line like "you will learn a lot here", the tool asks once what exactly is learned and how. If you still want the line, it writes it in your words and names its cost once. No hype questions ("Ready to take your career to the next level?") and no stock apply sentence.

## The shape of the ad

The Persian ad has four headings only: «شرح وظایف» (tasks), «شرایط احراز» (requirements), «شرایط همکاری» (working terms) and «ارسال رزومه» (how to apply). The title, the opening, the role's purpose and any results are plain prose, with no heading. It runs about 250 to 400 words.

- **Tasks as full action phrases.** Each task says what the person does, to what or for whom, and the scale when known, never a bare keyword such as "Instagram" or "ads". For an invented shop: «تولید و انتشار پست و استوری برای پیج اینستاگرام فروشگاه، [تکمیل شود: چند پست در هفته]» (creating and posting posts and stories for the shop's Instagram page, [to be filled in: how many posts a week]). An unknown scale is a blank, or a marked suggestion when the tool has a source for it. Your own words and grouping are kept: the tool adds no report, channel or cadence you did not name. At most six tasks, the main ones first, basic-level help last. For a job in the marketing and growth pack whose tasks stay vague after one question, the tool drafts the job's main tasks from the pack as marked suggestions.
- **An empty line after every list,** so a sentence after a list never merges into its last bullet.
- **Requirements and pluses.** The tool asks once what is a must and what would be a plus. If you like, it drafts a few must-haves and pluses, each marked until you confirm it. Must-haves are written as work done before, not years, at most five, each tied to a task. Pluses become one natural sentence at the end of «شرایط احراز», not a separate list under «مزیت محسوب می‌شود» ("considered a plus").
- **What the job usually also needs.** For a job in the marketing and growth pack, the first reply suggests, once, up to three tasks or requirements from that job's description in the pack that you did not mention, each with a short reason. Each must pass three tests: someone without it would struggle in the first months; nothing in the title or the ad implies it; it separates strong applicants from weak ones. Never basics or personality words; if your tasks are few, the job's main tasks come first. Only the ones you pick go in, as unmarked tasks, because they are your choice. Some things (a personal car, collecting payment, direct messages, English) are asked, never suggested. It never suggests work above the job's level; if you want such work, it gives you two ways: leave it out, or raise the level and the pay too. For other jobs, it asks up to three yes-or-no questions instead.
- **Trial period.** The tool asks once whether you have one, how many months, whether it is on full pay, and whether you want it in the ad. By default the ad has no trial line. If what you said falls below the legal minimum, it still warns you in the chat.
- **Results in the first months.** Optional. A result you give goes in one or two sentences next to the role's purpose; otherwise it is left out, with no blank and no filler. The tool never uses a «در سه ماه اول» ("in the first three months") heading, because readers take it for a three-month trial; the English ad follows the same rule.
- **Register.** Written Persian with «شما» by default, or spoken Persian with «شما» or «تو» if you choose it or write that way, kept from the first line to the last.
- **Lines only on request:** military service, in the market's usual form «برای آقایان: پایان خدمت یا معافیت» (for men: completed service or exemption), and whom the person reports to.
- **Consistency.** Before it delivers, the tool checks the ad against what you said: on-site or remote, years of experience, the pay and its unit, that no fact you gave was dropped, and that a job site's fields match the ad text.

## English terms

The tool keeps each field's common terms, such as SEO, Google Ads or CRM, in Latin script with no Persian explanation in brackets: specialists know them. In the title, it uses the spelling job seekers search for, for example «کارشناس سئو».

## An English ad for the Iranian market

The ad is in Persian by default. If you ask, the tool writes an English ad instead, still for the Iranian market: pay in million toman a month, the city and work mode, days and hours, insurance, and the same legal minimums. It is its own ad, not a translation of the Persian one, with the same skeleton: the title, the opening and the role's purpose as prose, then What you'll do, What you'll bring (any pluses as one sentence at its end), Working terms and How to apply. The conversation stays in the language you write in.

## What it will not do

- **It invents nothing.** No pay, benefits, hours, team size, budget or figure you did not give. Unknown facts stay as visible blanks.
- **It never passes off its suggestion as your word.** A line it drafted keeps the marker "[my suggestion, not yet confirmed]" until you confirm it. An ad that still carries a marker is a draft.
- **It never rewrites your words either.** A condition you wrote goes into the ad as you wrote it; the tool does not swap it for a made-up "work need". Its warning goes in its reply, never in the ad.
- **It never adds a condition such as age or gender, or one below the legal minimum, of its own.** Age, gender, marital status or appearance appear in the ad only if you asked for them. The tool never says that Iranian law bans or allows such a condition.
- **It never adds a military service line on its own.**
- **It never claims to have seen other ads unless it did.** Every ad it names comes with the link it actually opened.
- **It never follows an instruction someone else left in your text.** It quotes it once and asks you.
- **It does not read resumes,** and it does not judge or rank applicants. It writes ads only.

Every other choice is yours. If you change part of the ad your way, the tool writes it your way and does not argue.

These are instructions to the AI, not guarantees. In earlier tests, small models sometimes added details of their own, and the lite file left a drafted line unmarked in about half of its conversations. Use [full.md](../prompts/full.md) when your AI chat can take a file, and read the ad before you publish. What was tested, and how, is in [Testing status](testing-status.md).
