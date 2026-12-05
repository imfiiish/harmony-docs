---
title: "Does ArkTS allow the calling of methods in JavaScript files?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-146
fileName: faqs-arkts-146
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:47:04"
---
# Does ArkTS allow the calling of methods in JavaScript files?

**Question**

Does ArkTS allow the calling of methods in JavaScript files? If yes, can you provide sample code of ArkTS interacting with JavaScript?

**Answer**

To use a JavaScript file in an .ets file, simply import and invoke it exactly as you would import and invoke any ts or ets module.

```
import {jsFunc} from './JsLib';
@Entry
@Component
struct Index {

  build() {
    Column({ space: 20 }) {
      Text("Import Js Demo")
      Button("Call Js")
        .onClick(() => {
          jsFunc(); // Call jsFunc from js file
        })
    }
    .width("100%")
    .height("100%")
    .padding(10)
  }
}
```

The demo in the **JsLib.js** file is as follows:

```
export function jsFunc(){
    console.info("this is a js function");
}
```
