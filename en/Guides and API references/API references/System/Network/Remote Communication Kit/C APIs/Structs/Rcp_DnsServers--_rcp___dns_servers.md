---
title: "Rcp_DnsServers"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_servers
fileName: _rcp___dns_servers
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Rcp_DnsServers

#### Overview

DNS server, which is one of the types defined in [Rcp_DnsConfiguration.dnsRules](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_configuration#dnsrules).

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_IpAndPort](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___ip_and_port) [ipAndPort](#ipandport) | IP address and port number. |
| struct [Rcp_DnsServers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_servers) * [next](#next) | Pointer to the next [Rcp_DnsServers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_servers) in the data chain. |

#### Struct Member Variable Description

#### ipAndPort

```
Rcp_IpAndPort Rcp_DnsServers::ipAndPort
```

**Description**

IP address and port number.

#### next

```
struct Rcp_DnsServers* Rcp_DnsServers::next
```

**Description**

Pointer to the next [Rcp_DnsServers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_servers) in the data chain.
