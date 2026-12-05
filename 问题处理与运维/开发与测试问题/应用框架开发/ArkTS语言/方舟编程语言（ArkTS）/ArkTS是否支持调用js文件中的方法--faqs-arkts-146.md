---
title: "ArkTS是否支持调用js文件中的方法"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-146
fileName: faqs-arkts-146
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:45"
---
# ArkTS是否支持调用js文件中的方法

**问题描述**

ArkTS是否支持调用js文件中的方法，如果支持，能否提供一下ArkTS与js交互的代码样例?

**解决措施**

ets文件调用js文件和正常ts/ets模块一样，import然后调用就行。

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

JsLib.js文件中的demo如下：

```
export function jsFunc(){
    console.info("this is a js function");
}
```
