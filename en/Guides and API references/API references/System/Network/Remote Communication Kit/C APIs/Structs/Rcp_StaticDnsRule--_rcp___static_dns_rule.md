---
title: "Rcp_StaticDnsRule"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___static_dns_rule
fileName: _rcp___static_dns_rule
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_StaticDnsRule

#### Overview

Static DNS rule.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_StaticDnsRuleItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___static_dns_rule_item) [staticDnsRule](#staticdnsrule) | Single static DNS rule. |
| struct [Rcp_StaticDnsRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___static_dns_rule) * [next](#next) | Pointer to the next [Rcp_StaticDnsRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___static_dns_rule) in the data chain. |

#### Struct Member Variable Description

#### next

```
struct Rcp_StaticDnsRule* Rcp_StaticDnsRule::next
```

**Description**

Pointer to the next [Rcp_StaticDnsRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___static_dns_rule) in the data chain.

#### staticDnsRule

```
Rcp_StaticDnsRuleItem Rcp_StaticDnsRule::staticDnsRule
```

**Description**

Single static DNS rule.
