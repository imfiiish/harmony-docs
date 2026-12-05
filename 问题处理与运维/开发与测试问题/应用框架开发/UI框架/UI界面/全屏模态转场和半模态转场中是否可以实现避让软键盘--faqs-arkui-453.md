---
title: "全屏模态转场和半模态转场中是否可以实现避让软键盘"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-453
fileName: faqs-arkui-453
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:46"
---
# 全屏模态转场和半模态转场中是否可以实现避让软键盘

全屏模态转场不支持软键盘避让功能，半模态可以通过设置keyboardAvoidMode属性来实现软键盘的避让，由于全屏模态转场会占据整个屏幕空间，系统默认不处理软键盘避让；而半模态转场可通过keyboardAvoidMode属性动态调整布局位置，可参考：[SheetKeyboardAvoidMode枚举说明](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#sheetkeyboardavoidmode13枚举说明)。
