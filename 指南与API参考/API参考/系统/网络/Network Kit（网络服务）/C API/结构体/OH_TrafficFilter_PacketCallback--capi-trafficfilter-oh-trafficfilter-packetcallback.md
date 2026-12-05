---
title: "OH_TrafficFilter_PacketCallback"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetcallback
fileName: capi-trafficfilter-oh-trafficfilter-packetcallback
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# OH_TrafficFilter_PacketCallback

```
typedef OH_TrafficFilter_PacketDecision (*OH_TrafficFilter_PacketCallback)(
    const OH_TrafficFilter_PacketDesc* packet,
    void* userData
)
```

#### 概述

报文回调函数类型。

**起始版本：** 26.0.1

**相关模块：** [TrafficFilter](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter)

**所在头文件：** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### 汇总

#### 参数

| 名称 | 描述 |
| --- | --- |
| [const OH_TrafficFilter_PacketDesc](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetdesc)* packet | 报文描述符。 |
| void* userData | 用户数据。 |

#### 返回

| 类型 | 说明 |
| --- | --- |
| [OH_TrafficFilter_PacketDecision](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetdecision) | 报文处理决策（接受或丢弃）。 |
