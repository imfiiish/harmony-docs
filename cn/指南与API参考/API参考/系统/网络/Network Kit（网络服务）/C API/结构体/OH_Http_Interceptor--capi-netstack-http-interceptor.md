---
title: "OH_Http_Interceptor"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-http-interceptor
fileName: capi-netstack-http-interceptor
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# OH_Http_Interceptor

```
typedef struct OH_Http_Interceptor {
    int32_t groupId;
    OH_Interceptor_Stage stage;
    OH_Interceptor_Type type;
    OH_Http_InterceptorHandler handler;
    int32_t enabled;
} OH_Http_Interceptor;
```

#### 概述

定义HTTP全局拦截器的配置信息。

**起始版本：** 24

**相关模块：** [netstack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack)

**所在头文件：** [http_interceptor_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-http-interceptor-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t groupId | 拦截器组ID。 |
| OH_Interceptor_Stage stage | 拦截器的执行阶段，详情请参考[OH_Interceptor_Stage](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-http-interceptor-type-h#oh_interceptor_stage) 枚举定义。 |
| OH_Interceptor_Type type | 拦截器的类型，详情请参考[OH_Interceptor_Type](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-http-interceptor-type-h#oh_interceptor_type) 枚举定义。 |
| OH_Http_InterceptorHandler handler | 拦截器处理函数，详情请参考[OH_Http_InterceptorHandler](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-http-interceptor-type-h#oh_http_interceptorhandler) 函数指针定义。 |
| int32_t enabled | 拦截器的启用状态。0代表未启用，非0代表启用。 |
