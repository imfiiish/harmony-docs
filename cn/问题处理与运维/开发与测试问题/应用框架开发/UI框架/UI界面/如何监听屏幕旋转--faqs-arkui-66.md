---
title: "如何监听屏幕旋转"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-66
fileName: faqs-arkui-66
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:38"
---
# 如何监听屏幕旋转

可以使用媒体查询接口监听屏幕旋转。参考代码如下：

```
import { mediaquery, UIContext } from '@kit.ArkUI';
const context = AppStorage.get("context") as UIContext;
let listener = context.getMediaQuery().matchMediaSync('(orientation: landscape)'); // Listen for landscape screen events
function onPortrait(mediaQueryResult: mediaquery.MediaQueryResult) {
  if (mediaQueryResult.matches) {
    // do something here
  } else {
    // do something here
  }
}
listener.on('change', onPortrait) // Register callback
listener.off('change', onPortrait) // Unregister callback
```

**参考链接**

[@ohos.mediaquery (媒体查询)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-mediaquery)
