---
title: "NetConn_Route"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netconnection-netconn-route
fileName: capi-netconnection-netconn-route
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:17"
---
# NetConn_Route

```
typedef struct NetConn_Route {...} NetConn_Route
```

#### 概述

路由配置信息。

**起始版本：** 11

**相关模块：** [NetConnection](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netconnection)

**所在头文件：** [net_connection_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-connection-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char iface[[NETCONN_MAX_STR_LEN]](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-connection-type-h#宏定义) | 网络接口 |
| [NetConn_NetAddr](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netconnection-netconn-netaddr) destination | 目标地址 |
| [NetConn_NetAddr](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netconnection-netconn-netaddr) gateway | 网关地址 |
| int32_t hasGateway | 是否存在网关 |
| int32_t isDefaultRoute | 是否是默认路由 |
