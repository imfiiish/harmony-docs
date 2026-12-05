---
title: "napi_module结构体字段描述解析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ndk-37
fileName: faqs-ndk-37
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > NDK开发 > NDK开发"
updated: "2026-10-27 03:20:32"
---
# napi_module结构体字段描述解析

关于napi_module_register(napi_module* mod)方法的入参napi_module有两个关键属性：一个是.nm_register_func，定义模块初始化函数；另一个是.nm_modname，定义模块的名称，也就是ArkTS侧引入的so库的名称，模块系统会根据此名称来区分不同的so。napi_module字段的详细描述如下：

```
static napi_module demoModule = {
    .nm_version = 1,             // nm Version number, default value is 1
    .nm_flags = 0,               // nm Identifier
    .nm_filename = nullptr,      // File name, don't pay attention to it for now, just use the default value
    .nm_register_func = Init,    // Specify the entrance function for nm
    .nm_modname = "entry",       // Specify the module name to import from the ArkTS page
    .nm_priv = ((void*)0),       // Don't follow for now, just use the default settings
    .reserved = { 0 },           // Don't pay attention for now, just use the default value
};
```
