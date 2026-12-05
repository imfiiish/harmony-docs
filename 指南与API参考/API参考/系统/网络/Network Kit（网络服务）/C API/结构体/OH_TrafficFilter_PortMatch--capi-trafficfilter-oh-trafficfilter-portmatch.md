---
title: "OH_TrafficFilter_PortMatch"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-portmatch
fileName: capi-trafficfilter-oh-trafficfilter-portmatch
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# OH_TrafficFilter_PortMatch

```
typedef struct OH_TrafficFilter_PortMatch {...} OH_TrafficFilter_PortMatch
```

#### 概述

端口匹配条件。

**起始版本：** 26.0.0

**相关模块：** [TrafficFilter](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter)

**所在头文件：** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [OH_TrafficFilter_PortMatchType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_portmatchtype) type | 匹配类型。 **起始版本：** 26.0.0 |
| bool invert | 是否反转匹配结果。true表示反转匹配结果，false表示不反转匹配结果。 **起始版本：** 26.0.0 |
| union value | 匹配规则。 （uint16_t single、[OH_TrafficFilter_PortRange](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-portrange) range、[OH_TrafficFilter_PortMulti](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-portmulti) multi） |
