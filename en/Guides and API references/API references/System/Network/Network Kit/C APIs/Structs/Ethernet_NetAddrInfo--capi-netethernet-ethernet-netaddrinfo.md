---
title: "Ethernet_NetAddrInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet-ethernet-netaddrinfo
fileName: capi-netethernet-ethernet-netaddrinfo
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Ethernet_NetAddrInfo

```
typedef struct Ethernet_NetAddrInfo {...} Ethernet_NetAddrInfo
```

#### Overview

Defines the network address information of an Ethernet NIC, including the NIC name and network address information.

**Since:** 26.0.0

**Related module:** [NetEthernet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet)

**Header file:** [net_ethernet_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-ethernet-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char ifaceName[ETHERNET_MAX_STR_LEN] | Name of the Ethernet NIC. |
| [Ethernet_NetAddr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet-ethernet-netaddr) netAddrInfo[ETHERNET_MAX_NET_SIZE] | Network address. |
| int32_t netAddrInfoSize | Actual size of the network address array. |
