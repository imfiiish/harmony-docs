---
title: "OH_Http_Interceptor"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack-http-interceptor
fileName: capi-netstack-http-interceptor
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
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

#### Overview

Defines a struct for the configuration information of the global HTTP interceptor.

**Since**: 24

**Related module**: [netstack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-netstack)

**Header file**: [http_interceptor_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-interceptor-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t groupId | Interceptor group ID. |
| OH_Interceptor_Stage stage | Execution stage of the interceptor. For details, see [OH_Interceptor_Stage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-interceptor-type-h#oh_interceptor_stage). |
| OH_Interceptor_Type type | Interceptor type. For details, see [OH_Interceptor_Type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-interceptor-type-h#oh_interceptor_type). |
| OH_Http_InterceptorHandler handler | Interceptor handler. For details, see [OH_Http_InterceptorHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-http-interceptor-type-h#oh_http_interceptorhandler). |
| int32_t enabled | Enabling status of the interceptor. The value **0** indicates that the interceptor is disabled, and a non-zero value indicates the opposite. |
