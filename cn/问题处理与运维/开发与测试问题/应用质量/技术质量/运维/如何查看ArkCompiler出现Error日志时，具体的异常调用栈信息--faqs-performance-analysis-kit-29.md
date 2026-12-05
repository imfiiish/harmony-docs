---
title: "如何查看ArkCompiler出现Error日志时，具体的异常调用栈信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-analysis-kit-29
fileName: faqs-performance-analysis-kit-29
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 运维"
updated: "2026-10-27 03:19:55"
---
# 如何查看ArkCompiler出现Error日志时，具体的异常调用栈信息

Native抛异常，如需查看backtrace，运行以下命令。

打开异常栈：

```
hdc shell param set persist.ark.properties 0x125c 
hdc shell reboot
```

恢复默认值：

```
hdc shell param set persist.ark.properties 0x105c 
hdc shell reboot
```
