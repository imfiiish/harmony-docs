---
title: "OH_TrafficFilter_Config"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-config
fileName: capi-trafficfilter-oh-trafficfilter-config
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# OH_TrafficFilter_Config

```
typedef struct OH_TrafficFilter_Config {...} OH_TrafficFilter_Config
```

#### 概述

NFQueue（Netfilter 框架里的一个“数据包排队通道”）配置结构体。

初始化规则：调用[OH_TrafficFilter_CreatePacketController](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-h#oh_trafficfilter_createpacketcontroller)之前，调用者必须将该结构体清零（例如使用memset），然后将[size](#成员变量)设置为调用者分配的结构体实际大小，通常为sizeof(OH_TrafficFilter_Config)。

二进制兼容规则（ABI，即应用程序二进制接口，保证新旧版本编译的代码能互相识别结构体布局）：系统通过[size](#成员变量)来确定哪些字段可以被安全读取。如果[size](#成员变量)小于当前接口所需的最小大小，接口将返回[OH_TRAFFICFILTER_ERROR_INVALID_PARAM](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_errcode)。如果[size](#成员变量)大于系统已知的大小，多余的字段将被忽略。

**起始版本：** 26.0.1

**相关模块：** [TrafficFilter](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter)

**所在头文件：** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t size | 调用者分配的结构体实际大小。 |
| uint32_t packetCopyMode | 报文拷贝模式，请参考[OH_TrafficFilter_PacketCopyMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-packetcopymode)。默认值(2) |
| uint32_t packetCopyLen | NFQueue报文拷贝长度（字节），取值范围为[0, 0xFFFF]，0xFFFF表示复制整个报文，其他值复制指定长度的报文头部。默认值(0xFFFF) |
| uint32_t nfqueueMaxlen | NFQueue最大队列长度（报文数量），0表示使用系统默认值（1024）。 |
| uint32_t nfqueueFlags | NFQueue队列标志，参见[OH_TRAFFICFILTER_NFQUEUE_FLAG_FAIL_OPEN](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-type-h#宏定义)。默认值(1) |
