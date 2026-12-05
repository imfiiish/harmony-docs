---
title: "hilog应用日志过滤设置常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/performance-analysis-kit-faq-0002
fileName: performance-analysis-kit-faq-0002
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 运维 > 常见问题"
updated: "2026-10-27 03:20:12"
---
# hilog应用日志过滤设置常见问题

**Q：hilog日志如何设置为只打印当前应用的日志？**

**A**：使用hilog命令行工具来过滤保留当前应用的日志。

```
hilog -T xxx 按tag过滤; 
hilog –D xxx 按domain过滤; 
hilog -e 对日志内容匹配，支持正则表达式。支持tag, domain, pid等多重过滤,组合过滤以及反向过滤;
```
