---
title: "OH_TrafficFilter_FilterRule"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-filterrule
fileName: capi-trafficfilter-oh-trafficfilter-filterrule
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# OH_TrafficFilter_FilterRule

```
typedef struct OH_TrafficFilter_FilterRule {...} OH_TrafficFilter_FilterRule
```

#### 概述

报文过滤规则。单个OH_TrafficFilter_FilterRule结构内的条件为逻辑与关系，添加到同一OH_TrafficFilter_PacketController的多个规则为逻辑或关系。

初始化规则：调用[OH_TrafficFilter_AddPacketRule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_addpacketrule)之前，调用者必须将该结构体清零（例如使用memset），然后将[size](#成员变量)设置为调用者分配的结构体实际大小，通常为sizeof(OH_TrafficFilter_FilterRule)。

二进制兼容规则（ABI，即应用程序二进制接口，保证新旧版本编译的代码能互相识别结构体布局）：系统通过[size](#成员变量)来确定哪些字段可以被安全读取。如果[size](#成员变量)小于当前接口所需的最小大小，接口将返回[OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode)。如果[size](#成员变量)大于系统已知的大小，多余的字段将被忽略。

失败规则：如果[OH_TrafficFilter_AddPacketRule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_addpacketrule)返回错误，不保证规则已被添加或生效。调用者应在假设规则生效之前检查返回值。

**起始版本：** 26.0.1

**相关模块：** [TrafficFilter](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter)

**所在头文件：** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t size | 调用者分配的结构体实际大小。 |
| uint32_t priority | 优先级（数值越小优先级越高）。 |
| [OH_TrafficFilter_HookPoint](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_hookpoint) hookPoint | 钩子点（添加规则到不同钩子点的链上）。 |
| uint8_t protocol | 协议类型（0=不限制，6=TCP，17=UDP）。 |
| [OH_TrafficFilter_IPMatch](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipmatch) srcIp | 源IP匹配条件。 |
| [OH_TrafficFilter_PortMatch](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-portmatch) srcPort | 源端口匹配条件。 |
| [OH_TrafficFilter_IPMatch](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipmatch) dstIp | 目的IP匹配条件。 |
| [OH_TrafficFilter_PortMatch](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-portmatch) dstPort | 目的端口匹配条件。 |
| [OH_TrafficFilter_InterfaceMatch](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-interfacematch) inInterface | 入接口匹配条件。 |
| [OH_TrafficFilter_InterfaceMatch](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-interfacematch) outInterface | 出接口匹配条件。 |
| uint32_t uidStart | 应用UID范围起始值（UINT32_MAX表示任意）。 |
| uint32_t uidEnd | 应用UID范围结束值（UINT32_MAX表示任意）。 |
| [OH_TrafficFilter_MACMatch](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-macmatch) macMatch | MAC地址匹配条件（仅源MAC地址）。 |
| [OH_TrafficFilter_TCPFlagsMatch](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-tcpflagsmatch) tcpFlagsMatch | TCP标志位匹配条件（仅对TCP协议有效）。 |
| [OH_TrafficFilter_ConntrackMatch](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-conntrackmatch) conntrackMatch | 连接跟踪匹配条件。 |
