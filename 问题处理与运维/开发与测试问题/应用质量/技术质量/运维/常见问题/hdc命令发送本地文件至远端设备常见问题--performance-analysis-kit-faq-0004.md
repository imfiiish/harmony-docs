---
title: "hdc命令发送本地文件至远端设备常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/performance-analysis-kit-faq-0004
fileName: performance-analysis-kit-faq-0004
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 运维 > 常见问题"
updated: "2026-10-27 03:20:12"
---
# hdc命令发送本地文件至远端设备常见问题

**Q：如何用hdc命令将本地文件发送至远端设备？**

**A**：从本地向远端设备发送文件，命令格式如下：

```
hdc file send local remote
```

local 表示本地待发送的文件路径，remote 表示远程待接收的文件路径。

使用方法：

```
hdc file send E:\example.txt /data/local/tmp/example.txt
```

参考链接：[hdc-文件相关命令](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hdc#文件传输)。
