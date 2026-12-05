---
title: "NetConn_NetCapabilities"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netconnection-netconn-netcapabilities
fileName: capi-netconnection-netconn-netcapabilities
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:11"
---
# NetConn_NetCapabilities

```
typedef struct NetConn_NetCapabilities {...} NetConn_NetCapabilities
```

#### 概述

网络能力集。

**起始版本：** 11

**相关模块：** [NetConnection](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netconnection)

**所在头文件：** [net_connection_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-connection-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t linkUpBandwidthKbps | 上行带宽。 |
| uint32_t linkDownBandwidthKbps | 下行带宽。 |
| [NetConn_NetCap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-connection-type-h#netconn_netcap) netCaps[[NETCONN_MAX_CAP_SIZE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-connection-type-h#宏定义)] | 网络能力列表。 |
| int32_t netCapsSize | 网络能力列表的实际size。 |
| [NetConn_NetBearerType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-connection-type-h#netconn_netbearertype) bearerTypes[[NETCONN_MAX_BEARER_TYPE_SIZE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-connection-type-h#宏定义)] | 承载类型列表。 |
| int32_t bearerTypesSize | 承载类型列表的实际size。 |
