---
title: "Rcp_ConnectionConfiguration"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___connection_configuration
fileName: _rcp___connection_configuration
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:21"
---
# Rcp_ConnectionConfiguration

#### 概述

连接配置。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| long [maxConnectionsPerHost](#maxconnectionsperhost) | 每台主机的最大连接数。 取值范围：1~2147483647。 默认值：6。 |
| long [maxTotalConnections](#maxtotalconnections) | 最大总连接数。 取值范围：1~2147483647。 默认值为 64。 |
| long [maxCacheConnections](#maxcacheconnections) | 最大缓存连接数。 取值范围：1~2147483647。 默认值为 64。 |

#### 结构体成员变量说明

#### maxCacheConnections

```
long Rcp_ConnectionConfiguration::maxCacheConnections
```

**描述**

最大缓存连接数。

#### maxConnectionsPerHost

```
long Rcp_ConnectionConfiguration::maxConnectionsPerHost
```

**描述**

每台主机的最大连接数。

#### maxTotalConnections

```
long Rcp_ConnectionConfiguration::maxTotalConnections
```

**描述**

最大总连接数。范围由long决定。
