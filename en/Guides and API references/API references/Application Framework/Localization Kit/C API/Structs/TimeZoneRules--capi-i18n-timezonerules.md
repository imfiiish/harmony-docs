---
title: "TimeZoneRules"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-i18n-timezonerules
fileName: capi-i18n-timezonerules
lang: en
section: "Guides and API references > API references > Application Framework > Localization Kit > C API > Structs"
updated: "2026-12-02 11:58:16"
---
# TimeZoneRules

```
typedef struct TimeZoneRules {...} TimeZoneRules
```

#### Overview

A complete time zone rule includes the start time zone rule, time zone rule defined by the start timestamp array, and time zone rule that takes effect every year. It can comprehensively describe both the historical and future rules of a time zone.

**Since**: 22

**Related module**: [i18n](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-i18n)

**Header file**: [timezone.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-timezone-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [InitialTimeZoneRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-i18n-initialtimezonerule) initial | Start time zone rule. |
| [TimeArrayTimeZoneRule*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-i18n-timearraytimezonerule) timeArrayRules | Time zone rule array defined by the start timestamp array. |
| [AnnualTimeZoneRule*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-i18n-annualtimezonerule) annualRules | Time zone rule array that takes effect annually. |
| size_t numTimeArrayRules | Size of the time zone rule array defined by the start timestamp array. |
| size_t numAnnualRules | Size of the time zone rule array that takes effect annually. |
