---
title: "测试过程中没有显示用例包步骤且指标监控中无数据"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-regression-test-17
fileName: faqs-regression-test-17
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing > 回归测试"
updated: "2026-10-27 03:15:28"
---
# 测试过程中没有显示用例包步骤且指标监控中无数据

在用例脚本中，导入并使用hypium.advance.deveco_testing.step中的Step函数标记步骤（from hypium.advance.deveco_testing.step import Step）。否则，回归测试过程中无法正确读取测试步骤，导致指标监控为空。
