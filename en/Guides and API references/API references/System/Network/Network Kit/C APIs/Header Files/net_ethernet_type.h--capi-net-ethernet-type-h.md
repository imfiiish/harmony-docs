---
title: "net_ethernet_type.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-ethernet-type-h
fileName: capi-net-ethernet-type-h
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:41"
---
# net_ethernet_type.h

#### Overview

Defines the data structures for the C APIs of the Ethernet NIC module.

**File to include:** <network/netmanager_ext/net_ethernet_type.h>

**Library:** libnet_ethernet.so

**System capability:** SystemCapability.Communication.NetManager.Ethernet

**Since:** 26.0.0

**Related module:** [NetEthernet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [Ethernet_MacAddressInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet-ethernet-macaddressinfo) | Ethernet_MacAddressInfo | Defines the MAC address information of an Ethernet NIC. |
| [Ethernet_MacAddrInfoList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet-ethernet-macaddrinfolist) | Ethernet_MacAddrInfoList | Defines a list of MAC address information of Ethernet NICs. |
| [Ethernet_NetAddr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet-ethernet-netaddr) | Ethernet_NetAddr | Defines a network address. |
| [Ethernet_NetAddrInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet-ethernet-netaddrinfo) | Ethernet_NetAddrInfo | Defines the network address information of an Ethernet NIC, including the NIC name and network address information. |
| [Ethernet_NetAddrList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet-ethernet-netaddrlist) | Ethernet_NetAddrList | Defines a list of network addresses of Ethernet NICs. |

#### Macros

| Name | Description |
| --- | --- |
| ETHERNET_MAX_NET_SIZE 32 | Maximum number of Ethernet NIC connections. **Since:** 26.0.0 |
| ETHERNET_MAX_STR_LEN 256 | Maximum length of the MAC address and IP address of an Ethernet NIC. **Since:** 26.0.0 |
