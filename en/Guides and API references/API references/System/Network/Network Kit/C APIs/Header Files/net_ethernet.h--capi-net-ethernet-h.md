---
title: "net_ethernet.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-ethernet-h
fileName: capi-net-ethernet-h
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:41"
---
# net_ethernet.h

#### Overview

Provides C APIs for the Ethernet NIC module.

**File to include:** <network/netmanager_ext/net_ethernet.h>

**Library:** libnet_ethernet.so

**System capability:** SystemCapability.Communication.NetManager.Ethernet

**Since:** 26.0.0

**Related module:** [NetEthernet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [int32_t OH_Ethernet_GetMacAddress(Ethernet_MacAddrInfoList *macAddrList)](#oh_ethernet_getmacaddress) | Obtains the MAC address list of the Ethernet NIC. |
| [int32_t OH_Ethernet_GetNetAddress(Ethernet_NetAddrList *netAddrList)](#oh_ethernet_getnetaddress) | Obtains the IP address list of the Ethernet NIC. |

#### Function Description

#### OH_Ethernet_GetMacAddress()

```
int32_t OH_Ethernet_GetMacAddress(Ethernet_MacAddrInfoList *macAddrList)
```

**Description**

Obtains the MAC address list of the Ethernet NIC.

**System capability:** SystemCapability.Communication.NetManager.Ethernet

**Required permissions:** ohos.permission.GET_ETHERNET_LOCAL_MAC

**Since:** 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [Ethernet_MacAddrInfoList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet-ethernet-macaddrinfolist) *macAddrList | Pointer to the MAC address list of the Ethernet NIC. |

**Return**

| Type | Description |
| --- | --- |
| int32_t | Result code. 0 - success. 201 - permission denied. 2200001 - invalid parameter. 2200002 - failed to connect to the service. 2201005 - device information does not exist. |

#### OH_Ethernet_GetNetAddress()

```
int32_t OH_Ethernet_GetNetAddress(Ethernet_NetAddrList *netAddrList)
```

**Description**

Obtains the IP address list of the Ethernet NIC.

**System capability:** SystemCapability.Communication.NetManager.Ethernet

**Required permissions:** ohos.permission.GET_NETWORK_INFO

**Since:** 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [Ethernet_NetAddrList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netethernet-ethernet-netaddrlist) *netAddrList | Pointer to the IP address list of the Ethernet NIC. |

**Return**

| Type | Description |
| --- | --- |
| int32_t | Result code. 0 - success. 201 - permission denied. 2200001 - invalid parameter. 2200002 - failed to connect to the service. 2201005 - device information does not exist. |
