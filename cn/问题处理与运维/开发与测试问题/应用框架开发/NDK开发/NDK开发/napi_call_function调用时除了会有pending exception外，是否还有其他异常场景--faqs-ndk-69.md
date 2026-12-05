---
title: "napi_call_function调用时除了会有pending exception外，是否还有其他异常场景"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ndk-69
fileName: faqs-ndk-69
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > NDK开发 > NDK开发"
updated: "2026-10-27 03:20:38"
---
# napi_call_function调用时除了会有pending exception外，是否还有其他异常场景

调用NAPI接口时可能会产生异常，因此在业务的关键流程中需要对接口调用的结果进行判断，以检查是否出现异常。例如：

```
napi_status status = napi_create_object(env, &object); 
if (status != napi_ok) { 
    napi_throw_error(env, nullptr, "Error"); 
return; 
}
```
