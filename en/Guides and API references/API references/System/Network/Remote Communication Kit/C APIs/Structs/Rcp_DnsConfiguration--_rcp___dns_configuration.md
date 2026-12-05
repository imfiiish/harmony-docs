---
title: "Rcp_DnsConfiguration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_configuration
fileName: _rcp___dns_configuration
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:40"
---
# Rcp_DnsConfiguration

#### Overview

DNS resolution configuration.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_DnsRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_rule) * [dnsRules](#dnsrules) | DNS rule configuration. |
| [Rcp_DnsOverHttps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_over_https) [dnsOverHttps](#dnsoverhttps) | DOH configuration. |

#### Struct Member Variable Description

#### dnsOverHttps

```
Rcp_DnsOverHttps Rcp_DnsConfiguration::dnsOverHttps
```

**Description**

DOH configuration.

#### dnsRules

```
Rcp_DnsRule* Rcp_DnsConfiguration::dnsRules
```

**Description**

DNS rule configuration.

[Rcp_DnsServers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_servers): A specified DNS server is preferentially used to resolve the host name.

[Rcp_StaticDnsRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___static_dns_rule): If the host name is matched, a specified address is used preferentially.

[Rcp_DynamicDnsRuleFunction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_dynamicdnsrulefunction): The address returned by the function is used preferentially.
