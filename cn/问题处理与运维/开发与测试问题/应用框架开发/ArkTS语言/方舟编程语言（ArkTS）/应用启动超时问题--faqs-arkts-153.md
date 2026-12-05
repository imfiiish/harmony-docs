---
title: "应用启动超时问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-153
fileName: faqs-arkts-153
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:46"
---
# 应用启动超时问题

#### 问题现象

应用启动时长时间停留在启动页面，最终显示"Timeout"错误提示。

#### 背景知识

在HTTP请求过程中，CURL库返回的错误代码28（CURLcode 28）表示请求超时（Operation timeout）。

#### 问题定位

通过分析应用日志，发现关键错误信息：

```
E [http_exec.cpp 330] CURLcode result 28   // 请求耗时超时
```

同时观察到完整的请求耗时日志：

```
[http_exec.cpp 429] taskid=-2147483648, size:0, dns:0.378, connect:0.000, tls:0.000, firstSend:0.000, firstRecv:0.000, total:60001.334, redirect:0.000
```

#### 分析结论

请求总耗时达到60秒（60001ms）后超时，DNS解析耗时378ms，但后续链接未能建立。

#### 修改建议

配置服务器，确保服务器能够正常连接。
