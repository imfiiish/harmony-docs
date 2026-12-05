---
title: "如何在使用子窗口时保持键盘获焦"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-341
fileName: faqs-arkui-341
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 窗口管理"
updated: "2026-10-27 10:01:33"
---
# 如何在使用子窗口时保持键盘获焦

**解决措施**

可以使用窗口@ohos.window的[keepKeyboardOnFocus](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#keepkeyboardonfocus11)接口，该接口可在窗口获焦时保留由其他窗口创建的软键盘，但仅支持系统窗口与应用子窗口，调用此接口前需确保窗口已获得焦点，且仅当软键盘由其他窗口创建时才有效。
