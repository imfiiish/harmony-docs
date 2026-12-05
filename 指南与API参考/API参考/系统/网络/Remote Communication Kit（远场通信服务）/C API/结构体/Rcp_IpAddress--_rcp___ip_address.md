---
title: "Rcp_IpAddress"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___ip_address
fileName: _rcp___ip_address
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Rcp_IpAddress

#### 概述

指定静态DNS规则使用的IP地址组。用于[Rcp_StaticDnsRuleItem](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___static_dns_rule_item)。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char [ipAddress](#ipaddress) [[RCP_IP_MAX_LEN](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_ip_max_len)] | IP地址。 |
| struct [Rcp_IpAddress](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___ip_address) * [next](#next) | 链式存储。指向下一个[Rcp_IpAddress](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___ip_address)。 |

#### 结构体成员变量说明

#### ipAddress

```
char Rcp_IpAddress::ipAddress[RCP_IP_MAX_LEN]
```

**描述**

ip地址。

#### next

```
struct Rcp_IpAddress* Rcp_IpAddress::next
```

**描述**

链式存储。指向下一个[Rcp_IpAddress](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___ip_address)。
