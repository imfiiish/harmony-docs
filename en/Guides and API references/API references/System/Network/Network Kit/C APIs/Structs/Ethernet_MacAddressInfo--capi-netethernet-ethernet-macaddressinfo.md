---
title: "Ethernet_MacAddressInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet-ethernet-macaddressinfo
fileName: capi-netethernet-ethernet-macaddressinfo
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Ethernet_MacAddressInfo

```
typedef struct Ethernet_MacAddressInfo {...} Ethernet_MacAddressInfo
```

#### Overview

Defines the MAC address information of an Ethernet NIC.

**Since:** 26.0.0

**Related module:** [NetEthernet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet)

**File to include:** [net_ethernet_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-ethernet-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char ifaceName[ETHERNET_MAX_STR_LEN] | Name of the Ethernet NIC. |
| char macAddr[ETHERNET_MAX_STR_LEN] | MAC address of the Ethernet NIC. |
