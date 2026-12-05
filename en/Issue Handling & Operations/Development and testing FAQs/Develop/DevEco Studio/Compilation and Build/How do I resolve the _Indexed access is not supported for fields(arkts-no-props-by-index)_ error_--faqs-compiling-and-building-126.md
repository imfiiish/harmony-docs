---
title: "How do I resolve the 'Indexed access is not supported for fields(arkts-no-props-by-index)' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-126
fileName: faqs-compiling-and-building-126
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:40"
---
# How do I resolve the "Indexed access is not supported for fields(arkts-no-props-by-index)" error?

**Symptom**

Dynamically accessing fields of a class or interface results in a compilation error with the message: "Indexed access is not supported for fields (arkts-no-props-by-index)."

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/KlJPpNNOQTOxmywleJ0tPA/en-us_image_0000002229604089.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=9AB7DD8433EE6150FD1A97C5D7347E38331FB12B117C96D97F5749BA9725E79C)

**Solution**

Modify the code.

```
getValue(breakpoint: string): T {
  return Reflect.get(this.options, breakpoint) as T;
}
```
