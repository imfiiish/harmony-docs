---
title: "Rcp_QuicIpAddress"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_ipaddress
fileName: _rcp___quic_ipaddress
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_QuicIpAddress

#### Overview

Data structure used to store IP addresses.

**Since:** 26.0.0

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp_quic.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_quic_h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char [ip](#ip) [[RCP_QUIC_IP_MAX_LEN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_quic_ip_max_len)] | Used to store IP addresses. The length cannot exceed 40 bytes. |

#### Struct Member Variable Description

#### ip

```
char Rcp_QuicIpAddress::ip[RCP_QUIC_IP_MAX_LEN]
```

**Description**

Used to store IP addresses. The length cannot exceed 40 bytes.
