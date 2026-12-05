---
title: "Rcp_StaticDnsRuleItem"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___static_dns_rule_item
fileName: _rcp___static_dns_rule_item
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_StaticDnsRuleItem

#### Overview

Description about a single static DNS rule.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char [host](#host) [[RCP_HOST_MAX_LEN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_host_max_len)] | Host name. |
| uint16_t [port](#port) | Port number. The value range is [0, 65535]. |
| [Rcp_IpAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___ip_address) * [ipAddresses](#ipaddresses) | IP address corresponding to [Rcp_StaticDnsRuleItem.host](#host). |

#### Struct Member Variable Description

#### host

```
char Rcp_StaticDnsRuleItem::host[RCP_HOST_MAX_LEN]
```

**Description**

Host name.

#### ipAddresses

```
Rcp_IpAddress* Rcp_StaticDnsRuleItem::ipAddresses
```

**Description**

IP address corresponding to [Rcp_StaticDnsRuleItem.host](#host).

#### port

```
uint16_t Rcp_StaticDnsRuleItem::port
```

**Description**

Port number. The value range is [0, 65535].
