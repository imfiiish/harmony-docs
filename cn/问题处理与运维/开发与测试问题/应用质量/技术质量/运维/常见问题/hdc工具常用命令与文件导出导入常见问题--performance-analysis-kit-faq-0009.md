---
title: "hdc工具常用命令与文件导出导入常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/performance-analysis-kit-faq-0009
fileName: performance-analysis-kit-faq-0009
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 运维 > 常见问题"
updated: "2026-10-27 03:20:13"
---
# hdc工具常用命令与文件导出导入常见问题

**Q：hdc工具导出/导入文件等常用hdc命令有哪些？**

**A**：导出文件：hdc file recv 手机路径。

电脑路径导入文件：hdc file send 电脑路径。

查看已连接设备：hdc list targets。

手机常亮：hdc shell power-shell setmode 602。

查看OUC进程：ps -ef|grep com.huawei.hmos.ouccom.ohos.updateapp。

查看DUE进程：ps -ef|grep updater_sa。
