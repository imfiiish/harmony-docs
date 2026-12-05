---
title: "OH_TrafficFilter_TCPFlagsMatch"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-tcpflagsmatch
fileName: capi-trafficfilter-oh-trafficfilter-tcpflagsmatch
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# OH_TrafficFilter_TCPFlagsMatch

```
typedef struct OH_TrafficFilter_TCPFlagsMatch {...} OH_TrafficFilter_TCPFlagsMatch
```

#### 概述

TCP标志位匹配条件。仅对TCP协议有效。

**起始版本：** 26.0.1

**相关模块：** [TrafficFilter](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter)

**所在头文件：** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| bool enable | 是否启用TCP标志位匹配，true表示启用TCP标志位匹配，false表示不启用TCP标志位匹配。 |
| uint8_t flagMask | 标志位掩码（指定检查的标志位）。 |
| uint8_t flagComp | 标志位比较值（标志位比对值）。 |
