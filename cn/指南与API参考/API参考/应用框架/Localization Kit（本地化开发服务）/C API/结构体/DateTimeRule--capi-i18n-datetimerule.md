---
title: "DateTimeRule"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-i18n-datetimerule
fileName: capi-i18n-datetimerule
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Localization Kit（本地化开发服务） > C API > 结构体"
updated: "2026-11-30 07:20:56"
---
# DateTimeRule

```
typedef struct DateTimeRule {...} DateTimeRule
```

#### 概述

时间日期规则。

**起始版本：** 22

**相关模块：** [i18n](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-i18n)

**所在头文件：** [timezone.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-timezone-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t month | 月份。月份从0开始计数，0表示一月。 |
| int32_t dayOfMonth | 当月的第几天。 |
| int32_t dayOfWeek | 当周的第几天。 |
| int32_t weekInMonth | 当月的第几周。 |
| int32_t millisInDay | 从当天凌晨0点开始到当前时间的毫秒值。 |
| [DateRuleType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-timezone-h#dateruletype) dateRuleType | 日期规则类型。 |
| [TimeRuleType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-timezone-h#timeruletype) timeRuleType | 时间规则类型。 |
