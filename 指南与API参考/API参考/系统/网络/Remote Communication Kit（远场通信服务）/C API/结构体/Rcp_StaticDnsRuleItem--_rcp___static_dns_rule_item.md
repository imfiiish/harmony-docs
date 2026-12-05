---
title: "Rcp_StaticDnsRuleItem"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___static_dns_rule_item
fileName: _rcp___static_dns_rule_item
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Rcp_StaticDnsRuleItem

#### 概述

描述单个静态DNS规则。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char [host](#host) [[RCP_HOST_MAX_LEN](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_host_max_len)] | 主机名。 |
| uint16_t [port](#port) | 端口号。范围： [0, 65535]。 |
| [Rcp_IpAddress](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___ip_address) * [ipAddresses](#ipaddresses) | 表示[Rcp_StaticDnsRuleItem.host](#host)对应的IP地址。 |

#### 结构体成员变量说明

#### host

```
char Rcp_StaticDnsRuleItem::host[RCP_HOST_MAX_LEN]
```

**描述**

主机名。

#### ipAddresses

```
Rcp_IpAddress* Rcp_StaticDnsRuleItem::ipAddresses
```

**描述**

表示[Rcp_StaticDnsRuleItem.host](#host)对应的IP地址。

#### port

```
uint16_t Rcp_StaticDnsRuleItem::port
```

**描述**

端口号。范围： [0, 65535]。
