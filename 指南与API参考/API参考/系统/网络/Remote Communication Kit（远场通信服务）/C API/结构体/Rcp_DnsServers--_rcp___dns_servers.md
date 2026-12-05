---
title: "Rcp_DnsServers"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___dns_servers
fileName: _rcp___dns_servers
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Rcp_DnsServers

#### 概述

DNS服务器。[Rcp_DnsConfiguration.dnsRules](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___dns_configuration#dnsrules)中的类型之一。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Rcp_IpAndPort](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___ip_and_port) [ipAndPort](#ipandport) | IP和端口。 |
| struct [Rcp_DnsServers](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___dns_servers) * [next](#next) | 链式存储。指向下一个[Rcp_DnsServers](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___dns_servers)的指针。 |

#### 结构体成员变量说明

#### ipAndPort

```
Rcp_IpAndPort Rcp_DnsServers::ipAndPort
```

**描述**

IP和端口。

#### next

```
struct Rcp_DnsServers* Rcp_DnsServers::next
```

**描述**

链式存储。指向下一个[Rcp_DnsServers](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___dns_servers)的指针。
