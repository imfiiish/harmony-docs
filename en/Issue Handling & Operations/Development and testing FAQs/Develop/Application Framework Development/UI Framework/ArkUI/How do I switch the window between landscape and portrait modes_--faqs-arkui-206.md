---
title: "How do I switch the window between landscape and portrait modes?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-206
fileName: faqs-arkui-206
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# How do I switch the window between landscape and portrait modes?

Call **setPreferredOrientation(orientation: Orientation, callback: AsyncCallback<void>): void**, setting **orientation** to **AUTO_ROTATION**, which indicates the auto-rotation mode. The sample code is as follows:

```
let orientation = window.Orientation.AUTO_ROTATION;
try{
  windowClass.setPreferredOrientation(orientation, (err) => {
    if(err.code){
      console.error('Failed to set window orientation. Cause: ' + JSON.stringify(err));
      return;
    }
    console.info('Succeeded in setting window orientation.');
  });
}catch (exception) {
  console.error('Failed to set window orientation. Cause: ' + JSON.stringify(exception));
}
```

**Reference**

[setPreferredOrientation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#setpreferredorientation9)
