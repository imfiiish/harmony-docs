---
title: "Ethernet_NetAddr"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet-ethernet-netaddr
fileName: capi-netethernet-ethernet-netaddr
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Ethernet_NetAddr

```
typedef struct Ethernet_NetAddr {...} Ethernet_NetAddr
```

#### Overview

Defines the Network address.

**Since:** 26.0.0

**Related module:** [NetEthernet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet)

**Header file:** [net_ethernet_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-ethernet-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t family | Address family. IPv4 = 1, IPv6 = 2. |
| uint8_t prefixlen | Prefix length. |
| uint16_t port | Port number. |
| char address[ETHERNET_MAX_STR_LEN] | IP address. |
