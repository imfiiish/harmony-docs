---
title: "Rcp_ProxyConfiguration"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___proxy_configuration
fileName: _rcp___proxy_configuration
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Rcp_ProxyConfiguration

#### 概述

代理配置。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Rcp_ProxyType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_proxytype) [proxyType](#proxytype) | 区分请求使用的代理类型。 |
| [Rcp_WebProxy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___web_proxy) [customProxy](#customproxy) | 自定义代理配置，参见[Rcp_WebProxy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___web_proxy)。 |

#### 结构体成员变量说明

#### customProxy

```
Rcp_WebProxy Rcp_ProxyConfiguration::customProxy
```

**描述**

自定义代理配置，参见[Rcp_WebProxy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___web_proxy)。

#### proxyType

```
Rcp_ProxyType Rcp_ProxyConfiguration::proxyType
```

**描述**

区分请求使用的代理类型。
