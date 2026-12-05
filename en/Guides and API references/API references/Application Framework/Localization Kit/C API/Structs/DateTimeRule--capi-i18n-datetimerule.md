---
title: "DateTimeRule"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-i18n-datetimerule
fileName: capi-i18n-datetimerule
lang: en
section: "Guides and API references > API references > Application Framework > Localization Kit > C API > Structs"
updated: "2026-12-02 11:57:50"
---
# DateTimeRule

```
typedef struct DateTimeRule {...} DateTimeRule
```

#### Overview

Rule of time and date.

**Since**: 22

**Related module**: [i18n](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-i18n)

**Header file**: [timezone.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-timezone-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t month | Month. The month starts from **0**, indicating January. |
| int32_t dayOfMonth | Day of the month. |
| int32_t dayOfWeek | Day of the week. |
| int32_t weekInMonth | Week of the month. |
| int32_t millisInDay | Millisecond value from 00:00 on the current day to the current time. |
| [DateRuleType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-timezone-h#dateruletype) dateRuleType | Date rule type. |
| [TimeRuleType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-timezone-h#timeruletype) timeRuleType | Time rule type. |
