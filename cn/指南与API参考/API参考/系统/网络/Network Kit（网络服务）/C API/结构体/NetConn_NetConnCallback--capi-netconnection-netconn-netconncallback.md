---
title: "NetConn_NetConnCallback"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netconnection-netconn-netconncallback
fileName: capi-netconnection-netconn-netconncallback
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:33"
---
# NetConn_NetConnCallback

```
typedef struct NetConn_NetConnCallback {...} NetConn_NetConnCallback
```

#### 概述

网络状态监听回调集合，所有回调事件需全部注册，无需关注的回调可以设为空实现。

**起始版本：** 12

**相关模块：** [NetConnection](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netconnection)

**所在头文件：** [net_connection_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-connection-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [OH_NetConn_NetworkAvailable](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-connection-type-h#oh_netconn_networkavailable) onNetworkAvailable | 网络可用回调。 |
| [OH_NetConn_NetCapabilitiesChange](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-connection-type-h#oh_netconn_netcapabilitieschange) onNetCapabilitiesChange | 网络能力集变更回调。 |
| [OH_NetConn_NetConnectionPropertiesChange](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-connection-type-h#oh_netconn_netconnectionpropertieschange) onConnetionProperties | 网络连接属性变更回调。 |
| [OH_NetConn_NetLost](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-connection-type-h#oh_netconn_netlost) onNetLost | 网络断开回调。 |
| [OH_NetConn_NetUnavailable](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-connection-type-h#oh_netconn_netunavailable) onNetUnavailable | 网络不可用回调，在指定的超时时间内网络未激活时触发该回调，如果未设置超时时间则不会触发该回调。 |
| [OH_NetConn_NetBlockStatusChange](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-connection-type-h#oh_netconn_netblockstatuschange) onNetBlockStatusChange | 网络阻塞状态变更回调。 |
