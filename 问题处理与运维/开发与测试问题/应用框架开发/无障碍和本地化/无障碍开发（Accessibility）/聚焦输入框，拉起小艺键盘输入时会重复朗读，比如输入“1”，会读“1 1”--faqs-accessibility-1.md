---
title: "聚焦输入框，拉起小艺键盘输入时会重复朗读，比如输入“1”，会读“1 1”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-accessibility-1
fileName: faqs-accessibility-1
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 无障碍和本地化 > 无障碍开发（Accessibility）"
updated: "2026-10-27 03:20:21"
---
# 聚焦输入框，拉起小艺键盘输入时会重复朗读，比如输入“1”，会读“1 1”

在开启屏幕朗读下，在触摸输入时，小艺键盘会发送主动播报事件给屏幕朗读应用，播报事件中对应内容，此时又收到编辑框（TextArea、TextInput、SearchField、RichEditor）文本变化事件，播报输入的上屏内容，从而出现了重复朗读键盘输入内容的现象。
