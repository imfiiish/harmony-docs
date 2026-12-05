---
title: "TimeZoneRuleQuery"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-i18n-timezonerulequery
fileName: capi-i18n-timezonerulequery
lang: en
section: "Guides and API references > API references > Application Framework > Localization Kit > C API > Structs"
updated: "2026-12-02 11:58:22"
---
# TimeZoneRuleQuery

```
typedef struct TimeZoneRuleQuery {...} TimeZoneRuleQuery
```

#### Overview

Used to input the query information and receive the query result.

**Since**: 22

**Related module**: [i18n](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-i18n)

**Header file**: [timezone.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-timezone-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| double base | Reference time for the query, in milliseconds. The value is Unix timestamp. |
| int32_t prevRawOffset | Previous raw offset of the time zone, in milliseconds. |
| int32_t prevDSTSavings | Previous daylight saving time offset, in milliseconds. |
| bool inclusive | Whether the query result contains the base time. The value **true** indicates that the query result contains the base time. The value **false** indicates the opposite. |
| double result | Query result, in milliseconds. The value is Unix timestamp. |
