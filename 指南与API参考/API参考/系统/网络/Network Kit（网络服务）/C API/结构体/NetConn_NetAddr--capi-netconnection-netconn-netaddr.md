---
title: "NetConn_NetAddr"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netconnection-netconn-netaddr
fileName: capi-netconnection-netconn-netaddr
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:13"
---
# NetConn_NetAddr

```
typedef struct NetConn_NetAddr {...} NetConn_NetAddr
```

#### 概述

网络地址。

**起始版本：** 11

**相关模块：** [NetConnection](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netconnection)

**所在头文件：** [net_connection_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-connection-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint8_t family | 网络地址族。 |
| uint8_t prefixlen | 前缀长度。 |
| uint8_t port | 端口号。 |
| char address[[NETCONN_MAX_STR_LEN]](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-connection-type-h#宏定义) | 地址。 |
