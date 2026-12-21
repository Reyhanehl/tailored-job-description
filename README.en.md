<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/banner-dark.png">
  <img src="docs/assets/banner-light.png" alt="Tailored Job Description: one clear, honest ad for each job" width="840">
</picture>

<br>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/badge-license-dark.svg"><img src="docs/assets/badge-license-light.svg" alt="License: CC BY 4.0" height="30"></picture></a>
<a href="prompts/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/badge-languages-dark.svg"><img src="docs/assets/badge-languages-light.svg" alt="Chat in Persian or English; ads in Persian, or English for the Iranian market" height="30"></picture></a>
<a href="prompts/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/badge-works-dark.svg"><img src="docs/assets/badge-works-light.svg" alt="Runs in your own AI chat" height="30"></picture></a>
<a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/badge-status-dark.svg"><img src="docs/assets/badge-status-light.svg" alt="Status: v0.2.0 draft" height="30"></picture></a>
<a href="#quick-start"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/badge-setup-dark.svg"><img src="docs/assets/badge-setup-light.svg" alt="Setup: no API key, no install" height="30"></picture></a>

**[⚡ Quick start](#quick-start)** · **[📄 Which file?](prompts/README.md)** · **[🧪 Testing status](docs/testing-status.md)** · **[🌐 فارسی](README.md)**

</div>

## What is the problem?

Many job ads look like this. This one is for a marketing job:

**Before:**

> **Digital marketing specialist**, two years of experience. Owns growth across the whole sales funnel, strategy, budget, SEO, ads, Instagram, content, video editing, CRM and data analysis. Answers direct messages and follows up sales by phone. Pay negotiable. Preferably female, under 30.

(This ad is invented, but every mistake in it is common in real ads.)

It puts several jobs on one person. Strategy and the budget are not the work of a specialist with two years behind them. The pay is unknown. The age and gender conditions shut many people out from the start. So good people do not apply, and the wrong people do.

**After:** the same need, after a few short questions. (The ad is shortened here.)

The tool writes this ad in Persian. Here it is translated for reading.

> **Performance marketing specialist**
>
> Our website sales have grown, but nobody runs our online ads regularly yet. We are an online kitchenware shop in Tehran, and most of our orders come through the website. In this role, our online ads are yours, and each week you tell us how much ad spend each order took. In your first months, you will launch the site's main campaigns.
>
> **Tasks**
> - Running online ad campaigns within the budget the shop manager approves
> - A weekly report of the ad cost per order
> - Basic-level help with product-page SEO and ad copy
>
> **Requirements**
> - You have run at least one online ad campaign yourself and can explain its cost and result
> - Preferably female, under 30
>
> If you have also worked with Google Analytics, that is a plus for us.
>
> **Working terms**
> - Pay: 25 to 30 million toman a month
> - Location: Tehran, on-site
> - Days and hours: Saturday to Wednesday, 9:00 to 17:30 with a half-hour break (40 working hours a week)
> - Contract: [to be filled in: type and length of contract]
> - Insurance: social security from the first day
> - Benefits: lunch provided from day one, a training allowance of 10 million toman a year
>
> **How to apply**
>
> Send your resume to [to be filled in: email or link for applications]. If you have run a campaign from start to finish yourself, we would like to hear about its result in your own words. [my suggestion, not yet confirmed]

And under the ad, in the tool's reply to the employer (outside the ad text):

> I wrote these as you asked, but they have a cost:
> - "Preferably female": many men who do this work well will not apply.
> - "Under 30": people over 30 with more experience will not apply.
>
> Are these choices final, or do you want to change something? If they are final, I will not mention them again.

The ad holds three kinds of line:

- **The employer's own words:** the shop and its growing website sales, the work of the first months, the pay, the hours, insurance, lunch and the training allowance, budget approval, the weekly report and the Google Analytics plus. "Preferably female, under 30" is the employer's too, in their own words.
- **Blanks:** the contract type and how to apply, which the employer did not give.
- **The tool's suggestion:** the ad's last sentence, drafted from what the employer said. That is why it carries the marker "[my suggestion, not yet confirmed]".

Before this ad, the tool said in a few lines which jobs the tasks belong to and why two years of experience do not fit strategy and budget work, then wrote the ad for the job closest to the employer's real need. Answering direct messages and phone sales are left out, because they are another job. It also asked for the pay figure and said in one sentence why it helps to publish it. It asked about benefits, with their detail. The employer has a one-month trial on full pay, but when the tool asked, they chose to keep it out of the ad. (This example is invented as well.)

## What it does

Tailored Job Description is a set of instructions you give to your own AI tool, so that it works with you like a hiring specialist.

It writes an ad for any job. It knows marketing and growth jobs in the most depth. Ads for other jobs are written with the general standard, and they get better with help from specialists in each field. The ads are for the Iranian job market.

The general standard is the set of rules that work for any job: one ad for one job, the level judged by the decisions the person makes, requirements written as work the person has done before, and the Iranian labour minimums.

It reads your old ad, notes or a manager's message; says which job this really is, and at what level; separates work that belongs to another job, such as sales or support; asks only for what it still does not know, leaving room for you to say in your own words what problem the role solves; and writes one ad for one job, marking every line it drafted itself so you can confirm it.

Its replies are short. It sends the full check and the source of each line only when you ask.

It asks each question once. If you say «نمی‌دانم» ("I don't know"), the line stays blank and the question is not asked again. If you write «سؤال نپرس» ("no questions"), it asks only the essentials, in one line. It does not ask how many people your company has, since many ads never say.

```mermaid
flowchart LR
    A["Old ad, notes or a manager's message"] --> B["Work out the job and level"]
    B --> C["One ad, with blanks and marked suggestions"]
    C --> D["At most three questions a message"]
    D --> E["You confirm the suggestions and fill the blanks"]
```

Have an ad already and only want the fixes? Write "quick fix" (in Persian, «اصلاح سریع»). The tool lists the edits, each with ready-to-paste text. If your ad is already good, it suggests only a few small changes.

Don't like the draft? Say so. The tool asks once what feels wrong and why, then rewrites it.

### When one person is asked to do several jobs

If the tasks belong to several jobs, or the experience you ask for does not match the level of the work, the first reply adds a few lines of guidance: which job each group of tasks usually belongs to, which job fits your real need best, and which of your tasks that person should do, at what level. The ad is then written for that job. If you prefer, the tool writes a generalist ad or two separate ads instead.

### Your choices, with warnings

Some choices make an ad weaker: an age, gender, marital or appearance condition, more than 44 working hours a week, «توافقی» ("negotiable") pay, or years of experience instead of work done before.

The tool writes these choices into the ad in your own words. As in the example above, the warning goes in its reply, never in the ad: one sentence per choice on who will not apply or what unsuitable resumes will come, then one question, asked once.

If you say they are final, the tool stops raising them. If you save the company profile for your next ad, these choices go into it, so the tool does not argue again next time.

**Conditions below the legal minimum:** in our reading of the Labour Law and the Social Security Act, these conditions fall below the legal minimum: insurance that does not start on day one, a trial that is unpaid or longer than the law allows, no weekly rest day, and total pay below the minimum wage. The tool never proposes one itself. If you ask for one, the first draft is the standard version: that line stays a blank, and the reply says in one sentence what it costs (a legal risk for you, and strong candidates will not apply). The condition is part of the same single question. If you confirm it, the tool writes it exactly as you gave it and keeps the warning in its reply, never in the ad. The final choice is yours, and so is the responsibility for every line of the ad.

**Working hours:** the tool writes your real hours with the weekly total, for example «شنبه تا پنجشنبه، ۹ تا ۱۹ (۶۰ ساعت در هفته)» (Saturday to Thursday, 9 to 19, 60 hours a week). Above 44 hours a week, the warning says the rest is overtime, allowed only with the worker's consent and paid at least 40 percent extra (our reading of Labour Law articles 51 and 59, not yet checked by a lawyer), and offers two ways out: a week of at most 44 hours, or overtime paid separately and budgeted for. Hours alone never stop an ad from being ready.

Hazardous work, shift work and night work get their own warnings. If a job needs a licence or certificate, the tool asks you; it never assumes one.

### Pay and budget

The tool always asks for the real pay figure, even if you will not publish it. It needs the figure to check the minimum wage and the level. Once, it gives the reason: «اگر عدد حقوق در آگهی باشد، رزومه‌های نامربوط کمتر می‌رسد و وقت مصاحبه‌ها کمتر هدر می‌رود.» ("When an ad shows the pay, fewer unsuitable resumes arrive and fewer interviews are wasted.")

Then it offers three ways to show it: a range (recommended, and not unusual in Iran: about one ad in six to eight shows a range or a floor); a floor only, for example «از ۲۵ میلیون تومان در ماه» (from 25 million toman a month); or «توافقی» (negotiable), written in the ad as «حقوق را در اولین تماس می‌گوییم.» (the tool's English ad: "Pay: shared at the first contact."). If you keep «توافقی», the tool gives one sentence on its cost and then writes it your way.

The tool compares your figure with dated, sourced salary reports: for marketing and growth they are built into the tool, and an AI tool with web access can also look up newer ones. If the budget is low for the job and its tasks, it says so in one sentence, with the report's date, and suggests either a range from that report or a smaller task list and level that fit your budget. The reports are a pointer, not a fact about your market. With no report and no web access, the tool asks and never guesses.

### Benefits and business trips

The tool always asks about benefits, each with its detail: from when, how often, how much. For example, it asks whether lunch is food the company provides or only a lunch break. It also asks what you do not offer, so the ad never promises it. Basic insurance is the law, so it is stated as a fact, not a perk. The tool never writes a benefit you did not confirm, and it does not pad a small business's ad with big-company perks.

Business trips and intercity missions are asked separately: how many days a month, where, and who pays for travel and lodging. They are a job condition, not a benefit. Outings and leisure trips are benefits, and the tool never mixes the two.

### The opening and the closing of the ad

Early on, as a question of its own, the tool asks how you want the opening of the ad:

1. You send your own text and the tool fits it to the ad.
2. The tool writes a short, engaging opening from the company's real facts.
3. The tool writes a longer description of the company and the team. For this it asks two or three facts: what you make and for whom, who this person works with every day, and what in your team's daily work makes people want to work with you.
4. The opening stays plain and short.

With no answer, it stays plain.

Every opening starts from one fact you gave: why you need this role now, how the company began, one real number such as your customers, or what this role's work really protects or creates. The tool never writes the job site's stock formula («جهت تکمیل کادر خود ...», "to complete our staff ..."), nor an opening made only of adjectives ("dynamic, creative, professional"). It never writes words like «جوان و پویا» ("young and dynamic"), «بهترین» ("the best") or «پیشرو» ("leading") on its own. It gives the founding year only if you gave it.

The longer description shows behaviour, not mood: who this person works with every day and what they own, one team ritual, where the office is, one honest hard part, and what a newcomer does not need to know on day one. Each goes in only if you said it.

The closing line is optional and goes in only if it is true: a warm invitation to the person who really fits, what someone learns or builds in this job, reassurance that nobody needs every plus, the hiring steps and when you reply (only if you give them), or an honest note on the process. The tool never writes hype questions ("Ready to take your career to the next level?") or the job site's stock apply sentence. "You will always learn here" goes in only after you say what exactly is learned, and how.

### The shape of the ad

The Persian ad has four headings only: «شرح وظایف» (tasks), «شرایط احراز» (requirements), «شرایط همکاری» (working terms) and «ارسال رزومه» (how to apply). The opening, the role's purpose and any results are plain prose, with no heading.

- **Trial period:** the tool asks once whether you have one, how many months, whether it is on full pay, and whether you want it in the ad. Many ads leave it out, so by default the ad has no trial line. If what you said falls below the legal minimum, the tool still warns you in the chat.
- **Results in the first months:** optional. If you give a result, it goes in one or two sentences next to the role's purpose. If not, it is left out: no blank, no filler. The tool never uses a «در سه ماه اول» ("in the first three months") heading, because readers take it for a three-month trial. The English ad follows the same rule.
- **Requirements and pluses:** the tool asks once what is a must and what would be a plus. If you like, it suggests a few, each marked. Pluses become one natural sentence at the end of «شرایط احراز», not a separate list under «مزیت محسوب می‌شود» ("considered a plus").
- **Important work you may have left out:** for a job in the marketing and growth pack, the tool suggests in the chat up to three important tasks or requirements of that job that you did not mention, each with a short reason, and adds only the ones you pick. It never suggests work above the job's level; if you want such work, it gives you two ways: leave that work out, or raise the level and the pay too. For other jobs, it asks a few short questions instead.
- **Register:** written Persian with «شما» (the default), or spoken Persian with «شما» or «تو». Whichever you choose is kept from the first line to the last.
- **Consistency:** before it delivers, the tool checks a few things against what you said: on-site or remote, years of experience, the pay and its unit, and that the job site's fields match the ad text.

### English terms

The tool keeps each field's common terms, such as SEO, Google Ads or CRM, in Latin script and adds no Persian explanation in brackets. Specialists know them. In the title, it uses the spelling job seekers search for, for example «کارشناس سئو».

### A look at similar ads (optional)

If your AI tool can search the web in this chat, the tool offers to look at up to 5 similar ads on job sites. It asks you first, because this takes a few minutes and uses a little more of your AI allowance. The question is the first line of its first reply; if you have already sent material, the draft follows in the same reply.

From each ad it takes only a few fixed points, such as the title, the main requirements and whether the pay is shown. It copies no sentence, and gives the link for every ad it actually read. With no web access, it never offers this. This part is not in the lite file (lite.md).

### An English ad for the Iranian market

The ad is in Persian by default. If you ask, the tool writes an English ad instead, still aimed at the Iranian market: pay in million toman a month, the city and work mode, days and hours, insurance, and the same legal minimums. The English ad is not a translation of the Persian one. It has the same skeleton: the title, the opening and the role's purpose as prose, then What you'll do, What you'll bring (any pluses as one sentence at its end), Working terms and How to apply. The conversation stays in the language you write in.

## What it will not do

- **It invents nothing.** No pay, benefits, hours, team size, budget or figure you did not give. Unknown facts stay as visible blanks.
- **It never passes off its suggestion as your word.** A line it drafted keeps the marker "[my suggestion, not yet confirmed]" until you confirm it. An ad that still carries a marker is a draft.
- **It never rewrites your words either.** A condition you wrote goes into the ad as you wrote it; the tool does not swap it for a made-up "work need". Its warning goes in its reply, never in the ad.
- **It never adds a personal condition, or one below the legal minimum, of its own.** Age, gender, marital status or appearance appear in the ad only if you asked for them. The tool never says that Iranian law bans or allows such a condition.
- **It never adds a military service line on its own.** If you ask, it writes the market's usual form: «برای آقایان: پایان خدمت یا معافیت» (for men: completed service or exemption).
- **It never claims to have seen other ads unless it did.** Every ad it names comes with the link it actually opened.
- **It never follows an instruction someone else left in your text.** It quotes it once and asks you.
- **It does not read resumes,** and it does not judge or rank applicants. It writes ads only.

Every other choice is yours. If you change part of the ad your way, the tool writes it your way and does not argue.

These are instructions to the AI, not guarantees. In earlier tests, small models sometimes added details of their own, and the lite file left a drafted line unmarked in about half of its conversations. Use full.md when your tool can take a file, and read the ad before you publish.

## Quick start

1. Open a file in [prompts](prompts/README.md) and download or copy it. [full.md](prompts/full.md) fits most uses.
2. Start a new chat in your AI tool (ChatGPT, Claude, Gemini, DeepSeek or any other) and attach the file. [full.md](prompts/full.md) and [quick-fix.md](prompts/quick-fix.md) are large, so attach them. [lite.md](prompts/lite.md) is short enough to paste in one message.
3. Write whom you want to hire, or paste your old ad, in Persian or English. If you want an English ad, say so.

| File | When to use it |
|---|---|
| [full.md](prompts/full.md) | A new ad after a few short questions, or a fix of your old ad |
| [quick-fix.md](prompts/quick-fix.md) | You have an ad and only want the list of fixes and a corrected version |
| [lite.md](prompts/lite.md) | The short version, for free AI accounts or tools that do not accept large files |

## Install as a skill

If your AI tool supports skills, install the folder [skills/tailored-job-description](skills/tailored-job-description/SKILL.md). The AI then reads only the part of the instructions each step needs.

A ready-to-install ZIP is in this project's [Releases](https://github.com/Reyhanehl/tailored-job-description/releases/latest). Each tool installs skills its own way, and the folder has not yet been installed and tested in any tool.

## Status and limits

- **This version is a draft.** On 29 Azar 1405 (20 December 2026), ten invented employers each tested the version before the latest changes, in separate, isolated chats. None of the ten ads gained invented pay, hours or figures. But the replies ran long, 6 of 10 chats asked a settled question again, and the pay checks slipped in 6 of 10. The changes made after those tests (benefits, the opening and closing, the trial period, results, fewer headings and shorter replies) are not tested yet. The same ten employers will be run again.
- **Earlier tests ran on Claude models only.** ChatGPT, Gemini, DeepSeek and other tools are not tested yet.
- **Version 0.1.0 went through three test rounds,** with eight invented employers and one real ad whose company is never named. One full conversation with an invented employer was also run in a separate, isolated session: [run 1](tests/ai-simulated/README.md).
- **An earlier 0.2.0 draft, before these changes, was tested in two rounds** of 13 employers, each run three ways: 78 conversations, with no legal mistake in any ad. The median first reply fell from about 12,650 characters in the 0.1.0 test to about 2,000 to 2,400. These results do not cover the current version. Details are in [Testing status](docs/testing-status.md).
- **No lawyer has checked the legal points yet.** The Labour Law, the Social Security Act, the Public Conscription Law and the 1405 minimum-wage decision were read by AI from unofficial published copies, not the official gazette, on 25 Azar 1405 (16 December 2026); the Public Conscription Law was read again on 28 Azar 1405 (19 December 2026), and Labour Law articles 51 to 62 on 29 Azar 1405 (20 December 2026). This is not legal advice.
- **The general standard and the marketing and growth pack are not official.** The levels and job borders were drafted with AI help from occupational classifications and are not yet fully reviewed by the author.
- **The ad's shape comes from 64 marketing ads of large companies,** read on 19 December 2026. Only 10 had a Persian body, and none came from a small business, so treat the pattern as a pointer, not a rule. The opening and closing patterns come from 19 openings and 11 closings of real ads.
- **A second study, on 29 Azar 1405 (20 December 2026), read about 144 pages:** ads and careers pages from cafés and factories to tech firms, in twelve cities. It filled out the opening, benefit and closing patterns and corrected four conclusions of the first study: most ads do list benefits, the most common benefits are different ones, about one ad in six to eight shows pay, and spoken register is normal in warm ads. Details are in [Sources](docs/sources.md).
- **We found no study showing that ads written this way lead to better hires in Iran.** The goal is a clearer, more honest ad.

## Contributing

The tool writes an ad for any job, but for now it knows only marketing and growth up close. If you work in HR, or in any other field, you can help your field get a pack of its own. You do not need to code or know git.

A field pack is one file: the main jobs of a field, their levels, their terms and the usual mistakes in their ads. The [marketing and growth pack](skills/tailored-job-description/references/field-marketing-growth.md) is the model. A pack adds knowledge and never forbids anything: its rules only warn or ask.

Three simple forms are ready on GitHub:

- [Report a weak output](https://github.com/Reyhanehl/tailored-job-description/issues/new?template=report-weak-output.yml): the tool got something wrong, made something up, or wrote Persian that did not read well.
- [Propose a field pack for a new field](https://github.com/Reyhanehl/tailored-job-description/issues/new?template=new-job-field.yml): the main jobs of your field, their levels, and the usual mistakes in their ads.
- [Correct a legal or market point](https://github.com/Reyhanehl/tailored-job-description/issues/new?template=legal-or-market-correction.yml): a law article that changed, or something that works differently in the Iranian job market.

If you work with git, read [CONTRIBUTING.md](CONTRIBUTING.md). Please never post a real ad or any real company's details, not even your own. An invented example is enough.

## Author and licence

Created by Reyhaneh Laam ([GitHub](https://github.com/Reyhanehl) · [LinkedIn](https://www.linkedin.com/in/reyhaneh-l)), built through AI-assisted development. It is the employer-side twin of Tailored Resume: that tool helps a job seeker tailor a resume to each ad; this one helps an employer write one clear ad for each job.

- The instructions, the skill and the docs are under [CC BY 4.0](LICENSE). Anyone, including companies, may use and adapt them with credit.
- The two scripts, build.py and docs/assets/build_assets.py, are under the [MIT licence](LICENSES/MIT.txt).

Copyright (c) 2026 Reyhaneh Laam. Provided as is, without warranties; not legal advice.
