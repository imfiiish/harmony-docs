---
title: "InitialTimeZoneRule"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-i18n-initialtimezonerule
fileName: capi-i18n-initialtimezonerule
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Localization Kit（本地化开发服务） > C API > 结构体"
updated: "2026-11-30 07:21:11"
---
# InitialTimeZoneRule

```
typedef struct InitialTimeZoneRule {...} InitialTimeZoneRule
```

#### 概述

起始时区规则。

**起始版本：** 22

**相关模块：** [i18n](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-i18n)

**所在头文件：** [timezone.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-timezone-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t rawOffset | 时区的原始偏移量，单位为毫秒（ms）。 |
| int32_t dstSavings | 夏令时的偏移量，单位为毫秒（ms）。 |
