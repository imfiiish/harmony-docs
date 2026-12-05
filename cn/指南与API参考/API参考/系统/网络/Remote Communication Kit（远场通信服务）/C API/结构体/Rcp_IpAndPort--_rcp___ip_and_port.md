---
title: "Rcp_IpAndPort"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___ip_and_port
fileName: _rcp___ip_and_port
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Rcp_IpAndPort

#### 概述

该接口用在[Rcp_DnsServers](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___dns_servers)中，表示一个DNS服务器的地址和端口。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char [ip](#ip) [[RCP_IP_MAX_LEN](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_ip_max_len)] | IPv4或IPv6地址。 |
| uint16_t [port](#port) | 表示端口。取值范围：[0, 65535]。 |

#### 结构体成员变量说明

#### ip

```
char Rcp_IpAndPort::ip[RCP_IP_MAX_LEN]
```

**描述**

IPv4或IPv6地址。

#### port

```
uint16_t Rcp_IpAndPort::port
```

**描述**

表示端口。取值范围：[0, 65535]。
