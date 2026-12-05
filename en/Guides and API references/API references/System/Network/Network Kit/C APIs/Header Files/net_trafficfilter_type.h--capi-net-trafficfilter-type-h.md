---
title: "net_trafficfilter_type.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h
fileName: capi-net-trafficfilter-type-h
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:28"
---
# net_trafficfilter_type.h

#### Overview

Declares the common types and error codes required for network traffic filtering and redirection. This header file defines the match condition structs for IP addresses, ports, and interfaces used in traffic filtering and redirection, the configuration structs for packet filtering rules and redirection rules, and the error codes returned by operations.

It is used to construct parameters and parse return values when calling APIs such as [OH_TrafficFilter_CreateRedirector](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_createredirector).

**File to include:** <network/netmanager_ext/net_trafficfilter_type.h>

**Library:** libnet_trafficfilter.so

**System capability:** SystemCapability.Communication.NetManager.NetFirewall

**Since:** 26.0.0

**Related module:** [TrafficFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_TrafficFilter_IPAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipaddress) | OH_TrafficFilter_IPAddress | IP address in binary form, supporting both IPv4 and IPv6. |
| [OH_TrafficFilter_IPCidr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipcidr) | OH_TrafficFilter_IPCidr | IP match value for Classless Inter-Domain Routing (CIDR) matching. |
| [OH_TrafficFilter_IPRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-iprange) | OH_TrafficFilter_IPRange | IP match value for range matching. |
| [OH_TrafficFilter_IPMulti](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipmulti) | OH_TrafficFilter_IPMulti | IP match value for multi-IP matching. |
| [OH_TrafficFilter_IPMatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipmatch) | OH_TrafficFilter_IPMatch | IP matching condition. |
| [OH_TrafficFilter_InterfaceMatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-interfacematch) | OH_TrafficFilter_InterfaceMatch | Interface matching condition. |
| [OH_TrafficFilter_PortRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-portrange) | OH_TrafficFilter_PortRange | Port match value for range matching. |
| [OH_TrafficFilter_PortMulti](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-portmulti) | OH_TrafficFilter_PortMulti | Port match value for multi-port matching. |
| [OH_TrafficFilter_PortMatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-portmatch) | OH_TrafficFilter_PortMatch | Port matching condition. |
| [OH_TrafficFilter_ConnectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-connectioninfo) | OH_TrafficFilter_ConnectionInfo | Connection information struct. Describes the 5-tuple information of a network connection (source IP, destination IP, source port, destination port, and protocol type), used to query the process that initiated the connection. Initialization rule: before calling [OH_TrafficFilter_QueryProcess](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_queryprocess), the caller must zero the struct (for example, using **memset**), and then set [size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-connectioninfo#member-variables) to the actual size of the caller-allocated struct, usually **sizeof(OH_TrafficFilter_ConnectionInfo)**. Binary compatibility rule (ABI, that is, application binary interface, to ensure code compiled with old and new versions can recognize each other's struct layout): the system uses [size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-connectioninfo#member-variables) to determine which fields can be safely read. If [size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-connectioninfo#member-variables) is smaller than the minimum size required by the current interface, the interface returns [OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode). If [size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-connectioninfo#member-variables) is larger than the size known to the system, extra fields will be ignored. |
| [OH_TrafficFilter_ProcessInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-processinfo) | OH_TrafficFilter_ProcessInfo | Process information struct. Stores the process information returned by [OH_TrafficFilter_QueryProcess](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_queryprocess). Initialization rule: before calling [OH_TrafficFilter_QueryProcess](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_queryprocess), the caller must zero the struct (for example, using **memset**), and then set [size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-processinfo#member-variables) to the actual size of the caller-allocated struct, usually **sizeof(OH_TrafficFilter_ProcessInfo)**. Binary compatibility rule (ABI, that is, application binary interface, to ensure code compiled with old and new versions can recognize each other's struct layout): the system uses [size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-processinfo#member-variables) to determine which output fields can be safely written. Only fields fully covered by [size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-processinfo#member-variables) will be written by the system. If [size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-processinfo#member-variables) is smaller than the minimum size required to read the [size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-processinfo#member-variables) field itself, the interface returns [OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode). If [size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-processinfo#member-variables) is larger than the size known to the system, extra fields will be ignored. Output validity rule: when [OH_TrafficFilter_QueryProcess](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_queryprocess) returns [OH_TRAFFICFILTER_OK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode), the fields covered by [size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-processinfo#member-variables) contain valid output values. When the interface returns an error, the caller should not rely on the values of output fields other than [size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-processinfo#member-variables). |
| [OH_TrafficFilter_RedirectRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-redirectrule) | OH_TrafficFilter_RedirectRule | Traffic redirection rule. Defines a TCP traffic redirection rule that redirects matching traffic to a specified proxy server. Initialization rule: before calling [OH_TrafficFilter_AddRedirectRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_addredirectrule), the caller must zero the struct (for example, using memset), and then set [size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-redirectrule#member-variables) to the actual size of the caller-allocated struct, usually **sizeof(OH_TrafficFilter_RedirectRule)**. Binary compatibility rule (ABI, that is, application binary interface, to ensure code compiled with old and new versions can recognize each other's struct layout): the system uses [size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-redirectrule#member-variables) to determine which fields can be safely read. If [size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-redirectrule#member-variables) is smaller than the minimum size required by the current interface, the interface returns [OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode). If [size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-redirectrule#member-variables) is larger than the size known to the system, extra fields will be ignored. Failure rule: if [OH_TrafficFilter_AddRedirectRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_addredirectrule) returns an error, it is not guaranteed that the rule has been added or taken effect. The caller should check the return value before assuming the rule is in effect. |
| [OH_TrafficFilter_Redirector](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-redirector) | OH_TrafficFilter_Redirector | Traffic redirector. |
| [OH_TrafficFilter_MACMatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-macmatch) | OH_TrafficFilter_MACMatch | Defines the MAC address matching condition. |
| [OH_TrafficFilter_TCPFlagsMatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-tcpflagsmatch) | OH_TrafficFilter_TCPFlagsMatch | Defines the TCP flags matching condition. |
| [OH_TrafficFilter_ConntrackMatch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-conntrackmatch) | OH_TrafficFilter_ConntrackMatch | Defines the connection tracking (conntrack) matching condition. |
| [OH_TrafficFilter_Config](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-config) | OH_TrafficFilter_Config | Defines the NFQueue configuration structure. |
| [OH_TrafficFilter_FilterRule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-filterrule) | OH_TrafficFilter_FilterRule | Defines the packet filtering rule. |
| [OH_TrafficFilter_PacketController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetcontroller) | OH_TrafficFilter_PacketController | Defines the packet controller. |
| [OH_TrafficFilter_PacketDesc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetdesc) | OH_TrafficFilter_PacketDesc | Defines the packet descriptor. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_TrafficFilter_ErrCode](#oh_trafficfilter_errcode) | OH_TrafficFilter_ErrCode | Enumerates the error codes of traffic filtering and redirection. |
| [OH_TrafficFilter_IPMatchType](#oh_trafficfilter_ipmatchtype) | OH_TrafficFilter_IPMatchType | Enumerates the IP match types. |
| [OH_TrafficFilter_IPFamily](#oh_trafficfilter_ipfamily) | OH_TrafficFilter_IPFamily | Enumerates the IP address families. |
| [OH_TrafficFilter_PortMatchType](#oh_trafficfilter_portmatchtype) | OH_TrafficFilter_PortMatchType | Enumerates the port match types. |
| [OH_TrafficFilter_HookPoint](#oh_trafficfilter_hookpoint) | OH_TrafficFilter_HookPoint | Enumerates the hook point types, which specify where rules take effect in the network protocol stack. When packets pass through the kernel network protocol stack, hook points are triggered at different stages, and rules intercept packets at the corresponding hook points. For example, the INPUT chain processes packets entering the local device, and the OUTPUT chain processes packets sent from the local device. |

#### Macros

| Name | Description |
| --- | --- |
| OH_TRAFFICFILTER_IP_ADDRLEN 16 | Maximum length of the IP address byte array (compatible with IPv4 and IPv6). **Since:** 26.0.0 |
| OH_TRAFFICFILTER_MAX_MULTI_IP_COUNT 16 | Maximum number of IP addresses supported for multi-IP matching. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_MAX_MULTI_PORT_COUNT 64 | Maximum number of ports supported for multi-port matching. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_NFQUEUE_COPY_META 0 | NFQueue packet copy mode: copies only metadata. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_NFQUEUE_COPY_PACKET 0xFFFF | NFQueue packet copy mode: copies the entire packet. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_DEFAULT_COPY_LEN 0xFFFF | Default NFQueue packet copy length (in bytes). Set to 0xFFFF to copy the entire packet; a smaller value (for example, 128) copies only the packet header. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_DEFAULT_QUEUE_MAXLEN 1024 | Default maximum NFQueue queue length (number of packets). **Since:** 26.0.0 |
| OH_TRAFFICFILTER_NFQUEUE_FLAG_FAIL_OPEN 0x1 | NFQueue queue flag: FAIL-OPEN mode. When the user-space process crashes, the kernel automatically passes packets to avoid network interruption. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_MIN_PRIORITY 1 | Minimum priority value. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_MAX_PRIORITY 10000 | Maximum priority value. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_MIN_GROUP_ID 1 | Minimum group ID value. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_MAX_GROUP_ID 65535 | Maximum group ID value. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_IFNAMSIZ 32 | Maximum length of the network interface name. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_MAC_ADDRSTRLEN 18 | Maximum length of a MAC address string. **Since:** 26.0.1 |
| OH_TRAFFICFILTER_PROTO_ANY 0 | Protocol type constant: any protocol. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_PROTO_TCP 6 | Protocol type constant: TCP. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_PROTO_UDP 17 | Protocol type constant: UDP. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_PROTO_ICMP 1 | Protocol type constant: ICMP. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_PROTO_ICMPV6 58 | Protocol type constant: ICMPv6. **Since:** 26.0.0 |

#### Functions

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [typedef OH_TrafficFilter_PacketDecision (OH_TrafficFilter_PacketCallback)(const OH_TrafficFilter_PacketDesc packet, void* userData)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetcallback) | OH_TrafficFilter_PacketCallback | Defines a pointer to the packet filtering callback. |

#### Enum Description

#### OH_TrafficFilter_ErrCode

```
enum OH_TrafficFilter_ErrCode
```

**Description**

Enumerates the error codes for traffic filtering and redirection.

**Since:** 26.0.0

| Value | Description |
| --- | --- |
| OH_TRAFFICFILTER_OK = 0 | Operation succeeded. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_E_BASE = 29410000 | Base value of the error codes. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_ERROR_PERMISSION_DENIED = 201 | Permission missing. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_ERROR_INVALID_PARAM = (OH_TRAFFICFILTER_E_BASE + 101) | Invalid parameter (invalid priority, IP address, port, or group ID). **Since:** 26.0.0 |
| OH_TRAFFICFILTER_ERROR_NOT_FOUND = (OH_TRAFFICFILTER_E_BASE + 102) | Resource not found (rule, target, process, or group ID not found). **Since:** 26.0.0 |
| OH_TRAFFICFILTER_ERROR_TOO_MANY_RULES = (OH_TRAFFICFILTER_E_BASE + 103) | Too many rules. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_ERROR_GROUP_ID_IN_USE = (OH_TRAFFICFILTER_E_BASE + 104) | Group ID already in use. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_ERROR_NFQUEUE_ERROR = (OH_TRAFFICFILTER_E_BASE + 105) | NFQueue error (initialization failed or no available queue). **Since:** 26.0.0 |

#### OH_TrafficFilter_IPMatchType

```
enum OH_TrafficFilter_IPMatchType
```

**Description**

Enumerates the IP match types.

**Since:** 26.0.0

| Value | Description |
| --- | --- |
| OH_TRAFFICFILTER_IP_MATCH_ANY = 0 | Any IP. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_IP_MATCH_SINGLE = 1 | Single IP. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_IP_MATCH_CIDR = 2 | CIDR format (for example, 192.168.1.0/24, which matches all IPs in the subnet). **Since:** 26.0.0 |
| OH_TRAFFICFILTER_IP_MATCH_RANGE = 3 | IP range. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_IP_MATCH_MULTI = 4 | Multiple IPs. **Since:** 26.0.0 |

#### OH_TrafficFilter_IPFamily

```
enum OH_TrafficFilter_IPFamily
```

**Description**

Enumerates the IP address families.

**Since:** 26.0.0

| Value | Description |
| --- | --- |
| OH_TRAFFICFILTER_IP_FAMILY_UNSPEC = 0 | Unspecified IP address family. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_IP_FAMILY_V4 = 1 | IPv4 address family. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_IP_FAMILY_V6 = 2 | IPv6 address family. **Since:** 26.0.0 |

#### OH_TrafficFilter_PortMatchType

```
enum OH_TrafficFilter_PortMatchType
```

**Description**

Enumerates the port matching types.

**Since:** 26.0.0

| Value | Description |
| --- | --- |
| OH_TRAFFICFILTER_PORT_MATCH_ANY = 0 | Any port. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_PORT_MATCH_SINGLE = 1 | Single port. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_PORT_MATCH_RANGE = 2 | Port range. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_PORT_MATCH_MULTI = 3 | Multiple ports. **Since:** 26.0.0 |

#### OH_TrafficFilter_HookPoint

```
enum OH_TrafficFilter_HookPoint
```

**Description**

Enumerates the hook point types, which specify where a rule takes effect in the network protocol stack. When a packet passes through the kernel network protocol stack, hook points are triggered at different stages, and rules intercept the packet at the corresponding hook point. For example, the INPUT chain processes packets destined for the local host, and the OUTPUT chain processes packets sent by the local host.

**Since:** 26.0.0

| Value | Description |
| --- | --- |
| OH_TRAFFICFILTER_HOOK_INPUT = 0 | INPUT chain, which processes packets destined for the local host. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_HOOK_OUTPUT = 1 | OUTPUT chain, which processes packets sent by the local host. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_HOOK_FORWARD = 2 | FORWARD chain, which processes packets forwarded by the local host. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_HOOK_PREROUTING = 3 | PREROUTING chain, which processes packets that have just arrived at the NIC and have not been routed yet. **Since:** 26.0.0 |
| OH_TRAFFICFILTER_HOOK_POSTROUTING = 4 | POSTROUTING chain, which processes packets about to be sent from the NIC. **Since:** 26.0.0 |

#### OH_TrafficFilter_PacketCopyMode

```
enum OH_TrafficFilter_PacketCopyMode
```

**Description**

Enumerates the packet copy modes.

**Since:** 26.0.1

| Value | Description |
| --- | --- |
| OH_TRAFFICFILTER_COPY_MODE_META = 0 | Copies only the metadata (without copying the packet data). |
| OH_TRAFFICFILTER_COPY_MODE_HEADER = 1 | Copies only the packet header (specified by packetCopyLen). |
| OH_TRAFFICFILTER_COPY_MODE_FULL = 2 | Copies the entire packet. |
| OH_TRAFFICFILTER_COPY_MODE_MAXLEN = 3 | Copies the packet of the specified maximum length. |

#### OH_TrafficFilter_PacketDecision

```
enum OH_TrafficFilter_PacketDecision
```

**Description**

Enumerates the packet processing decisions.

**Since:** 26.0.1

| Value | Description |
| --- | --- |
| OH_TRAFFICFILTER_DECISION_ACCEPT = 0 | Accepts the packet. |
| OH_TRAFFICFILTER_DECISION_DROP | Drops the packet. |
