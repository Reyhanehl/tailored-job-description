# Simulated test runs / آزمایش‌های شبیه‌سازی‌شده با هوش مصنوعی

<div dir="rtl">

این پوشه گفت‌وگوهای کامل ابزار با کارفرماهای ساختگی را نگه می‌دارد. در این آزمایش‌ها هیچ کارفرما یا آگهی واقعی‌ای در کار نیست: یک جلسه‌ی هوش مصنوعی نقش کارفرما را بازی می‌کند و جلسه‌ای جدا و ایزوله، با خود ابزار، آگهی را می‌نویسد.

می‌خواهیم ببینیم هر نسخه از ابزار در عمل چه می‌نویسد و نسخه‌ی بعدی بهتر شده یا نه. خروجی‌ها را دست نمی‌زنیم، حتی وقتی ضعف دارند، چون همین ضعف‌ها چیزی است که باید درستشان کنیم.

## نام فایل‌ها

هر فایل این شکل را دارد: `[تاریخ]_v[نسخه]_[نام کارفرمای ساختگی].md`، مثلاً `2026-12-19_v0.1.0_goldooneh.md`. بالای هر فایل نوشته‌ایم با کدام نسخه‌ی ابزار و کدام مدل اجرا شده است.

## اجراها

| تاریخ | نسخه‌ی ابزار | کارفرمای ساختگی | مدلی که آگهی را نوشت | نتیجه |
|---|---|---|---|---|
| ۲۸ آذر ۱۴۰۵ | ۰.۱.۰ | گلدونه، فروشگاه اینترنتی گیاه در تهران | Claude Sonnet 5.5 | [اجرای ۱](2026-12-19_v0.1.0_goldooneh.md): آگهی نوشته شد، ولی به‌خاطر ساعت کار آماده‌ی انتشار نیست |

## چند نکته

- این آزمایش‌ها جای آزمایش با کارفرما و کارشناس منابع انسانی واقعی را نمی‌گیرند.
- خروجی کامل دورهای دیگر آزمایش (پوشه‌ی `tests/runs/`) عمومی نیست. فقط اجراهایی که برای نمایش انتخاب کرده‌ایم این‌جا می‌آیند.
- نتیجه‌ی کلی آزمایش‌ها در [docs/testing-status.md](../../docs/testing-status.md) آمده است.

</div>

## English

This folder keeps full conversations between the tool and invented employers. No real employer or real ad is involved: one AI session plays the employer, and a separate, isolated session writes the ad with the tool.

The goal is to see what each version of the tool really writes and whether the next version is better. Outputs are kept unedited, weaknesses included.

File names follow `[date]_v[version]_[invented employer].md`. Each file states the tool version and the model it ran on. Full outputs of the other test rounds (`tests/runs/`) stay private; only runs chosen for display are published here. Overall results are in [docs/testing-status.md](../../docs/testing-status.md).

| Date | Tool version | Invented employer | Model that wrote the ad | Result |
|---|---|---|---|---|
| 2026-12-19 | 0.1.0 | Goldooneh, online plant shop in Tehran | Claude Sonnet 5.5 | [Run 1](2026-12-19_v0.1.0_goldooneh.md): ad written, not ready to publish because of the working hours |
