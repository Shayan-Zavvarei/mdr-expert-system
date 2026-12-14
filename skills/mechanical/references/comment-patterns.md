# Comment patterns: Mechanical (مکانیک (تأسیسات مکانیکی))

How real reviewers write comments in this discipline. Filled from real comment sheets
during calibration. Keep one short entry per recurring pattern, with a generic
example in each language the projects use. No project-identifying details.

## Pattern format

```markdown
### <short name of the pattern>
- Document type: <type>
- Typical severity: Major | Minor | Clarification | Editorial
- en: "<generic example>"
- fa: «<نمونه‌ی کلی>»
<!-- source cases: ... -->
```

## Patterns

### Ask for the basis, with the reviewer's own arithmetic
- Document type: RP (BD)
- Typical severity: Major
- en: "Review the grease trap capacity and give the basis for 40 m³. From the report's own data, 4000 meals × 5 L = 20,000 L per day."
- fa: «ظرفیت چربی‌گیر بازبینی و مبنای انتخاب ۴۰ مترمکعب ارائه شود. با اطلاعات خود گزارش، ۴۰۰۰ وعده × ۵ لیتر برابر ۲۰٬۰۰۰ لیتر در روز است.»
<!-- source cases: me-001 -->

### Two numbers that do not agree
- Document type: RP (BD)
- Typical severity: Minor
- en: "Section X states 15 minutes of fire storage, but 22 m³ at 300 gpm is about 20 minutes."
- fa: «در بند X مدت ذخیره‌ی آب آتش‌نشانی ۱۵ دقیقه ذکر شده، در حالی که ۲۲ مترمکعب با دبی ۳۰۰ GPM تقریباً معادل ۲۰ دقیقه است.»
<!-- source cases: me-001 -->

### Provide a missing breakdown or table
- Document type: RP (BD)
- Typical severity: Major
- en: "Provide the cooling load breakdown that leads to the selected chiller capacity."
- fa: «تفکیک محاسبات بار برودتی که به انتخاب ظرفیت چیلر منجر شده است ارائه شود.»
<!-- source cases: me-001 -->

### A space without its system
- Document type: DIA, DWG
- Typical severity: Major
- en: "No drawings, description or specifications are given for the cold rooms."
- fa: «در خصوص سردخانه‌ها هیچ‌گونه نقشه، توضیحات یا مشخصات فنی ارائه نشده است.»
<!-- source cases: me-002 -->

### Owner pushes back on costly over-specification
- Document type: DIA, RP
- Typical severity: Minor
- en: "Stainless steel is not needed for the kitchen exhaust duct; galvanized sheet is enough."
- fa: «کانال اگزاست آشپزخانه استیل لازم نیست؛ ورق گالوانیزه کفایت می‌کند.»
- Caution: check the code before writing it. Grease ducts must meet NFPA 96 / Mabhas 14 (heavy-gauge steel, welded joints).
<!-- source cases: me-002 -->
