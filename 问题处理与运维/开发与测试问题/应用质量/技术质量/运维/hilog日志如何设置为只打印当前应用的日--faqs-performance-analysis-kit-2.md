---
title: "hilog日志如何设置为只打印当前应用的日"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-analysis-kit-2
fileName: faqs-performance-analysis-kit-2
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 运维"
updated: "2026-10-27 03:19:50"
---
# hilog日志如何设置为只打印当前应用的日

使用hilog命令行工具来过滤保留当前应用的日志。

```
hilog -T xxx 按tag过滤; 
hilog –D xxx 按domain过滤; 
hilog -e 对日志内容匹配，支持正则表达式。支持tag, domain, pid等多重过滤,组合过滤以及反向过滤;
```
