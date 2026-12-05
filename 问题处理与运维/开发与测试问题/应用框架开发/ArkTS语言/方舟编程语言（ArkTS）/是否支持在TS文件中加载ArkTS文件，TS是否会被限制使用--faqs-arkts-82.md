---
title: "是否支持在TS文件中加载ArkTS文件，TS是否会被限制使用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-82
fileName: faqs-arkts-82
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:32"
---
# 是否支持在TS文件中加载ArkTS文件，TS是否会被限制使用

不支持在TS文件中调用ArkTS文件。对于ArkTS中禁用的语法，例如：with语句等，可以考虑在TS文件中编写相关内容，再在ArkTS文件中调用。

不会限制使用TS/JS文件，但会在TS/JS文件中限制import ets文件。
