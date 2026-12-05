---
title: "OH_TrafficFilter_PacketCopyMode"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetcopymode
fileName: capi-trafficfilter-oh-trafficfilter-packetcopymode
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# OH_TrafficFilter_PacketCopyMode

```
typedef enum OH_TrafficFilter_PacketCopyMode {...} OH_TrafficFilter_PacketCopyMode
```

#### 概述

报文复制模式枚举。

**起始版本：** 26.0.1

**相关模块：** [TrafficFilter](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter)

**所在头文件：** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### 汇总

#### 枚举项

| 名称 | 说明 |
| --- | --- |
| OH_TRAFFICFILTER_COPY_MODE_META = 0 | 仅复制元数据（不复制报文数据）。 |
| OH_TRAFFICFILTER_COPY_MODE_HEADER = 1 | 仅复制报文头部（由packetCopyLen指定）。 |
| OH_TRAFFICFILTER_COPY_MODE_FULL = 2 | 复制整个报文。 |
| OH_TRAFFICFILTER_COPY_MODE_MAXLEN = 3 | 复制指定最大长度的报文。 |
