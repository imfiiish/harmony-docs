---
title: "Http_HeaderValue"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-http-headervalue
fileName: capi-netstack-http-headervalue
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Http_HeaderValue

```
typedef struct Http_HeaderValue {...} Http_HeaderValue
```

#### 概述

请求或者响应的标头映射的值类型。

**起始版本：** 20

**相关模块：** [netstack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack)

**所在头文件：** [net_http_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-http-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char *value | 标头键值对的值。 |
| struct Http_HeaderValue *next | 链式存储。指向下一个Http_HeaderValue。 |
