---
title: "TimeArrayTimeZoneRule"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-i18n-timearraytimezonerule
fileName: capi-i18n-timearraytimezonerule
lang: en
section: "Guides and API references > API references > Application Framework > Localization Kit > C API > Structs"
updated: "2026-12-02 11:58:04"
---
# TimeArrayTimeZoneRule

```
typedef struct TimeArrayTimeZoneRule {...} TimeArrayTimeZoneRule
```

#### Overview

Time zone rule defined by the start timestamp array.

**Since**: 22

**Related module**: [i18n](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-i18n)

**Header file**: [timezone.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-timezone-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char* name | Name of the time zone rule. |
| int32_t rawOffset | Raw offset of the time zone, in milliseconds. |
| int32_t dstSavings | Daylight saving time offset, in milliseconds. |
| double* startTimes | Array of start timestamps when the rule takes effect. The timestamp unit is milliseconds. |
| int32_t numStartTimes | Size of the start timestamp array of the rule. |
| [TimeRuleType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-timezone-h#timeruletype) timeRuleType | Time rule type. |
