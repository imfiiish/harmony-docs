---
title: "Rcp_WebProxy"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___web_proxy
fileName: _rcp___web_proxy
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Rcp_WebProxy

#### 概述

自定义代理配置。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| const char * [url](#url) | 代理服务器的URL。如果您没有明确设置端口，则端口将为1080。 |
| [Rcp_ProxyTunnelMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_proxytunnelmode) [createTunnel](#createtunnel) | 用于控制何时创建代理隧道。 |
| [Rcp_Exclusions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___exclusions) [exclusions](#exclusions) | 如果[Rcp_Request.url](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___request#url)匹配[Rcp_Exclusions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___exclusions)规则，则[Rcp_Request](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___request)将不使用代理。 |
| [Rcp_SecurityConfiguration](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___security_configuration) [securityConfiguration](#securityconfiguration) | 代理中的[Rcp_SecurityConfiguration](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___security_configuration)。 |

#### 结构体成员变量说明

#### createTunnel

```
Rcp_ProxyTunnelMode Rcp_WebProxy::createTunnel
```

**描述**

用于控制何时创建代理隧道。

#### exclusions

```
Rcp_Exclusions Rcp_WebProxy::exclusions
```

**描述**

如果[Rcp_Request.url](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___request#url)匹配[Rcp_Exclusions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___exclusions)规则，则[Rcp_Request](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___request)将不使用代理。

#### securityConfiguration

```
Rcp_SecurityConfiguration Rcp_WebProxy::securityConfiguration
```

**描述**

代理中的[Rcp_SecurityConfiguration](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___security_configuration)。

#### url

```
const char* Rcp_WebProxy::url
```

**描述**

代理服务器的URL。如果您没有明确设置端口，则端口将为1080。
