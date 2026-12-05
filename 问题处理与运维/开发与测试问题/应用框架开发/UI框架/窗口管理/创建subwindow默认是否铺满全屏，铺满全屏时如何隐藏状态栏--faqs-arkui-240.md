---
title: "创建subwindow默认是否铺满全屏，铺满全屏时如何隐藏状态栏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-240
fileName: faqs-arkui-240
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 窗口管理"
updated: "2026-10-27 10:01:33"
---
# 创建subwindow默认是否铺满全屏，铺满全屏时如何隐藏状态栏

子窗口默认不铺满全屏。要设置窗口全屏模式时状态栏的可见模式，需调用setWindowSystemBarEnable方法，此方法必须由主窗口调用。

**参考链接**

[setWindowSystemBarEnable](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#setwindowsystembarenable9)
