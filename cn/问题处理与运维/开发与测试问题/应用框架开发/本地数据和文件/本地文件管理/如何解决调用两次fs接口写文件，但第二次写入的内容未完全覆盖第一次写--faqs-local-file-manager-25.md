---
title: "如何解决调用两次fs接口写文件，但第二次写入的内容未完全覆盖第一次写入的内容的问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-file-manager-25
fileName: faqs-local-file-manager-25
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地文件管理"
updated: "2026-10-27 10:01:18"
---
# 如何解决调用两次fs接口写文件，但第二次写入的内容未完全覆盖第一次写入的内容的问题

清空文件时必须要设置OpenMode.TRUNC，默认覆盖模式(WRITE_ONLY)只是覆盖不会清除，TRUNC模式会先清空文件内容。参考代码如下：

```
fileIo.openSync(dst, fileIo.OpenMode.WRITE_ONLY | fileIo.OpenMode.TRUNC | fileIo.OpenMode.CREATE);
```
