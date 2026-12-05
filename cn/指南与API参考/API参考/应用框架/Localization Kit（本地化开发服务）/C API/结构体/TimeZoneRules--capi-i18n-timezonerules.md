---
title: "TimeZoneRules"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-i18n-timezonerules
fileName: capi-i18n-timezonerules
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Localization Kit（本地化开发服务） > C API > 结构体"
updated: "2026-11-30 07:21:43"
---
# TimeZoneRules

```
typedef struct TimeZoneRules {...} TimeZoneRules
```

#### 概述

完整的时区规则，包括起始时区规则、起始时间戳数组定义的时区规则和每年生效的时区规则，能够全面描述时区的历史和未来规则。

**起始版本：** 22

**相关模块：** [i18n](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-i18n)

**所在头文件：** [timezone.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-timezone-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [InitialTimeZoneRule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-i18n-initialtimezonerule) initial | 起始时区规则。 |
| [TimeArrayTimeZoneRule*](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-i18n-timearraytimezonerule) timeArrayRules | 起始时间戳数组定义的时区规则数组。 |
| [AnnualTimeZoneRule*](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-i18n-annualtimezonerule) annualRules | 每年生效的时区规则数组。 |
| size_t numTimeArrayRules | 起始时间戳数组定义的时区规则数组的大小。 |
| size_t numAnnualRules | 每年生效的时区规则数组的大小。 |
