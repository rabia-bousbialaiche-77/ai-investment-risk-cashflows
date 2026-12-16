# AI investment risk, corporate cash flows and global growth

## بيانات دراسة مخاطر تعثّر الاستثمار في الذكاء الاصطناعي

الإصدار 1.0.0، تاريخ تجميع البيانات 16 ديسمبر 2026.

تضم الحزمة بنودًا مالية من إفصاحات أمازون وألفابت وميتا ومايكروسوفت، وحسابات الدراسة وسيناريوهات الاقتصاد الكلي المنشورة. ابدأ بملف [بيانات الشركات](results/panel.csv) وانظر [قاموس المتغيرات](CODEBOOK.md) و[دليل الإيداع](DEPOSIT_AR.md).

**حدود الاستخدام** تشمل مشتريات الأصول أنشطة الشركات كافة. لا تقيس هذه السلسلة استثمارات الذكاء الاصطناعي وحدها. لا تمثل السيناريوهات خسائر مرصودة أو تقديرات لاحتمال حدوث أزمة. لم تُنسخ شفرة نموذج بلومبرغ أو تقارير الجهات الأصلية.

### إعادة إنتاج النتائج

فك الضغط وافتح موجه الأوامر في المجلد الذي يحتوي على البرنامج. استخدم Python 3.9 أو أحدث، من دون اتصال بالإنترنت أو حزم خارجية.

```bash
python reproduce.py
python verify.py
```

يُعيد الأمر الأول كتابة الجداول المشتقة في results فقط. يتحقق الثاني من سلامة الملفات الأساسية وبصمات المخرجات في الإصدار الموزع. عند تعديل البيانات، اعمل على نسخة منفصلة وتوقع اختلاف البصمات. لا تستخدم خيار تعطيل الاختبارات في بايثون.

تبلغ مشتريات يناير إلى سبتمبر 2026 في البيانات الأصلية والمستنتجة معًا 496723 مليون دولار مقابل 497983 مليونًا للتدفق التشغيلي. تمثل النسبة 99.746979%. المبالغ المعروضة في المقال بالمليار تُقسم على 1000. استخدم القيم غير المقربة للحساب.

### خريطة النتائج

| موضع الدراسة | ملف التحليل |
|---|---|
| الجدول 1 والشكل 1 | [aggregates.csv](results/aggregates.csv) — الصفوف السنوية ثم فترتا الأشهر التسعة |
| الجدول 2 | [panel.csv](results/panel.csv) مع الإجمالي من ملف التجميع |
| الجدول 3 | [contributions.csv](results/contributions.csv) و[exclusions.csv](results/exclusions.csv) |
| اختبار المشتريات الصافية لأمازون | [alternative.csv](results/alternative.csv) |
| الجدول 4 | [stress.csv](results/stress.csv) |
| الجدول 5 | [growth.csv](results/growth.csv) و[scenarios.csv](data/scenarios.csv) |
| روابط بنود القوائم والمراجع | [sources.csv](data/sources.csv) |

### English summary

This replication package contains 35 reported company-period pairs of cash purchases and operating cash flow from 14 disclosures. The analysis uses 24 fiscal firm-years (2020–2025) and eight matched January–September observations (2025 and 2026). Microsoft calendar values are reconstructed from three reports per period. These windows overlap. Do not stack them as independent annual observations. All company figures cover the consolidated business. Scenario magnitudes are attributed inputs, including a rounded severe-case proxy. The script reproduces the paper’s numerical exhibits, not the proprietary Global SHOK model. Run the two commands above with Python 3.9+ from the extracted folder. Results use UTF-8 CSV with BOM, comma separators and decimal points.

### Citation and rights

**Author:** Rabia Bousbia Laiche (ORCID [0000-0002-0150-4310](https://orcid.org/0000-0002-0150-4310)), University of El Oued, Algeria.

**Dataset DOI:** [10.5281/zenodo.25306431](https://doi.org/10.5281/zenodo.25306431)  
**Code repository:** <https://github.com/rabia-bousbialaiche-77/ai-investment-risk-cashflows>

Please cite as:

Bousbia Laiche, R. (2026). *AI investment risk and operating cash flow in four US technology firms, 2020–2026: Data and replication code* (Version 1.0.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25306431

**Licences.** The compiled data, results tables, figures and documentation are released under the Creative Commons Attribution 4.0 International licence (CC BY 4.0; see `LICENSE-DATA.md`). The code (`reproduce.py`, `verify.py`) is released under the MIT licence (see `LICENSE`). The underlying company figures come from public filings and reports of Amazon, Alphabet, Meta Platforms and Microsoft, and the scenario magnitudes from the publications listed in `data/sources.csv`; cite those original sources when you use their figures. The compiler claims no ownership of the source reports.

**Related article.** The data support the study «مخاطر تعثّر الاستثمار في الذكاء الاصطناعي وانتقالها إلى النمو العالمي» and its English version (under review). AI assistance was used for extraction, drafting and code generation; all figures were checked against the source filings.
