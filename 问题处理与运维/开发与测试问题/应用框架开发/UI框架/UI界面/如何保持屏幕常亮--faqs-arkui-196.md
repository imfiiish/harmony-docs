---
title: "如何保持屏幕常亮"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-196
fileName: faqs-arkui-196
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:46"
---
# 如何保持屏幕常亮

获取窗口实例对象后，调用setWindowKeepScreenOn方法可设置屏幕是否常亮。

```
let isKeepScreenOn: boolean = true;
let windowClass: window.Window = window.findWindow("test");
try {
  windowClass.setWindowKeepScreenOn(isKeepScreenOn, (err: BusinessError) => {
    const errCode: number = err.code;
    if (errCode) {
      console.error('Failed to set the screen to be always on. Cause: ' + JSON.stringify(err));
      return;

    }
    console.info('Succeeded in setting the screen to be always on.');
  });
} catch (exception) {
  console.error('Failed to set the screen to be always on. Cause: ' + JSON.stringify(exception));
}
```

**参考链接**

[setWindowKeepScreenOn](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#setwindowkeepscreenon9)
