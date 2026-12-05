---
title: "Can't find component with [BY.text('XXX')] 的报错是什么原因"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-scenario-based-performance-test-2
fileName: faqs-scenario-based-performance-test-2
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing > 专项测试 > 场景化性能测试"
updated: "2026-10-27 03:15:29"
---
# Can't find component with [BY.text('XXX')] 的报错是什么原因

1. 查找控件时，如果场景中不存在该控件，检查是否符合预期。
2. 查找条件中可能包含不可视字符。可以从UiViewer中找到对应控件并复制其信息。
3. 如果与上一步的时间间隔过短，查找控件时界面可能尚未完全加载，导致控件未出现。
  可能由于脚本问题，查找控件时会进入非预期场景，例如在前面的步骤中进入了另一个界面，此时界面中不存在该控件。
