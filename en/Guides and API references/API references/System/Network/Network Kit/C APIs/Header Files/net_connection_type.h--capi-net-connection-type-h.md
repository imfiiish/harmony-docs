---
title: "net_connection_type.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-type-h
fileName: capi-net-connection-type-h
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:19"
---
# net_connection_type.h

#### Overview

Provides the C APIs of the network connection module for network management.

**File to include**: <network/netmanager/net_connection_type.h>

**Library**: libnet_connection.so

**System capability**: SystemCapability.Communication.NetManager.Core

**Since**: 11

**Related module**: [NetConnection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [NetConn_NetHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-nethandle) | NetConn_NetHandle | Network ID. |
| [NetConn_NetCapabilities](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-netcapabilities) | NetConn_NetCapabilities | Network capabilities. |
| [NetConn_NetAddr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-netaddr) | NetConn_NetAddr | Network address. |
| [NetConn_Route](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-route) | NetConn_Route | Route configuration. |
| [NetConn_HttpProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-httpproxy) | NetConn_HttpProxy | Proxy configuration. |
| [NetConn_ConnectionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-connectionproperties) | NetConn_ConnectionProperties | Network connection properties. |
| [NetConn_NetHandleList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-nethandlelist) | NetConn_NetHandleList | Network list. |
| [NetConn_NetSpecifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-netspecifier) | NetConn_NetSpecifier | Network feature sets. |
| [NetConn_NetConnCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-netconncallback) | NetConn_NetConnCallback | Network status callback. |
| [NetConn_ProbeResultInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-proberesultinfo) | NetConn_ProbeResultInfo | Probe result. |
| [NetConn_TraceRouteOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-tracerouteoption) | NetConn_TraceRouteOption | Network trace route options. |
| [NetConn_TraceRouteInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-tracerouteinfo) | NetConn_TraceRouteInfo | Trace route information. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [NetConn_NetCap](#netconn_netcap) | NetConn_NetCap | Network capabilities. |
| [NetConn_NetBearerType](#netconn_netbearertype) | NetConn_NetBearerType | Network carrier type. |
| [NetConn_ErrorCode](#netconn_errorcode) | NetConn_ErrorCode | Network connection error code. |
| [NetConn_PacketsType](#netconn_packetstype) | NetConn_PacketsType | Trace route packet type. |

#### Macros

| Name | Description |
| --- | --- |
| NETCONN_MAX_NET_SIZE 32 | Length of the **netHandles** array of the [NetConn_NetHandleList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-nethandlelist) member variable. **Since**: 11 |
| NETCONN_MAX_BEARER_TYPE_SIZE 32 | Length of the **bearerTypes** array of the [NetConn_NetCapabilities](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-netcapabilities) member variable. **Since**: 11 |
| NETCONN_MAX_CAP_SIZE 32 | Length of the **netCaps** array of the [NetConn_NetCapabilities](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-netcapabilities) member variable. **Since**: 11 |
| NETCONN_MAX_ADDR_SIZE 32 | Length of the **netAddrList** and **dnsList** arrays of the [NetConn_ConnectionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-connectionproperties) member variable. **Since**: 11 |
| NETCONN_MAX_ROUTE_SIZE 64 | Length of **routeList** array of [NetConn_ConnectionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-connectionproperties) member variable. **Since**: 11 |
| NETCONN_MAX_EXCLUSION_SIZE 256 | Length of the **exclusionList** array of [NetConn_HttpProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-httpproxy) member variable. **Since**: 11 |
| NETCONN_MAX_STR_LEN 256 | Length of the **host** array of [NetConn_HttpProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-httpproxy) member variable. **Since**: 11 |
| NETCONN_MAX_RTT_NUM 4 | Length of the **rtt** array, which is a member variable of [NetConn_ProbeResultInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-proberesultinfo). **Since:** 20 |

#### Functions

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [typedef int (*OH_NetConn_CustomDnsResolver)(const char *host, const char *serv,const struct addrinfo *hint, struct addrinfo **res)](#oh_netconn_customdnsresolver) | OH_NetConn_CustomDnsResolver | Pointer to the custom DNS resolver. |
| [typedef void (*OH_NetConn_AppHttpProxyChange)(NetConn_HttpProxy *proxy)](#oh_netconn_apphttpproxychange) | OH_NetConn_AppHttpProxyChange | Callback invoked when the HTTP proxy information of the application changes. |
| [typedef void (*OH_NetConn_NetworkAvailable)(NetConn_NetHandle *netHandle)](#oh_netconn_networkavailable) | OH_NetConn_NetworkAvailable | Callback invoked when the network is available. |
| [typedef void (*OH_NetConn_NetCapabilitiesChange)(NetConn_NetHandle *netHandle,NetConn_NetCapabilities *netCapabilities)](#oh_netconn_netcapabilitieschange) | OH_NetConn_NetCapabilitiesChange | Callback invoked when the network capabilities change. |
| [typedef void (*OH_NetConn_NetConnectionPropertiesChange)(NetConn_NetHandle *netHandle,NetConn_ConnectionProperties *connConnetionProperties)](#oh_netconn_netconnectionpropertieschange) | OH_NetConn_NetConnectionPropertiesChange | Callback invoked when the network connection properties change. |
| [typedef void (*OH_NetConn_GlobalHttpProxyRefreshCallback)(int32_t result, const NetConn_HttpProxy *proxy, void *userContext)](#oh_netconn_globalhttpproxyrefreshcallback) | OH_NetConn_GlobalHttpProxyRefreshCallback | Callback invoked to return the result of global HTTP proxy re-authentication. |
| [typedef void (*OH_NetConn_NetLost)(NetConn_NetHandle *netHandle)](#oh_netconn_netlost) | OH_NetConn_NetLost | Callback invoked when the network is disconnected. |
| [typedef void (*OH_NetConn_NetUnavailable)(void)](#oh_netconn_netunavailable) | OH_NetConn_NetUnavailable | Callback invoked when the network is unavailable. This callback is triggered when the network is not activated within the specified timeout interval. If the timeout interval is not set, this callback is not triggered. |
| [typedef void (*OH_NetConn_NetBlockStatusChange)(NetConn_NetHandle *netHandle, bool blocked)](#oh_netconn_netblockstatuschange) | OH_NetConn_NetBlockStatusChange | Callback invoked when the network blocking status changes. |

#### Enum Description

#### NetConn_NetCap

```
enum NetConn_NetCap
```

**Description**

Enumerates the network capabilities.

**Since**: 11

| Enum Item | Description |
| --- | --- |
| NETCONN_NET_CAPABILITY_MMS = 0 | MMS. |
| NETCONN_NET_CAPABILITY_NOT_METERED = 11 | Non-metered network. |
| NETCONN_NET_CAPABILITY_INTERNET = 12 | Internet. |
| NETCONN_NET_CAPABILITY_NOT_VPN = 15 | Non-VPN. |
| NETCONN_NET_CAPABILITY_VALIDATED = 16 | Verified. |
| NETCONN_NET_CAPABILITY_PORTAL = 17 | Portal. **Since**: 12 |
| NETCONN_NET_CAPABILITY_CHECKING_CONNECTIVITY = 31 | Connectivity check. **Since**: 12 |

#### NetConn_NetBearerType

```
enum NetConn_NetBearerType
```

**Description**

Enumerates the network carrier types.

**Since**: 11

| Enum Item | Description |
| --- | --- |
| NETCONN_BEARER_CELLULAR = 0 | Cellular network. |
| NETCONN_BEARER_WIFI = 1 | Wi-Fi. |
| NETCONN_BEARER_BLUETOOTH = 2 | Bluetooth. **Since**: 12 |
| NETCONN_BEARER_ETHERNET = 3 | Ethernet. |
| NETCONN_BEARER_VPN = 4 | VPN. **Since**: 12 |

#### NetConn_ErrorCode

```
enum NetConn_ErrorCode
```

**Description**

Enumerates network connection error codes.

**Since**: 15

| Enum Item | Description |
| --- | --- |
| NETCONN_SUCCESS = 0 | Success. |
| NETCONN_PERMISSION_DENIED = 201 | Missing permissions. |
| NETCONN_PARAMETER_ERROR = 401 | Invalid parameter. |
| NETCONN_OPERATION_FAILED = 2100002 | Service connection failure. |
| NETCONN_INTERNAL_ERROR = 2100003 | Internal error. 1. Memory exception, for example, insufficient memory or memory copy failure. 2. Null pointer, for example, accessing a pointer to released memory. |

#### NetConn_PacketsType

```
enum NetConn_PacketsType
```

**Description**

Enumerates trace route packet types.

**Since**: 20

| Enum Item | Description |
| --- | --- |
| NETCONN_PACKETS_ICMP = 0 | Internet Control Message Protocol. |
| NETCONN_PACKETS_UDP = 1 | User Datagram Protocol. |

#### Function Description

#### OH_NetConn_CustomDnsResolver()

```
typedef int (*OH_NetConn_CustomDnsResolver)(const char *host, const char *serv,const struct addrinfo *hint, struct addrinfo **res)
```

**Description**

Defines the pointer to the custom DNS resolver.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| const char *host | Host name. |
| const char *serv | Service name. |
| const struct addrinfo *hint | Pointer to the addrinfo structure. |
| struct addrinfo **res | DNS query result, which is in the format of linked lists. |

#### OH_NetConn_AppHttpProxyChange()

```
typedef void (*OH_NetConn_AppHttpProxyChange)(NetConn_HttpProxy *proxy)
```

**Description**

Defines the callback invoked when the HTTP proxy information of the application changes.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [NetConn_HttpProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-httpproxy) *proxy | Changed proxy information, which may be a null pointer. |

#### OH_NetConn_GlobalHttpProxyRefreshCallback()

```
typedef void (*OH_NetConn_GlobalHttpProxyRefreshCallback)(int32_t result, const NetConn_HttpProxy *proxy, void *userContext)
```

**Description**

Callback invoked to return the result of global HTTP proxy re-authentication.

**Since:** 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| (int32_t result | Re-authentication result. **0** indicates success, and other values indicate failure. |
| [const NetConn_HttpProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-httpproxy) *proxy | When re-authentication succeeds (**result** is **0**), indicates the refreshed global HTTP proxy information. When re-authentication fails (**result** is not **0**), **proxy** is **NULL**. This **proxy** object is held by the system and is valid only within this callback function. The caller must not release or modify it. If the caller needs to continue using the proxy information after the callback returns, a deep copy must be made. |
| void *userContext | User-defined data. The system does not access, copy, or release this data. |

#### OH_NetConn_NetworkAvailable()

```
typedef void (*OH_NetConn_NetworkAvailable)(NetConn_NetHandle *netHandle)
```

**Description**

Defines the callback invoked when the network is available.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [NetConn_NetHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-nethandle) *netHandle | Network handle. |

#### OH_NetConn_NetCapabilitiesChange()

```
typedef void (*OH_NetConn_NetCapabilitiesChange)(NetConn_NetHandle *netHandle,NetConn_NetCapabilities *netCapabilities)
```

**Description**

Defines the callback invoked when the network capabilities change.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [NetConn_NetHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-nethandle) *netHandle | Network handle. |
| [NetConn_NetCapabilities](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-netcapabilities) *netCapabilities | Network capabilities. |

#### OH_NetConn_NetConnectionPropertiesChange()

```
typedef void (*OH_NetConn_NetConnectionPropertiesChange)(NetConn_NetHandle *netHandle,NetConn_ConnectionProperties *connConnetionProperties)
```

**Description**

Defines the callback invoked when network connection properties change.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [NetConn_NetHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-nethandle) *netHandle | Network handle. |
| [NetConn_ConnectionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-connectionproperties) *connConnetionProperties | Network connection properties. |

#### OH_NetConn_NetLost()

```
typedef void (*OH_NetConn_NetLost)(NetConn_NetHandle *netHandle)
```

**Description**

Defines the callback invoked when the network is disconnected.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [NetConn_NetHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-nethandle) *netHandle | Network handle. |

#### OH_NetConn_NetUnavailable()

```
typedef void (*OH_NetConn_NetUnavailable)(void)
```

**Description**

Defines the callback invoked when the network is unavailable. This callback is triggered when the network is not activated within the specified timeout interval. If the timeout interval is not set, this callback is not triggered.

**Since**: 12

#### OH_NetConn_NetBlockStatusChange()

```
typedef void (*OH_NetConn_NetBlockStatusChange)(NetConn_NetHandle *netHandle, bool blocked)
```

**Description**

Defines the callback invoked when the network blocking status changes.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [NetConn_NetHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netconnection-netconn-nethandle) *netHandle | Network handle. |
| bool blocked | Whether the network is blocked. The value true indicates that the network is blocked, and the value false indicates the opposite. |
