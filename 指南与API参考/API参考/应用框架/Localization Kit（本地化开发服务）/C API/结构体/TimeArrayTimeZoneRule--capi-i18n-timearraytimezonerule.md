---
title: "TimeArrayTimeZoneRule"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-i18n-timearraytimezonerule
fileName: capi-i18n-timearraytimezonerule
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Localization Kit（本地化开发服务） > C API > 结构体"
updated: "2026-11-30 07:21:21"
---
# TimeArrayTimeZoneRule

```
typedef struct TimeArrayTimeZoneRule {...} TimeArrayTimeZoneRule
```

#### 概述

起始时间戳数组定义的时区规则。

**起始版本：** 22

**相关模块：** [i18n](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-i18n)

**所在头文件：** [timezone.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-timezone-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char* name | 时区规则的名称。 |
| int32_t rawOffset | 时区的原始偏移量，单位为毫秒（ms）。 |
| int32_t dstSavings | 夏令时的偏移量，单位为毫秒（ms）。 |
| double* startTimes | 规则生效的起始时间戳数组，起始时间戳单位为毫秒（ms）。 |
| int32_t numStartTimes | 规则生效的起始时间戳数组的大小。 |
| [TimeRuleType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-timezone-h#timeruletype) timeRuleType | 时间规则类型。 |
