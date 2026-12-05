---
title: "Http_HeaderEntry"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-http-headerentry
fileName: capi-netstack-http-headerentry
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Http_HeaderEntry

```
typedef struct Http_HeaderEntry {...} Http_HeaderEntry
```

#### 概述

请求或者响应的标头的所有键值对。

**起始版本：** 20

**相关模块：** [netstack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack)

**所在头文件：** [net_http_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-http-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char *key | 请求或者响应的标头中的键。 |
| [Http_HeaderValue](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-http-headervalue) *value | 请求或者响应的标头中的键对应的值，参考[Http_HeaderValue](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-http-headervalue)。 |
| struct Http_HeaderEntry *next | 链式存储。指向下一个Http_HeaderEntry。 |
