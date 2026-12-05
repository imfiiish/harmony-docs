---
title: "如何实现文件不存在则创建文件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-file-manager-3
fileName: faqs-local-file-manager-3
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地文件管理"
updated: "2026-10-27 10:01:10"
---
# 如何实现文件不存在则创建文件

可以通过调用fileIo.open函数来实现，open(path: string, mode?: number)，指定第二个参数mode为fileIo.OpenMode.CREATE，表示如果文件不存在，则创建文件。

**参考链接**

[文件管理](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-file-fs)
