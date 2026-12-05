---
title: "Rcp_IpAndPort"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___ip_and_port
fileName: _rcp___ip_and_port
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_IpAndPort

#### Overview

IP address and port number of a DNS server, which will be used in [Rcp_DnsServers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___dns_servers).

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char [ip](#ip) [[RCP_IP_MAX_LEN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_ip_max_len)] | IPv4 or IPv6 address. |
| uint16_t [port](#port) | Port number. The value range is [0, 65535]. |

#### Struct Member Variable Description

#### ip

```
char Rcp_IpAndPort::ip[RCP_IP_MAX_LEN]
```

**Description**

IPv4 or IPv6 address.

#### port

```
uint16_t Rcp_IpAndPort::port
```

**Description**

Port number. The value range is [0, 65535].
