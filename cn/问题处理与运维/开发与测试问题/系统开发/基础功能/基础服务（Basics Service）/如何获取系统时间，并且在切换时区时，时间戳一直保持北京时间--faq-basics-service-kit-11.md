---
title: "如何获取系统时间，并且在切换时区时，时间戳一直保持北京时间"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faq-basics-service-kit-11
fileName: faq-basics-service-kit-11
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 基础功能 > 基础服务（Basics Service）"
updated: "2026-10-27 03:22:19"
---
# 如何获取系统时间，并且在切换时区时，时间戳一直保持北京时间

使用[systemDateTime.getTime()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-date-time#systemdatetimegettime10)可以获取自Unix纪元以来经过的时间。getTime获取的是Unix时间戳，Unix时间戳和时区无关，在任何时区返回的值都是一致的。
