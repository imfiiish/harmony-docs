---
title: "InitialTimeZoneRule"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-i18n-initialtimezonerule
fileName: capi-i18n-initialtimezonerule
lang: en
section: "Guides and API references > API references > Application Framework > Localization Kit > C API > Structs"
updated: "2026-12-02 11:57:57"
---
# InitialTimeZoneRule

```
typedef struct InitialTimeZoneRule {...} InitialTimeZoneRule
```

#### Overview

Start time zone rule.

**Since**: 22

**Related module**: [i18n](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-i18n)

**Header file**: [timezone.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-timezone-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t rawOffset | Raw offset of the time zone, in milliseconds. |
| int32_t dstSavings | Daylight saving time offset, in milliseconds. |
