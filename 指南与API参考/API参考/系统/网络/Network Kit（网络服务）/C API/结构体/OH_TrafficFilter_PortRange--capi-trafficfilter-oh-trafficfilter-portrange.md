---
title: "OH_TrafficFilter_PortRange"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-portrange
fileName: capi-trafficfilter-oh-trafficfilter-portrange
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# OH_TrafficFilter_PortRange

```
typedef struct OH_TrafficFilter_PortRange {...} OH_TrafficFilter_PortRange
```

#### 概述

范围匹配的端口匹配值。

**起始版本：** 26.0.0

**相关模块：** [TrafficFilter](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter)

**所在头文件：** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint16_t startPort | 范围的起始端口。 **起始版本：** 26.0.0 |
| uint16_t endPort | 范围的结束端口。 **起始版本：** 26.0.0 |
