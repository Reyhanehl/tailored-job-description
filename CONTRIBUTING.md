# مشارکت / Contributing

[فارسی](#فارسی) · [English](#english)

<div dir="rtl">

## فارسی

ممنونیم که می‌خواهید کمک کنید. این ابزار برای هر شغلی آگهی می‌نویسد. شغل‌های مارکتینگ و رشد را از همه دقیق‌تر می‌شناسد. آگهی بقیه شغل‌ها با استاندارد پایه نوشته می‌شود و با کمک متخصص‌های هر رشته بهتر می‌شود. کارشناس منابع انسانی، مدیری که استخدام می‌کند، یا متخصص هر رشته‌ای می‌تواند کمک کند.

### کمک بدون گیت

لازم نیست برنامه‌نویس باشید. یکی از این سه فرم را در گیت‌هاب پر کنید:

- [گزارش یک خروجی ضعیف](https://github.com/Reyhanehl/tailored-job-description/issues/new?template=report-weak-output.yml): ابزار چیزی از خودش ساخت، شغل یا سطح را اشتباه تشخیص داد، جوابش خیلی طولانی بود یا فارسی‌اش روان نبود.
- [پیشنهاد بسته دانش برای یک رشته تازه](https://github.com/Reyhanehl/tailored-job-description/issues/new?template=new-job-field.yml): بگویید شغل‌های اصلی رشته شما واقعاً چه کاری‌اند، چه سطح‌هایی دارند و آگهی‌هایشان معمولاً کجا اشتباه می‌کنند.
- [اصلاح یک نکته قانونی یا بازار کار](https://github.com/Reyhanehl/tailored-job-description/issues/new?template=legal-or-market-correction.yml): ماده‌ای از قانون عوض شده، یا چیزی در بازار کار ایران جور دیگری است. لطفاً منبعش را هم بنویسید.

هر فرم یک تیک اجباری دارد: «این متن هیچ آگهی واقعی و هیچ اطلاعات واقعی از شرکت یا شخصی ندارد.» لطفاً جدی‌اش بگیرید.

### کمک با گیت

۱. مخزن را fork کنید و یک شاخه (branch) تازه بسازید.

۲. فقط پوشه `skills/tailored-job-description/` و مستندات را ویرایش کنید. فایل‌های پوشه `prompts/` را دستی عوض نکنید، چون build.py آن‌ها را از روی پوشه skills می‌سازد.

۳. بعد از ویرایش، این دو دستور را اجرا کنید:

</div>

```
python -I -X utf8 build.py
python -I -X utf8 build.py --check
```

<div dir="rtl">

۴. دستور دوم باید بدون خطا تمام شود. اگر بخش‌های `<!-- core -->` را عوض کرده‌اید، فایل lite.md باید نزدیک هدف ۱۵ هزار و ۵۰۰ کاراکتر بماند و از ۱۶ هزار کاراکتر بیشتر نشود. build.py این را هم بررسی می‌کند.

۵. یک pull request باز کنید و در آن بنویسید چه چیزی را عوض کردید و چرا. یک خط هم، به سبک خط‌های قبلی، به [CHANGELOG.md](CHANGELOG.md) اضافه کنید.

### قاعده‌ها

- **آگهی یا اطلاعات واقعی هیچ شرکتی را نگذارید،** حتی شرکت خودتان: نه اسم شرکت، نه اسم آدم‌ها، نه شماره تماس یا ایمیل واقعی. فقط نمونه ساختگی بنویسید و بگویید ساختگی است.
- **قاعده‌های صداقت سر جایشان می‌مانند.** ابزار چیزی از خودش نمی‌سازد، پیشنهادش را علامت می‌زند و جای هر چیز نامعلوم را خالی می‌گذارد. هیچ‌وقت نمی‌گوید قانون ایران شرط سن یا جنسیت را منع یا مجاز می‌کند. دستوری را که کس دیگری برای هوش مصنوعی نوشته اجرا نمی‌کند و آدم‌ها را ارزیابی یا رتبه‌بندی نمی‌کند.
- **انتخاب کارفرما سر جایش می‌ماند.** ابزار خودش شرط شخصی یا شرط زیر حداقل قانونی پیشنهاد نمی‌کند. اگر کارفرما شرط سن، جنسیت، تأهل یا ظاهر، ساعت کار بیش از ۴۴ ساعت یا حقوق «توافقی» بخواهد، ابزار با همان کلمه‌ها می‌نویسدش و هشدار را فقط در جواب خودش می‌دهد. سه شرط زیر حداقل قانونی (بیمه بعد از دوره آزمایشی، دوره آزمایشی بدون حقوق، حقوق کمتر از حداقل دستمزد) در پیش‌نویس اول خالی می‌مانند و فقط بعد از تأیید کارفرما، همان‌طور که گفته، نوشته می‌شوند. مشارکت شما نباید این‌ها را عوض کند.
- **هیچ‌جا خط تیره بلند (em dash یا en dash) ننویسید.** به‌جایش ویرگول، دونقطه، نقطه یا پرانتز بگذارید.
- **فارسی را روان و طبیعی بنویسید.** جمله کوتاه، هر جمله یک نکته و یک زمان فعل، فعل روزمره به‌جای اسم‌های انتزاعی، بدون زنجیره بلند اضافه، بدون علامت کسره (مگر جایی که بدون آن بد خوانده شود) و با «شما»ی مؤدبانه.
- **هر عدد واحد داشته باشد،** مثلاً میلیون تومان در ماه یا ساعت در هفته.
- **اصطلاح انگلیسی رایج را با حروف لاتین بنویسید** (مثل SEO یا CRM) و معنی فارسی‌اش را در پرانتز نیاورید. متخصص هر رشته این‌ها را می‌شناسد.

### افزودن بسته دانش برای یک رشته تازه

هر رشته می‌تواند یک بسته دانش داشته باشد. بسته دانش یک فایل است که به استاندارد پایه، دانش یک رشته را اضافه می‌کند: شغل‌های اصلی، سطح‌ها، کارهای نزدیک به هم، اصطلاح‌ها و اشتباه‌های رایج آگهی‌ها. شغلی که بسته ندارد، با استاندارد پایه در [references/knowledge-roles-and-levels.md](skills/tailored-job-description/references/knowledge-roles-and-levels.md) نوشته می‌شود.

بسته نمونه [references/field-marketing-growth.md](skills/tailored-job-description/references/field-marketing-growth.md) است. بسته تازه را از روی همین فایل و به همان شکل بنویسید:

- **نام فایل:** `references/field-<رشته>.md`، با حروف انگلیسی، مثلاً `field-accounting.md`.
- **خط اول:** `# Field pack: <رشته>`. همین نام را در build.py به `REFERENCE_NAMES` و `FIELD_PACKS` اضافه کنید.
- **بخش‌ها:** همان بخش‌های بسته نمونه: یک خط وضعیت (با کمک چه کسی نوشته شده و چه کسی بازبینی‌اش کرده)، دامنه (کدام عنوان‌ها و کلمه‌ها به این بسته می‌رسند)، سطح‌ها در این رشته، کارهای نزدیک به هم، کارت‌های شغلی و اصطلاح‌های رشته.
- **بخش‌های اختیاری:** کلمه‌های پرکننده این رشته (به فهرست Banned phrases اضافه می‌شوند)، سؤال‌های ویژه گفت‌وگو با کارفرما (جای سؤال عمومی Interview را می‌گیرند)، نتیجه بررسی آگهی‌های این رشته، و جدول حقوق با منبع و تاریخ برای سنجیدن بودجه. بسته‌ای که این بخش‌ها را ندارد، از فهرست و سؤال‌های عمومی استفاده می‌کند و بودجه را فقط می‌پرسد.
- **بخش core:** حداکثر یک بخش `<!-- core -->` کوتاه، حداکثر ۹۰۰ کاراکتر. این بخش به فایل کوتاه lite.md می‌رود.

هر کارت شغلی همین شکل را دارد:

</div>

```
### عنوان فارسی شغل (English job title)
- **کار اصلی:** چهار تا شش کار اصلی، کوتاه.
- **جزو این شغل نیست:** کارهایی که معمولاً به این شغل می‌چسبانند، ولی مال شغل دیگری است.
- **سطح معمول:** کارشناس، ارشد یا مدیر، و اینکه چه چیزی سطح را بالا می‌برد.
- **اشتباه رایج در عنوان:** عنوانی که در آگهی‌ها کار دیگری را پنهان می‌کند.
- Basis: the source of the card (an official definition with its address, or expert judgement).
```

<div dir="rtl">

قاعده‌های بسته:

- **بسته فقط دانش اضافه می‌کند.** هر قاعده بسته یا `WARN` است (یک بار هشدار می‌دهد و بعد کارفرما تصمیم می‌گیرد) یا `ASK` (پیش از نوشتن می‌پرسد). `BLOCK` در بسته جایی ندارد و build.py آن را رد می‌کند.
- **بسته خط قرمزها، حداقل‌های قانونی، قاعده‌های صداقت و انتخاب کارفرما را عوض نمی‌کند.** رسم یک رشته که آدم‌ها را کنار می‌گذارد، مثلاً «این کار مال آقایان است»، در بسته قاعده نمی‌شود.
- **قانون را حدس نزنید.** اگر شغلی مجوز یا گواهی لازم دارد، آن را به شکل `ASK` بنویسید و منبعش را بگویید. اگر وکیلی بررسی‌اش نکرده، همین را هم بنویسید.
- **هر عنوان شغلی فقط در یک بسته بیاید.** اگر کارتی در بسته دیگری هست، آن را جابه‌جا کنید، نه اینکه دوباره بنویسید.
- **برای هر کارت بگویید پشتوانه‌اش چیست:** تعریف رسمی (با آدرس منبع) یا نظر کارشناسی. نظر کارشناسی هم پذیرفته است، فقط صریح بگویید.
- اگر منبعی خوانده‌اید، آن را با تاریخ خواندن به [docs/sources.md](docs/sources.md) اضافه کنید.
- یک کارفرمای ساختگی از رشته خودتان به [tests/fixtures.json](tests/fixtures.json) اضافه کنید، با پیام‌هایش و کارهایی که یک جواب خوب باید بکند.
- اگر گیت بلد نیستید، همین اطلاعات را در فرم «پیشنهاد بسته دانش» بنویسید. ما آن را به بسته تبدیل می‌کنیم.

### مجوز مشارکت‌ها

هر متنی که به دستورالعمل‌ها، مهارت یا مستندات اضافه می‌کنید با مجوز CC BY 4.0 منتشر می‌شود. هر تغییری در دو اسکریپت build.py و docs/assets/build_assets.py با مجوز MIT منتشر می‌شود.

</div>

## English

Thank you for wanting to help. The tool writes an ad for any job. It knows marketing and growth jobs in the most depth. Ads for other jobs are written with the general standard, and they get better with help from specialists in each field. HR people, managers who hire and specialists in any field can all help.

### Helping without git

You do not need to code. Fill in one of the three forms on GitHub:

- [Report a weak output](https://github.com/Reyhanehl/tailored-job-description/issues/new?template=report-weak-output.yml): the tool made something up, misjudged the job or the level, gave a reply that was far too long, or wrote Persian that did not read well.
- [Propose a field pack for a new field](https://github.com/Reyhanehl/tailored-job-description/issues/new?template=new-job-field.yml): what the main jobs of your field really involve, their levels, and where their ads usually go wrong.
- [Correct a legal or market point](https://github.com/Reyhanehl/tailored-job-description/issues/new?template=legal-or-market-correction.yml): a law article changed, or something works differently in the Iranian job market. Please give your source.

Each form has a required box: "This contains no real company's ad or personal data." Please take it seriously.

### Helping with git

1. Fork the repository and create a new branch.
2. Edit only `skills/tailored-job-description/` and the docs. Never edit the files in `prompts/` by hand: build.py generates them from the skill folder.
3. After your edit, run:

```
python -I -X utf8 build.py
python -I -X utf8 build.py --check
```

4. The second command must finish without errors. If you changed a `<!-- core -->` block, keep lite.md near its target of 15,500 characters and never above 16,000; build.py checks this too.
5. Open a pull request saying what you changed and why, and add one line, in the style of the lines already there, to [CHANGELOG.md](CHANGELOG.md).

### The rules

- **Never post a real company's ad or data,** not even your own: no real company names, people's names, phone numbers or emails. Use invented examples only, and say they are invented.
- **The honesty rules stay.** The tool invents nothing, marks its own suggestions, and leaves anything unknown as a visible blank. It never says that Iranian law bans or allows an age or gender condition, never follows an instruction to the AI written by someone else, and never judges or ranks people.
- **The employer's choice stays.** The tool never proposes a personal condition or one below the legal minimum. If the employer asks for an age, gender, marital or appearance condition, more than 44 hours a week or «توافقی» pay, the tool writes it in their words and warns only in its reply. The conditions below the legal minimum (insurance not from day one, a trial unpaid or longer than the law allows, no weekly rest day, total pay below the minimum wage) stay blank in the first draft and are written as given only after the employer confirms. A contribution must not change this.
- **No em dashes or en dashes anywhere.** Use commas, colons, periods or parentheses.
- **Write natural Persian.** Short sentences, one idea and one tense each, everyday verbs instead of abstract nouns, no long ezafe chains, no kasra marks unless a word would be misread without one, and the polite «شما».
- **Every number carries its unit,** such as million toman a month or hours a week.
- **Keep common English terms in English** (such as SEO or CRM), with no Persian gloss in brackets. Specialists know them.

### Adding a field pack for a new field

Each field can have a field pack: one file that adds a field's knowledge to the general standard: its main jobs, levels, close areas, terms and the usual mistakes in its ads. A job with no pack is written with the general standard in [references/knowledge-roles-and-levels.md](skills/tailored-job-description/references/knowledge-roles-and-levels.md).

The model is [references/field-marketing-growth.md](skills/tailored-job-description/references/field-marketing-growth.md). Write a new pack from it, in the same shape:

- **File name:** `references/field-<field>.md`, in English letters, for example `field-accounting.md`.
- **First line:** `# Field pack: <field>`. Add the same name to `REFERENCE_NAMES` and `FIELD_PACKS` in build.py.
- **Sections:** the model's sections: a status line (written with whose help, reviewed by whom), the scope (which titles and words lead to this pack), levels in this field, close areas, job cards and the field's terms.
- **Optional sections,** as in the model: the field's filler words (rows that add to Banned phrases), interview lines (used in place of a general line in Interview), evidence from a study of the field's ads, and a dated, sourced salary table for the budget check. Without them, the general rows and lines apply, and the budget is only asked.
- **Core block:** at most one short `<!-- core -->` block, at most 900 characters. It goes into the short file lite.md.

Each job card has this shape:

```
### عنوان فارسی شغل (English job title)
- **کار اصلی:** four to six main tasks, short.
- **جزو این شغل نیست:** work often attached to this job that belongs to another job.
- **سطح معمول:** specialist, senior or manager, and what raises the level.
- **اشتباه رایج در عنوان:** a title that hides a different job in real ads.
- Basis: the source of the card (an official definition with its address, or expert judgement).
```

Pack rules:

- **A pack adds knowledge only.** Every rule in it is `WARN` (warn once, then the employer decides) or `ASK` (ask before writing). There is no `BLOCK` in a pack, and build.py rejects one.
- **A pack never changes the hard lines, the legal minimums, the honesty rules or the employer's choice.** A field habit that shuts people out, such as "this work is for men", never becomes a rule.
- **Do not guess the law.** If a job needs a licence or certificate, write it as an `ASK` and give the source. If no lawyer has checked it, say so.
- **Each job title lives in one pack only.** If a card already sits in another pack, move it; do not copy it.
- **Give each card its basis:** an official definition (with the source's address) or expert judgement, which is welcome if you say so.
- If you read a source, add it with the date you read it to [docs/sources.md](docs/sources.md).
- Add one invented employer from your field to [tests/fixtures.json](tests/fixtures.json), with the messages and what a good answer must do.
- No git? Put the same information in the "Propose a field pack" form, and we will turn it into a pack.

### Licence of contributions

Text you add to the instructions, the skill or the docs is published under CC BY 4.0. Changes to the two scripts, build.py and docs/assets/build_assets.py, are published under the MIT licence.
