# gold-trader-skills

مهارات Claude لتداول الذهب (XAU/USD) فقط.

> تحليل تعليمي وليس نصيحة مالية شخصية. التداول ينطوي على مخاطر، والخسارة واردة.

## المهارات

| المهارة | الحالة |
|---|---|
| `gold-technical-analysis` - التحليل الفني + مكتبة الشموع + مدارس التحليل | جاهزة |
| الأخبار والتقويم الاقتصادي | قادمة |
| تدفقات السوق | قادمة |
| التنبيهات | قادمة |
| إدارة المخاطر وحجم اللوت | قادمة |
| أوامر الوسيط | قادمة |

## التثبيت

### Claude Code
```
/plugin marketplace add tahaabbas2003725-art/gold-trader-skills
/plugin install gold-trading@gold-trader-skills
```

### أي وكيل يقرأ المهارات
```
npx skills add اسم-المستخدم/gold-trader-skills
```

استبدل `اسم-المستخدم` باسم حسابك على GitHub.

## هيكل المشروع

```
.claude-plugin/marketplace.json
plugins/gold-trading/
  .claude-plugin/plugin.json
  skills/gold-technical-analysis/
    SKILL.md
    references/   (candlesticks, schools, indicators, output-template)
    scripts/analyze.py
```

## استخدام السكربت

```
python plugins/gold-trading/skills/gold-technical-analysis/scripts/analyze.py data.csv --timeframe H1
```

أعمدة الملف: `time,open,high,low,close` (الأقدم أولًا).
