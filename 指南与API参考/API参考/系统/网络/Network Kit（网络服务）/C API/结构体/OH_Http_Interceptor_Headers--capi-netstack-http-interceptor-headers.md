---
title: "OH_Http_Interceptor_Headers"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-http-interceptor-headers
fileName: capi-netstack-http-interceptor-headers
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# OH_Http_Interceptor_Headers

```
typedef struct OH_Http_Interceptor_Headers {
    char *data;
    struct OH_Http_Interceptor_Headers *next;
} OH_Http_Interceptor_Headers;
```

#### 概述

定义拦截器的请求/响应头信息。

**起始版本：** 24

**相关模块：** [netstack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack)

**所在头文件：** [http_interceptor_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-http-interceptor-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char *data | 拦截器请求/响应头信息。 |
| struct OH_Http_Interceptor_Headers *next | 指向下一个头信息的指针。 |
