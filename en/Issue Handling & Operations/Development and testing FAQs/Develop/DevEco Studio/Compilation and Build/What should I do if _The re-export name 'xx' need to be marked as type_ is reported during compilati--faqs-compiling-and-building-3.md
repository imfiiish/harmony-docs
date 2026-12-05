---
title: "What should I do if 'The re-export name 'xx' need to be marked as type' is reported during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-3
fileName: faqs-compiling-and-building-3
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:20"
---
# What should I do if "The re-export name 'xx' need to be marked as type" is reported during compilation?

**Symptom**

After DevEco Studio is upgraded to 3.1 Beta2 Release, the warning "The re-export name 'T' need to be marked as type, please use 'export type'" is displayed during the compilation of a project using API version 9 in the stage model.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/IF8jeEdKTuy4nZf7Ko4JAA/en-us_image_0000002229604241.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC2C51770E05CAB95CBD982053A818289082529F179815B728D8B3BE843F2E4E)

**Solution**

Modular compilation is enabled by default in DevEco Studio 3.1 Beta2 Release. If the **re-export** syntax exists in the application, a warning will be triggered. The following example should be avoided:

```
  // index.ets
  import {test} from "./test"
  export {test}
  let b : test = {a : 'index'}

  // test.ets
  export interface test {
    a: string
  }
  let obj : test = {a : 'string'}
```

The type symbol declared in the .ets or .ts module will be eliminated in the compiled .js module, while the **import** statement will be retained. If an explicit **type** symbol is not added to the import statement, the corresponding type symbol cannot be found.

In this case, you can add an explicit **type** symbol to the **import** statement so that the .js module can find the type-related imports during runtime.

```
import type {test} from "./test"  //Here, add a type declaration
export {test}
let b : test = {a : 'index'}
```

```
// test.ets
export interface test {
  a: string
}
let obj : test = {a : 'string'}
```
