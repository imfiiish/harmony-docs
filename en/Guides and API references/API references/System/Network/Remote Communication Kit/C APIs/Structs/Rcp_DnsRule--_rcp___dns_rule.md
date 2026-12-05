---
title: "Rcp_DnsRule"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_rule
fileName: _rcp___dns_rule
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Rcp_DnsRule

#### Overview

DNS rule configuration.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_DnsRuleType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_dnsruletype) [type](#type) | Data type used in the union structure. |
| union { [Rcp_DnsServers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_servers) * [dnsServers](#dnsservers); [Rcp_StaticDnsRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___static_dns_rule) * [staticDnsRule](#staticdnsrule); [Rcp_DynamicDnsRuleFunction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_dynamicdnsrulefunction) [dynamicDnsRule](#dynamicdnsrule); } data | **dnsServers**: DNS server. **staticDnsRule**: static DNS rule. **dynamicDnsRule**: dynamic DNS rule. |

#### Struct Member Variable Description

#### dnsServers

```
Rcp_DnsServers* Rcp_DnsRule::dnsServers
```

**Description**

DNS server.

#### dynamicDnsRule

```
Rcp_DynamicDnsRuleFunction Rcp_DnsRule::dynamicDnsRule
```

**Description**

Dynamic DNS rule.

#### staticDnsRule

```
Rcp_StaticDnsRule* Rcp_DnsRule::staticDnsRule
```

**Description**

Static DNS rule.

#### type

```
Rcp_DnsRuleType Rcp_DnsRule::type
```

**Description**

Data type used in the union structure.
