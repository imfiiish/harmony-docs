---
title: "OH_TrafficFilter_PacketDecision"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetdecision
fileName: capi-trafficfilter-oh-trafficfilter-packetdecision
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# OH_TrafficFilter_PacketDecision

```
typedef enum OH_TrafficFilter_PacketDecision {...} OH_TrafficFilter_PacketDecision
```

#### 概述

报文处理决策类型。

**起始版本：** 26.0.1

**相关模块：** [TrafficFilter](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter)

**所在头文件：** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### 汇总

#### 枚举项

| 名称 | 说明 |
| --- | --- |
| OH_TRAFFICFILTER_DECISION_ACCEPT = 0 | 接受报文。 |
| OH_TRAFFICFILTER_DECISION_DROP | 丢弃报文。 |
