---
title: "Ethernet_MacAddrInfoList"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet-ethernet-macaddrinfolist
fileName: capi-netethernet-ethernet-macaddrinfolist
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Ethernet_MacAddrInfoList

```
typedef struct Ethernet_MacAddrInfoList {...} Ethernet_MacAddrInfoList
```

#### Overview

Defines the Ethernet NIC MAC address information list.

**Since:** 26.0.0

**Related module:** [NetEthernet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet)

**File to include:** [net_ethernet_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-ethernet-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Ethernet_MacAddressInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet-ethernet-macaddressinfo) macInfoList[ETHERNET_MAX_NET_SIZE] | List of MAC addresses of the Ethernet NIC. |
| int32_t macInfoListSize | Actual size of the **macInfoList** array. |
