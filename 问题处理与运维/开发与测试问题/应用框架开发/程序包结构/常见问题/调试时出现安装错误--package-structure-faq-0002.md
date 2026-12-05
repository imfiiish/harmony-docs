---
title: "调试时出现安装错误"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/package-structure-faq-0002
fileName: package-structure-faq-0002
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序包结构 > 常见问题"
updated: "2026-10-27 03:20:21"
---
# 调试时出现安装错误

**Q：使用发布证书进行调试时出现安装错误：Install Failed: error: failed to install bundle.如何解决？**

A：应用市场发布的证书无法通过非应用市场渠道安装。 若要测试发布证书应用，可以参考以下2种方式：

- API ≤ 9 的应用请使用开放式测试。
- API ≥ 10的应用请使用邀请测试和公开测试。
