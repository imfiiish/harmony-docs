---
title: "如何通过hdc命令清除手机中应用的缓存"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/performance-analysis-kit-faq-0013
fileName: performance-analysis-kit-faq-0013
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 运维 > 常见问题"
updated: "2026-10-27 03:20:13"
---
# 如何通过hdc命令清除手机中应用的缓存

**Q：如何通过hdc命令清除手机中应用的缓存？**

**A**：清除数据：使用hdc shell bm clean -d -n命令，后跟应用包名。

清除缓存：使用hdc shell bm clean -c -n命令，后跟应用包名。
