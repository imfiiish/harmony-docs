---
title: "AnnualTimeZoneRule"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-i18n-annualtimezonerule
fileName: capi-i18n-annualtimezonerule
lang: en
section: "Guides and API references > API references > Application Framework > Localization Kit > C API > Structs"
updated: "2026-12-02 11:58:13"
---
# AnnualTimeZoneRule

```
typedef struct AnnualTimeZoneRule {...} AnnualTimeZoneRule
```

#### Overview

Time zone rule that takes effect annually.

**Since**: 22

**Related module**: [i18n](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-i18n)

**Header file**: [timezone.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-timezone-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char* name | Name of the time zone rule. |
| int32_t startYear | Start year when the time zone rule takes effect. |
| int32_t endYear | End year when the time zone rule takes effect. |
| int32_t rawOffset | Raw offset of the time zone, in milliseconds. |
| int32_t dstSavings | Daylight saving time offset, in milliseconds. |
| [DateTimeRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-i18n-datetimerule) dateTimeRule | Rule of time and date. |
