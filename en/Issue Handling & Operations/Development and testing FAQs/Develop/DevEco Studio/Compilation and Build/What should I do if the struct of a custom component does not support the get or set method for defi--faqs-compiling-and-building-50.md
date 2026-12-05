---
title: "What should I do if the struct of a custom component does not support the get or set method for defining member variables?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-50
fileName: faqs-compiling-and-building-50
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:37"
---
# What should I do if the struct of a custom component does not support the get or set method for defining member variables?

**Symptom**

After the build function of DevEco Studio is used, the **get** and **set** code logic is not generated in the build result.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/PcczD4qZSdC6c03g7NXE0g/en-us_image_0000002229758625.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2729052CC39CFB027B83D2B42B7DB3370F23720C625A1B94E1FEBB022B4EFE6)

The following is an example of incorrect code:

```
@Entry
@Component
struct GetSetDemo {
  private get value(): string {
    return "Hello";
  }
  private set value(value: string) {
    this.value = value;
  }

  build() {
    Row() {
      Column() {
        Text("Hello World")
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
      }
    }
  }
}
```

**Solution**

1. Use the following method to replace the **get** method:

private value: string = "Hello";

2. Use the following method to replace the **set** method:

this.value = "World";
