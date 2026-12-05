---
title: "如何判断文件是不是目录"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-file-manager-45
fileName: faqs-local-file-manager-45
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地文件管理"
updated: "2026-10-27 10:01:19"
---
# 如何判断文件是不是目录

判断文件是否为目录可以使用方法 fileIo.statSync(dirPath).isDirectory()。返回结果为 true 表示是目录。

**参考链接**

[isDirectory](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-file-fs#isdirectory)
