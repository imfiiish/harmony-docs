---
title: "pthread创建的线程中如何读取rawfile"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-23
fileName: faqs-arkts-23
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:28"
---
# pthread创建的线程中如何读取rawfile

可在线程安全函数中读取。

1. 在UI主线程中获取并保存资源文件对象。
2. 创建线程安全的函数。
3. 在非UI主线程中调用线程安全函数。
4. 在线程安全函数中，读取rawfile目录下的文件资源。
