# Simulated test runs / آزمایش‌های شبیه‌سازی‌شده با هوش مصنوعی

<div dir="rtl">

> **توجه:** آزمایش‌های این پوشه را ایجنت‌های هوش مصنوعی از اول تا آخر انجام داده‌اند. همه نام‌ها، از جمله «گلدونه»، و همه اطلاعات کارفرماها ساختگی‌اند و ایجنت‌های هوش مصنوعی آن‌ها را انتخاب کرده‌اند. این نام‌ها به هیچ برند، شرکت یا فروشگاه واقعی اشاره ندارند. اگر نامی با کسب‌وکار واقعی شباهت دارد، کاملاً اتفاقی است.

</div>

> **Note:** The tests in this folder were run end to end by AI agents. All names, including Goldooneh, and all employer details are invented and were chosen by AI agents. They do not refer to any real brand, company or shop; any resemblance to a real business is purely coincidental.

<div dir="rtl">

این پوشه گفت‌وگوهای کامل ابزار با کارفرماهای ساختگی را نگه می‌دارد. در این آزمایش‌ها هیچ کارفرما یا آگهی واقعی‌ای در کار نیست. یک چت هوش مصنوعی نقش کارفرما را بازی می‌کند. یک چت جدا، که از چت اول خبر ندارد، با خود ابزار آگهی را می‌نویسد.

می‌خواهیم ببینیم هر نسخه ابزار در عمل چه می‌نویسد و نسخه بعدی بهتر هست یا نه. برای همین به خروجی‌ها دست نمی‌زنیم، حتی وقتی ضعف دارند. همین ضعف‌ها چیزی است که باید درست شود.

## نام فایل‌ها

اسم هر فایل این شکل است: `[تاریخ]_v[نسخه]_[نام کارفرمای ساختگی].md`، مثلاً `2026-12-19_v0.1.0_goldooneh.md`. بالای هر فایل آمده است که با کدام نسخه ابزار و کدام مدل اجرا شده است.

## اجراها

| تاریخ | نسخه ابزار | کارفرمای ساختگی | مدلی که آگهی را نوشت | نتیجه |
|---|---|---|---|---|
| ۲۸ آذر ۱۴۰۵ | ۰٫۱٫۰ | گلدونه، فروشگاه اینترنتی گیاه در تهران | Claude Sonnet 5.5 | [اجرای ۱](2026-12-19_v0.1.0_goldooneh.md): آگهی نوشته شد، ولی به‌خاطر ساعت کار آماده انتشار نیست |
| ۲۸ آذر ۱۴۰۵ | ۰٫۲٫۰ (پیش‌نویس) | گلدونه، همان کارفرمای اجرای ۱ | Claude Sonnet 5.5 | [اجرای ۲](2026-12-19_v0.2.0_goldooneh.md): آگهی نوشته شد، ولی باز هم به‌خاطر ساعت کار آماده انتشار نیست. طول پیام‌ها روی هم حدود یک‌سوم اجرای ۱ است و جمله هدف نقش این بار با علامت «پیشنهاد من» نوشته شد. مقایسه با اجرای ۱ در خود فایل آمده است |

## چند نکته

- نام «گلدونه» را خودمان ساخته‌ایم. هر کسب‌وکار واقعی با همین نام یا نامی شبیه آن، به این آزمایش‌ها ربطی ندارد.
- این آزمایش‌ها جای آزمایش با کارفرما و کارشناس منابع انسانی واقعی را نمی‌گیرند.
- در اجرای ۲، ابزار آخر کار از کارفرما می‌پرسد «می‌توانید از روز اول به همه قول‌های این آگهی عمل کنید؟». این سؤال بعد از همان اجرا از نسخه ۰٫۲٫۰ حذف شد.
- خروجی کامل بقیه اجراهای آزمایش (پوشه `tests/runs/`) عمومی نیست. فقط اجراهایی که برای نمایش انتخاب کرده‌ایم این‌جا می‌آیند.
- نتیجه کلی آزمایش‌ها در [docs/testing-status.md](../../docs/testing-status.md) آمده است.

</div>

## English

This folder keeps full conversations between the tool and invented employers. No real employer or real ad is involved: one AI session plays the employer, and a separate, isolated session writes the ad with the tool.

The goal is to see what each version of the tool really writes and whether the next version is better. Outputs are kept unedited, weaknesses included.

File names follow `[date]_v[version]_[invented employer].md`. Each file states the tool version and the model it ran on. Full outputs of the other test rounds (`tests/runs/`) stay private; only runs chosen for display are published here. Overall results are in [docs/testing-status.md](../../docs/testing-status.md).

Run 2 ends with the tool asking whether the employer can keep every promise of the ad from day one. That question was removed from 0.2.0 after this run.

| Date | Tool version | Invented employer | Model that wrote the ad | Result |
|---|---|---|---|---|
| 2026-12-19 | 0.1.0 | Goldooneh, online plant shop in Tehran | Claude Sonnet 5.5 | [Run 1](2026-12-19_v0.1.0_goldooneh.md): ad written, not ready to publish because of the working hours |
| 2026-12-19 | 0.2.0 (draft) | Goldooneh, the same employer as run 1 | Claude Sonnet 5.5 | [Run 2](2026-12-19_v0.2.0_goldooneh.md): ad written, again not ready to publish because of the working hours; replies about a third of run 1's length, and the purpose line drafted with a "my suggestion" marker. The comparison with run 1 is in the file |
