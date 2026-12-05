---
title: "Is the subwindow created by default in full screen? How do I hide the status bar when the window is in full screen?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-240
fileName: faqs-arkui-240
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:06"
---
# Is the subwindow created by default in full screen? How do I hide the status bar when the window is in full screen?

By default, subwindows are not displayed in full screen. To set the visibility mode of the status bar when the window is in full screen, call **setWindowSystemBarEnable**. This API can be called only by the main window.

**Reference**

[setWindowSystemBarEnable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowsystembarenable9)
