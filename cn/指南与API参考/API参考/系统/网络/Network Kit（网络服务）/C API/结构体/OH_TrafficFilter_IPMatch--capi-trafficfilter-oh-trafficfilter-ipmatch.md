---
title: "OH_TrafficFilter_IPMatch"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipmatch
fileName: capi-trafficfilter-oh-trafficfilter-ipmatch
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# OH_TrafficFilter_IPMatch

```
typedef struct OH_TrafficFilter_IPMatch {...} OH_TrafficFilter_IPMatch
```

#### 概述

IP匹配条件。

**起始版本：** 26.0.0

**相关模块：** [TrafficFilter](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter)

**所在头文件：** [net_trafficfilter_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [OH_TrafficFilter_IPMatchType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-trafficfilter-type-h#oh_trafficfilter_ipmatchtype) type | 匹配类型。 |
| bool invert | 是否反转匹配结果。 |
| union value | 匹配规则。 （[OH_TrafficFilter_IPAddress](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipaddress) single、[OH_TrafficFilter_IPCidr](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipcidr) cidr、[OH_TrafficFilter_IPRange](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-iprange) range、[OH_TrafficFilter_IPMulti](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-trafficfilter-oh-trafficfilter-ipmulti) multi） |
