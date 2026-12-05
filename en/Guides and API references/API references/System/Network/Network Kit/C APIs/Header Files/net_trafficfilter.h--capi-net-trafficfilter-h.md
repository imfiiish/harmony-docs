---
title: "net_trafficfilter.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h
fileName: capi-net-trafficfilter-h
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:27"
---
# net_trafficfilter.h

#### Overview

Declares the C APIs for network traffic filtering and redirection. This header file provides APIs for creating and destroying a packet controller, registering packet callbacks, adding and clearing filter rules, as well as creating and destroying a traffic redirector and adding and clearing redirection rules.

It applies to scenarios where network packets need to be intercepted, filtered, and redirected at the system level.

**File to include:** <network/netmanager_ext/net_trafficfilter.h>

**Library:** libnet_trafficfilter.so

**System capability:** SystemCapability.Communication.NetManager.NetFirewall

**Since:** 26.0.0

**Related module:** [TrafficFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [int32_t OH_TrafficFilter_CreateRedirector(uint32_t group_id, uint32_t priority, OH_TrafficFilter_Redirector** redirector)](#oh_trafficfilter_createredirector) | Creates a traffic redirection instance to redirect TCP traffic to a proxy server. Resource management: You must call [OH_TrafficFilter_DestroyRedirector](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_destroyredirector) to release resources. If this function fails, no valid redirector is returned. |
| [int32_t OH_TrafficFilter_DestroyRedirector(OH_TrafficFilter_Redirector* redirector)](#oh_trafficfilter_destroyredirector) | Destroys the redirection instance and releases related resources (including rules). After the call, the handle becomes invalid. |
| [int32_t OH_TrafficFilter_AddRedirectRule(OH_TrafficFilter_Redirector* redirector, const OH_TrafficFilter_RedirectRule* rule)](#oh_trafficfilter_addredirectrule) | Adds a TCP traffic redirection rule to redirect matching traffic to the specified proxy server. To clear the redirection rules, call [OH_TrafficFilter_ClearRedirectRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_clearredirectrule). |
| [int32_t OH_TrafficFilter_ClearRedirectRule(OH_TrafficFilter_Redirector* redirector)](#oh_trafficfilter_clearredirectrule) | Clears all redirection rules. |
| [int32_t OH_TrafficFilter_QueryProcess(const OH_TrafficFilter_ConnectionInfo* connection_info, OH_TrafficFilter_ProcessInfo* process_info)](#oh_trafficfilter_queryprocess) | Queries the corresponding process information based on the network connection information. Queries the process that initiates a connection based on the five-tuple connection information consisting of the source IP address, destination IP address, source port, destination port, and protocol type. |
| [int32_t OH_TrafficFilter_CreatePacketController(uint32_t groupId, uint32_t priority, const OH_TrafficFilter_Config* config, OH_TrafficFilter_PacketController** controller)](#oh_trafficfilter_createpacketcontroller) | Creates a packet controller instance for intercepting and filtering network packets. Resource management: Must call [OH_TrafficFilter_DestroyPacketController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_destroypacketcontroller) to release resources. If the function fails, it will not return a valid controller. |
| [int32_t OH_TrafficFilter_DestroyPacketController(OH_TrafficFilter_PacketController* controller)](#oh_trafficfilter_destroypacketcontroller) | Destroys a packet controller instance and releases related resources (including rules). After calling, the handle will become invalid. |
| [int32_t OH_TrafficFilter_RegisterPacketCallback(OH_TrafficFilter_PacketController* controller, OH_TrafficFilter_PacketCallback callback, void* userData)](#oh_trafficfilter_registerpacketcallback) | Registers a callback function for processing intercepted packets. When a packet matches the filtering rules, the callback is triggered. |
| [int32_t OH_TrafficFilter_UnregisterPacketCallback(OH_TrafficFilter_PacketController* controller)](#oh_trafficfilter_unregisterpacketcallback) | Unregisters the packet callback function. |
| [int32_t OH_TrafficFilter_AddPacketRule(OH_TrafficFilter_PacketController* controller, const OH_TrafficFilter_FilterRule* rule)](#oh_trafficfilter_addpacketrule) | Adds a packet filtering rule. When a packet matches the rule, the packet callback is triggered. To clear the filtering rules, need to call [OH_TrafficFilter_ClearPacketRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_clearpacketrule). |
| [int32_t OH_TrafficFilter_ClearPacketRule(OH_TrafficFilter_PacketController* controller)](#oh_trafficfilter_clearpacketrule) | Clears the packet filtering rules. |

#### Function Description

#### OH_TrafficFilter_CreateRedirector()

```
int32_t OH_TrafficFilter_CreateRedirector(uint32_t group_id, uint32_t priority, OH_TrafficFilter_Redirector** redirector)
```

**Description**

Creates a traffic redirection instance for redirecting TCP traffic to a proxy server. Resource management: You must call [OH_TrafficFilter_DestroyRedirector](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_destroyredirector) to release the resources. If this function fails, no valid redirector is returned.

**Required permissions:** ohos.permission.kernel.TRAFFIC_FILTER

**Since:** 26.0.0

**Parameters**

| Parameter | Description |
| --- | --- |
| uint32_t group_id | Redirection chain identifier. This is a logical group ID within an app. Multiple redirectors in the same app can use different **group_id** values. The same **group_id** in different apps is automatically isolated. The valid range is [[OH_TRAFFICFILTER_MIN_GROUP_ID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#macros), [OH_TRAFFICFILTER_MAX_GROUP_ID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#macros)], inclusive of both boundaries. If **group_id** is out of this range, the function returns [OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode). |
| uint32_t priority | Priority. Determines the execution order among chains with different **group_id** values. A smaller value indicates earlier execution. Note: The redirector priority is higher than the packet filter priority. The valid range is [[OH_TRAFFICFILTER_MIN_PRIORITY](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#macros), [OH_TRAFFICFILTER_MAX_PRIORITY](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#macros)], inclusive of both boundaries. If priority is out of this range, the function returns [OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode). |
| [OH_TrafficFilter_Redirector**](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-redirector) redirector | Output parameter, which is the redirector handle on success. |

**Return**

| Type | Description |
| --- | --- |
| int32_t | [OH_TRAFFICFILTER_OK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Success. [OH_TRAFFICFILTER_ERROR_PERMISSION_DENIED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Permission denied. [OH_TRAFFICFILTER_ERROR_GROUP_ID_IN_USE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - **group_id** already exists. [OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Invalid parameter. |

#### OH_TrafficFilter_DestroyRedirector()

```
int32_t OH_TrafficFilter_DestroyRedirector(OH_TrafficFilter_Redirector* redirector)
```

**Description**

Destroys a redirection instance and releases related resources (including rules). After this API is called, the handle becomes invalid.

**Required permissions:** ohos.permission.kernel.TRAFFIC_FILTER

**Since:** 26.0.0

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_TrafficFilter_Redirector](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-redirector)* redirector | Handle to the **OH_TrafficFilter_Redirector**. |

**Return**

| Type | Description |
| --- | --- |
| int32_t | [OH_TRAFFICFILTER_OK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Success. [OH_TRAFFICFILTER_ERROR_PERMISSION_DENIED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Permission denied. [OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - **redirector** is NULL. [OH_TRAFFICFILTER_ERROR_NOT_FOUND](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - The specified redirector handle is not found. |

#### OH_TrafficFilter_AddRedirectRule()

```
int32_t OH_TrafficFilter_AddRedirectRule(OH_TrafficFilter_Redirector* redirector, const OH_TrafficFilter_RedirectRule* rule)
```

**Description**

Adds a TCP traffic redirection rule to redirect matching traffic to the specified proxy server. To clear the redirection rule, call [OH_TrafficFilter_ClearRedirectRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_clearredirectrule).

**Required permissions:** ohos.permission.kernel.TRAFFIC_FILTER

**Since:** 26.0.0

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_TrafficFilter_Redirector](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-redirector)* redirector | Handle to the **OH_TrafficFilter_Redirector**. |
| [const OH_TrafficFilter_RedirectRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-redirectrule)* rule | Redirection rules. Cannot be NULL. |

**Return**

| Type | Description |
| --- | --- |
| int32_t | [OH_TRAFFICFILTER_OK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Success. [OH_TRAFFICFILTER_ERROR_PERMISSION_DENIED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Permission denied. [OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - **redirector** or **rule** is NULL. [OH_TRAFFICFILTER_ERROR_TOO_MANY_RULES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Too many rules are added. |

#### OH_TrafficFilter_ClearRedirectRule()

```
int32_t OH_TrafficFilter_ClearRedirectRule(OH_TrafficFilter_Redirector* redirector)
```

**Description**

Clears all redirection rules.

**Required permissions:** ohos.permission.kernel.TRAFFIC_FILTER

**Since:** 26.0.0

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_TrafficFilter_Redirector](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-redirector)* redirector | Handle to **OH_TrafficFilter_Redirector**. |

**Return**

| Type | Description |
| --- | --- |
| int32_t | [OH_TRAFFICFILTER_OK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Success. [OH_TRAFFICFILTER_ERROR_PERMISSION_DENIED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Permission denied. [OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - **redirector** is NULL. |

#### OH_TrafficFilter_QueryProcess()

```
int32_t OH_TrafficFilter_QueryProcess(const OH_TrafficFilter_ConnectionInfo* connection_info, OH_TrafficFilter_ProcessInfo* process_info)
```

**Description**

Queries the process information corresponding to the network connection information. Queries the process that initiates a connection based on the five-tuple connection information consisting of the source IP address, destination IP address, source port, destination port, and protocol type.

**Required permissions:** ohos.permission.kernel.TRAFFIC_FILTER

**Since:** 26.0.0

**Parameters**

| Parameter | Description |
| --- | --- |
| [const OH_TrafficFilter_ConnectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-connectioninfo)* connection_info | Input connection information. |
| [OH_TrafficFilter_ProcessInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-processinfo)* process_info | Pointer to the output process information. |

**Return**

| Type | Description |
| --- | --- |
| int32_t | [OH_TRAFFICFILTER_OK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Success. [OH_TRAFFICFILTER_ERROR_PERMISSION_DENIED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Permission denied. [OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Invalid input parameter. [OH_TRAFFICFILTER_ERROR_NOT_FOUND](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Process not found. |

#### OH_TrafficFilter_CreatePacketController()

```
int32_t OH_TrafficFilter_CreatePacketController(
    uint32_t groupId,
    uint32_t priority,
    const OH_TrafficFilter_Config* config,
    OH_TrafficFilter_PacketController** controller
)
```

**Description**

Creates a packet controller instance. It is used to intercept and filter network packets. Resource management: This instance occupies system resources. You must call [OH_TrafficFilter_DestroyPacketController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_destroypacketcontroller) to release resources. If the function fails, it will not return a valid controller.

**Required permissions:** ohos.permission.kernel.TRAFFIC_FILTER

**Since:** 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| uint32_t groupId | Filter chain identifier. Multiple controllers in the same application can use different groupId values. The same groupId of different applications is automatically isolated. The value range is [OH_TRAFFICFILTER_MIN_GROUP_ID, OH_TRAFFICFILTER_MAX_GROUP_ID]. |
| uint32_t priority | Priority, which determines the execution order among chains with different groupId values. A smaller value indicates a higher execution priority. The value range is [OH_TRAFFICFILTER_MIN_PRIORITY, OH_TRAFFICFILTER_MAX_PRIORITY]. |
| [const OH_TrafficFilter_Config](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-config)* config | Configuration parameters. NULL indicates that the default configuration is used. |
| [OH_TrafficFilter_PacketController**](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetcontroller) controller | Output parameter. On success, it is the packet controller handle. On failure, it is NULL and the handle is unavailable. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | [OH_TRAFFICFILTER_OK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Success. [OH_TRAFFICFILTER_ERROR_PERMISSION_DENIED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Missing permission. [OH_TRAFFICFILTER_ERROR_GROUP_ID_IN_USE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - The group_id already exists. [OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - The group_id or priority is invalid. [OH_TRAFFICFILTER_ERROR_NFQUEUE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - NFQueue initialization failed. |

#### OH_TrafficFilter_DestroyPacketController()

```
int32_t OH_TrafficFilter_DestroyPacketController(OH_TrafficFilter_PacketController* controller)
```

**Description**

Destroys a packet controller instance. Destroys the controller instance and releases related resources (including rules). After calling this function, the handle will become invalid.

**Required permissions:** ohos.permission.kernel.TRAFFIC_FILTER

**Since:** 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| [OH_TrafficFilter_PacketController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetcontroller)* controller | Handle to the OH_TrafficFilter_PacketController. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | [OH_TRAFFICFILTER_OK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Success. [OH_TRAFFICFILTER_ERROR_PERMISSION_DENIED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Missing permission. [OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - controller is NULL. [OH_TRAFFICFILTER_ERROR_NOT_FOUND](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - The specified controller handle is not found. |

#### OH_TrafficFilter_RegisterPacketCallback()

```
int32_t OH_TrafficFilter_RegisterPacketCallback(
    OH_TrafficFilter_PacketController* controller,
    OH_TrafficFilter_PacketCallback callback,
    void* userData
)
```

**Description**

Registers a packet callback function. Registers a callback function for processing intercepted packets. When a packet matches the filtering rules, the callback is triggered. To release the callback, call OH_TrafficFilter_UnregisterPacketCallback.

**Required permissions:** ohos.permission.kernel.TRAFFIC_FILTER

**Since:** 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| [OH_TrafficFilter_PacketController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetcontroller)* controller | Handle to the OH_TrafficFilter_PacketController. |
| [OH_TrafficFilter_PacketCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetcallback) callback | Pointer to the callback function. Cannot be NULL. |
| void* userData | User data (returned in the callback). |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | [OH_TRAFFICFILTER_OK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Success. [OH_TRAFFICFILTER_ERROR_PERMISSION_DENIED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Missing permission. [OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - controller or callback is NULL. |

#### OH_TrafficFilter_UnregisterPacketCallback()

```
int32_t OH_TrafficFilter_UnregisterPacketCallback(OH_TrafficFilter_PacketController* controller)
```

**Description**

Unregisters the packet callback function.

**Required permissions:** ohos.permission.kernel.TRAFFIC_FILTER

**Since:** 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| [OH_TrafficFilter_PacketController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetcontroller)* controller | Handle to the OH_TrafficFilter_PacketController. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | [OH_TRAFFICFILTER_OK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Success. [OH_TRAFFICFILTER_ERROR_PERMISSION_DENIED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Missing permission. [OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - controller is NULL. |

#### OH_TrafficFilter_AddPacketRule()

```
int32_t OH_TrafficFilter_AddPacketRule(
    OH_TrafficFilter_PacketController* controller,
    const OH_TrafficFilter_FilterRule* rule
)
```

**Description**

Adds a packet filtering rule. The conditions within a single [OH_TrafficFilter_FilterRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-filterrule) struct are in a logical AND relationship. Multiple rules added to the same [OH_TrafficFilter_PacketController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetcontroller) are in a logical OR relationship. To clear the filtering rules, call [OH_TrafficFilter_ClearPacketRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_clearpacketrule).

**Required permissions:** ohos.permission.kernel.TRAFFIC_FILTER

**Since:** 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| [OH_TrafficFilter_PacketController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetcontroller)* controller | Handle to the OH_TrafficFilter_PacketController. |
| [const OH_TrafficFilter_FilterRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-filterrule)* rule | Filtering rule. Cannot be NULL. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | [OH_TRAFFICFILTER_OK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Success. [OH_TRAFFICFILTER_ERROR_PERMISSION_DENIED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Missing permission. [OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - controller or rule is NULL. [OH_TRAFFICFILTER_ERROR_TOO_MANY_RULES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - More than 2000 rules are added. |

#### OH_TrafficFilter_ClearPacketRule()

```
int32_t OH_TrafficFilter_ClearPacketRule(OH_TrafficFilter_PacketController* controller)
```

**Description**

Clears packet filtering rules (clears all packet filtering rules added to the controller handle).

**Required permissions:** ohos.permission.kernel.TRAFFIC_FILTER

**Since:** 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| [OH_TrafficFilter_PacketController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetcontroller)* controller | Handle of OH_TrafficFilter_PacketController. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | [OH_TRAFFICFILTER_OK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Success. [OH_TRAFFICFILTER_ERROR_PERMISSION_DENIED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - Missing permission. [OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode) - controller is NULL. |
