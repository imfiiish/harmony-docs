---
title: "Rcp_DnsRule"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___dns_rule
fileName: _rcp___dns_rule
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:35"
---
# Rcp_DnsRule

#### 概述

DNS规则配置。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Rcp_DnsRuleType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_dnsruletype) [type](#type) | 表示union中使用的数据类型。 |
| union { [Rcp_DnsServers](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___dns_servers) * [dnsServers](#dnsservers); [Rcp_StaticDnsRule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___static_dns_rule) * [staticDnsRule](#staticdnsrule); [Rcp_DynamicDnsRuleFunction](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_dynamicdnsrulefunction) [dynamicDnsRule](#dynamicdnsrule); } data | dnsServers：DNS服务器。 staticDnsRule：静态DNS规则。 dynamicDnsRule：动态DNS规则。 |

#### 结构体成员变量说明

#### dnsServers

```
Rcp_DnsServers* Rcp_DnsRule::dnsServers
```

**描述**

DNS服务器。

#### dynamicDnsRule

```
Rcp_DynamicDnsRuleFunction Rcp_DnsRule::dynamicDnsRule
```

**描述**

动态DNS规则。

#### staticDnsRule

```
Rcp_StaticDnsRule* Rcp_DnsRule::staticDnsRule
```

**描述**

静态DNS规则。

#### type

```
Rcp_DnsRuleType Rcp_DnsRule::type
```

**描述**

表示union中使用的数据类型。
