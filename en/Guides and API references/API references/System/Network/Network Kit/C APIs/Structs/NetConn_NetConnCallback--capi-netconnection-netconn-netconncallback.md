---
title: "NetConn_NetConnCallback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-netconncallback
fileName: capi-netconnection-netconn-netconncallback
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:38"
---
# NetConn_NetConnCallback

```
typedef struct NetConn_NetConnCallback {...} NetConn_NetConnCallback
```

#### Overview

Defines a struct for the network status listener callback collection. All callback events must be registered; those not requiring attention can be set to empty.

**Since**: 12

**Related module**: [NetConnection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection)

**Header file**: [net_connection_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_NetConn_NetworkAvailable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#oh_netconn_networkavailable) onNetworkAvailable | Callback invoked when the network is available. |
| [OH_NetConn_NetCapabilitiesChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#oh_netconn_netcapabilitieschange) onNetCapabilitiesChange | Callback invoked when the network capabilities change. |
| [OH_NetConn_NetConnectionPropertiesChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#oh_netconn_netconnectionpropertieschange) onConnetionProperties | Callback invoked when network connection properties change. |
| [OH_NetConn_NetLost](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#oh_netconn_netlost) onNetLost | Callback invoked when the network is disconnected. |
| [OH_NetConn_NetUnavailable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#oh_netconn_netunavailable) onNetUnavailable | Callback for the network unavailable event. This callback is triggered when the network is not activated within the specified timeout period. If no timeout period is set, this callback will not be triggered. |
| [OH_NetConn_NetBlockStatusChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h#oh_netconn_netblockstatuschange) onNetBlockStatusChange | Callback invoked when the network blocking status changes. |
