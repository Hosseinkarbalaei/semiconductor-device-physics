[English](README.md) · [فارسی](README.fa.md)

# افزاره‌های نیمه‌رسانا | فیزیک در حرکت

![پوستر مفهومی اختصاصی پروژه](docs/media/project-poster.svg)

*پوستر مفهومی اصیل، نه تصویر محیط اجرا.*

[![CI](https://github.com/Hosseinkarbalaei/semiconductor-device-physics/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Hosseinkarbalaei/semiconductor-device-physics/actions/workflows/ci.yml)


**حسین کربلایی هادی** · مهندسی برق · آموزش علمی تعاملی

![کاوشگر بلور در نسخهٔ عمومی](docs/media/crystal-explorer.png)

ارائهٔ مستقل فارسی در ۶۰ اسلاید با نمودارهای متحرک، مدل‌های فیزیکی، ساختارهای سه‌بعدی و آزمایشگاه تاریخی تعاملی ساخت ترانزیستور. در نسخهٔ عمومی، اسناد و تصویرهای بدون مجوز بازنشر با نمودارها و بازنمایی مستقل آموزشی یا پیوند معتبر منبع جایگزین شده‌اند. شبیه‌سازی‌ها مدل آموزشی‌اند، نه حل TCAD یا بازنمایی دقیق تاریخی.

## اجرا و دانلود — v0.1.0

[ZIP آمادهٔ اجرا (۴٫۴۷ MB)](https://github.com/Hosseinkarbalaei/semiconductor-device-physics/releases/download/v0.1.0/semiconductor-device-physics-v0.1.0-offline.zip) · [ZIP سورس (۴٫۸۸ MB)](https://github.com/Hosseinkarbalaei/semiconductor-device-physics/releases/download/v0.1.0/semiconductor-device-physics-v0.1.0-source.zip) · [هش‌های SHA-256](https://github.com/Hosseinkarbalaei/semiconductor-device-physics/releases/download/v0.1.0/SHA256SUMS.txt)

این بسته‌ها در انتشار واقعی v0.1.0 ثبت شده‌اند. [آزمون خودکار GitHub](https://github.com/Hosseinkarbalaei/semiconductor-device-physics/actions/runs/52928419808) روی commit `a747ed4` موفق بود.

بستهٔ قابل اجرای آفلاین را از بخش [Releases](https://github.com/Hosseinkarbalaei/semiconductor-device-physics/releases) دریافت کنید . تمام ZIP را استخراج کنید و `Semiconductor-Devices.html` را در Chrome یا Edge باز کنید. پوشهٔ `python/` کنار HTML باقی بماند. بستهٔ سورس خودکار گیت‌هاب با بستهٔ آمادهٔ اجرا متفاوت است.

برای ساخت مستقیم از کد، Python 3.10 یا بالاتر کافی است:

```sh
python scripts/build.py
python scripts/verify.py
python -m unittest discover -s python -v
```

فایل `dist/Semiconductor-Devices.html` را باز کنید. برای بسته‌بندی قابل دانلود نیز `python scripts/package.py` را اجرا کنید. هیچ کتابخانه یا اینترنتی برای ساخت و اجرای آفلاین لازم نیست؛ برای رندر سه‌بعدی مرورگر سازگار با WebGL مناسب است.

## بخش محاسباتی پایتون

مدل تحلیلی تقریب ناحیهٔ تهی پیوند ناگهانی p–n در سیلیکون، با فرض‌های مثال ۳۰۰ کلوین اسلایدها، پهنای ناحیهٔ تهی، تعادل بار، میدان بیشینه و ظرفیت پیوند را حساب می‌کند. دادهٔ حاصل، نتیجهٔ مدل است نه اندازه‌گیری واقعی. پنج آزمون عددی، نتایج و CSV/JSON در `python/` موجودند.

```sh
python python/pn_depletion.py --bias -1
python python/pn_depletion.py --sweep python/results
```

پایتون برای محاسبه، آزمون و ساخت دقیق فایل به کار می‌رود؛ HTML/CSS و JavaScript/WebGL برای نمایش و تعامل مرورگرند. به‌جای افزودن زبان‌های مصنوعی، هر ابزار نقش واقعی دارد.

## شواهد و محدودیت‌ها
- ۶۰ مسیر اسلاید، ۲۵ حالت انتخابی و هر شش مرحلهٔ آزمایشگاه بل در Chromium آفلاین بررسی شدند؛ خطای JavaScript یا درخواست اینترنتی ناخواسته مشاهده نشد.
- پنج آزمون عددی پایتون و بازسازی بایت‌به‌بایت HTML از سورس موفق بود.
- این نتایج جایگزین بازبینی علمی، اندازه‌گیری واقعی، حل TCAD یا ممیزی کامل دسترس‌پذیری نیستند. [گزارش آزمون](docs/QA.md) را ببینید.

## مسیر توسعه و حقوق انتشار

[معماری](docs/ARCHITECTURE.md) · [مستندات آزمون](docs/QA.md) · [مسیر توسعه](docs/ROADMAP.md) · [وضعیت پروژه](docs/PROJECT_STATE.md) · [فهرست منشأ و مجوز دارایی‌ها](ASSET-INVENTORY.md)

ساختار سورس قابل بازتولید بایت‌به‌بایت است و بخشی از کدها به‌صورت بسته‌های تولیدشده حفظ شده‌اند؛ ادعای داشتن تمام سورس‌های بالادستی قابل‌ویرایش وجود ندارد. مجوز MIT صرفاً برای کد اصیل نوشته‌شده است. متن آموزشی، مستندات، artwork و دارایی‌های ثالث به‌صورت خودکار تحت MIT نیستند. [حدود مجوز](docs/LICENSE_SCOPE.md) و [مجوزهای ثالث](LICENSES/THIRD-PARTY-NOTICES.txt) را ببینید.

![بازسازی آزمایشگاه بل در نسخهٔ عمومی](docs/media/bell-lab.png)
