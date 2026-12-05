---
title: "How do I keep the screen always on?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-196
fileName: faqs-arkui-196
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# How do I keep the screen always on?

Obtain a **Window** instance, and then call **setWindowKeepScreenOn** to keep the screen always on.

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

**Reference**

[setWindowKeepScreenOn](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowkeepscreenon9)
