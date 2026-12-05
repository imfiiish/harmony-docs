---
title: "内存泄漏的定位日志为什么是乱码"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-stability-basic-quality-test-2
fileName: faqs-stability-basic-quality-test-2
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing > 专项测试 > 稳定性基础质量测试"
updated: "2026-10-27 03:15:29"
---
# 内存泄漏的定位日志为什么是乱码

系统自动抓取的调用栈文件（memleak native --[process_name]--[pid]--[timestamp].txt）无法直接在DevEco Studio中打开。需要将文件后缀名修改为.nas，然后使用DevEco Studio-Profiler-打开并分析。
