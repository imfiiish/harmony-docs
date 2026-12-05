---
title: "How do I keep the keyboard focused in a subwindow?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-341
fileName: faqs-arkui-341
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# How do I keep the keyboard focused in a subwindow?

**Solution**

You can use the [keepKeyboardOnFocus](https://developer.huawei.com/consumer/en/doc/harmonyos-references/arkts-apis-window-window#keepkeyboardonfocus11) API of the window to keep the soft keyboard created by others when a window has focus. This API takes effect only for a system window or an application subwindow. Before calling this API, ensure that the window has been focused. This API is valid only when the soft keyboard is created by another window.
