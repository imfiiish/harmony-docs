---
title: "如何在Native侧区分ArkTS侧创建的ArrayBuffer和Uint8Array对象"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ndk-13
fileName: faqs-ndk-13
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > NDK开发 > NDK开发"
updated: "2026-10-27 03:20:28"
---
# 如何在Native侧区分ArkTS侧创建的ArrayBuffer和Uint8Array对象

**问题详情**

ArkTS层创建的ArrayBuffer和Uint8Array对象在Native层无法正确区分。

**解决措施**

1. 使用napi_is_arraybuffer接口判断数据是否为ArrayBuffer类型，若类型符合则结果为true。
2. 使用napi_is_typedarray接口判断Uint8Array类型数据，若类型符合则结果为true。
