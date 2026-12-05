---
title: "Rcp_IpAddress"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___ip_address
fileName: _rcp___ip_address
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_IpAddress

#### Overview

IP address group used by the static DNS rule [Rcp_StaticDnsRuleItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___static_dns_rule_item).

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char [ipAddress](#ipaddress) [[RCP_IP_MAX_LEN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_ip_max_len)] | IP address. |
| struct [Rcp_IpAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___ip_address) * [next](#next) | Pointer to the next [Rcp_IpAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___ip_address) in the data chain. |

#### Struct Member Variable Description

#### ipAddress

```
char Rcp_IpAddress::ipAddress[RCP_IP_MAX_LEN]
```

**Description**

IP address.

#### next

```
struct Rcp_IpAddress* Rcp_IpAddress::next
```

**Description**

Pointer to the next [Rcp_IpAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___ip_address) in the data chain.
