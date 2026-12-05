---
title: "napi_env、napi_value实例是否可以跨worker线程共享"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ndk-55
fileName: faqs-ndk-55
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > NDK开发 > 任务并发调度（Function Flow Runtime）"
updated: "2026-10-27 03:20:24"
---
# napi_env、napi_value实例是否可以跨worker线程共享

**问题现象**

napi_env、napi_value这些实例跨worker应该都是不共享的吧？如果在Native侧静态持有这些对象，而且主线程和worker都会走到这段逻辑的话，那napi_env、napi_value不是会乱掉吗？

**解决措施**

napi_env、napi_value等实例在不同的worker中不共享。如果在C++ 中静态持有这些对象，并且主线程和worker都会访问这些对象，会导致混乱。为了避免这种情况，建议在每个worker中使用独立的napi_env、napi_value等实例，而不是在C++ 代码中静态持有它们。
