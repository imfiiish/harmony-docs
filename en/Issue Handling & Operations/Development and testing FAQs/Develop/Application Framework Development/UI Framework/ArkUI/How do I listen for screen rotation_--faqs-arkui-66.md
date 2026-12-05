---
title: "How do I listen for screen rotation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-66
fileName: faqs-arkui-66
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:01"
---
# How do I listen for screen rotation?

To listen for screen rotation events, use the media query API. The sample code is as follows:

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

**Reference**

[@ohos.mediaquery (Media Query)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-mediaquery)
