---
title: "应用如何设置隐藏顶部的状态栏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-193
fileName: faqs-arkui-193
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:46"
---
# 应用如何设置隐藏顶部的状态栏

在UIAbility的onWindowStageCreate生命周期中，设置setWindowSystemBarEnable接口。

```
onWindowStageCreate(windowStage: window.WindowStage): void {
  windowStage.getMainWindowSync().setWindowSystemBarEnable([])
  // ...
}
```

**参考链接**

[窗口沉浸式](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/immersive-window-feature)
