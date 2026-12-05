---
title: "fileIo.write是否支持utf-8之外的编码格式"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-file-manager-11
fileName: faqs-local-file-manager-11
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地文件管理"
updated: "2026-10-27 10:01:12"
---
# fileIo.write是否支持utf-8之外的编码格式

**问题描述**

1.希望fileIo.write支持utf-8之外的编码格式，目前只支持utf-8。

2.TextEncoder等工具类支持多种编码格式，与其他API保持一致。

**解决措施**

当前不支持其他格式。API能力允许开发者通过编写代码在内存中进行编码转换，并将结果直接存储到ArrayBuffer中，然后保存到文件中。
