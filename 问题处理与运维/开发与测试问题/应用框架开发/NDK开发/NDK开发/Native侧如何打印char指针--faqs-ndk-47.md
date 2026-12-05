---
title: "Native侧如何打印char指针"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ndk-47
fileName: faqs-ndk-47
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > NDK开发 > NDK开发"
updated: "2026-10-27 03:20:34"
---
# Native侧如何打印char指针

引入hilog库后直接打印。打印时需要加{public}。

OH_LOG_INFO(LOG_APP, “%{public}s”,path); //可正常打印

OH_LOG_INFO(LOG_APP, “%s”,path); //不可正常打印

示例代码如下：

```
char *path = "abc";
OH_LOG_INFO(LOG_APP, "path: %{public}s", path);
```
