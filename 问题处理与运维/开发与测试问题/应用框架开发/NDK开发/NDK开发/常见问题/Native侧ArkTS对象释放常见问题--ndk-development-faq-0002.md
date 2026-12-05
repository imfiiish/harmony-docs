---
title: "Native侧ArkTS对象释放常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/ndk-development-faq-0002
fileName: ndk-development-faq-0002
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > NDK开发 > NDK开发 > 常见问题"
updated: "2026-10-27 03:21:48"
---
# Native侧ArkTS对象释放常见问题

**Q：如何在Native侧释放ArkTS对象？**

**A**：使用napi_wrap接口时，如果最后一个参数result不为nullptr，需在适当时机调用napi_remove_wrap函数删除创建的napi_ref对象。

```
// Usage 1: Napi_wrap does not need to receive the created napi_ref, and the last parameter is passed as nullptr. The created napi_ref is a weak reference, managed by the system, and does not require manual release by the user
napi_wrap(env, jsobject, nativeObject, cb, nullptr, nullptr);

// Usage 2: napi_wrap needs to receive the created napi_ref, the last parameter is not null ptr, and the returned napi_ref is a strong reference that needs to be manually released by the user, otherwise it will cause memory leakage
napi_ref result;
napi_wrap(env, jsobject, nativeObject, cb, nullptr, &result);
// When jsobject and result are no longer used in the future, promptly call napi_remove_wrap to release result
void** result1;
napi_remove_wrap(env, jsobject, result1);
```
