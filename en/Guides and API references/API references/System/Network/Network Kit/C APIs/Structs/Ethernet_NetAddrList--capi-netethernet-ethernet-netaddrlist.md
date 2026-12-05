---
title: "Ethernet_NetAddrList"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet-ethernet-netaddrlist
fileName: capi-netethernet-ethernet-netaddrlist
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Ethernet_NetAddrList

```
typedef struct Ethernet_NetAddrList {...} Ethernet_NetAddrList
```

#### Overview

Defines the Ethernet network address list.

**Since:** 26.0.0

**Related module:** [NetEthernet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet)

**Header file:** [net_ethernet_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-ethernet-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Ethernet_NetAddrInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet-ethernet-netaddrinfo) netAddrList[ETHERNET_MAX_NET_SIZE] | Ethernet network address list. |
| int32_t netAddrListSize | Actual size of **netAddrList**. |
