---
title: "NetConn_NetHandleList"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netconnection-netconn-nethandlelist
fileName: capi-netconnection-netconn-nethandlelist
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:29"
---
# NetConn_NetHandleList

```
typedef struct NetConn_NetHandleList {...} NetConn_NetHandleList
```

#### 概述

网络列表。

**起始版本：** 11

**相关模块：** [NetConnection](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netconnection)

**所在头文件：** [net_connection_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-connection-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [NetConn_NetHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netconnection-netconn-nethandle) netHandles[[NETCONN_MAX_NET_SIZE]](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-connection-type-h#宏定义) | netHandle列表。 |
| int32_t netHandleListSize | netHandleList的实际大小。 |
