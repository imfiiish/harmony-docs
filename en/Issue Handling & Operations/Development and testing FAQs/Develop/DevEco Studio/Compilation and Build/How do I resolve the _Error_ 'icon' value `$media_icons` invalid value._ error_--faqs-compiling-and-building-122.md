---
title: "How do I resolve the 'Error: 'icon' value `$media:icons` invalid value.' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-122
fileName: faqs-compiling-and-building-122
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:40"
---
# How do I resolve the "Error: 'icon' value `$media:icons` invalid value." error?

**Symptom**

Compilation error:

```
ERROR: Failed :entry:default@CompileResource...
ERROR: Tools execution failed.
Error: ref `$media:icons` don't be defined.
Error: 'icon' value `$media:icons` invalid value.
at D:\project\process_profile\default\module.json
Detail: Please check the message from tools.
```

**Possible Causes**

When a referenced resource does not exist, the file path indicated by the compilation error is the build directory.

**Common Scenarios**

1. The resource file is not added.
2. The resource file is deleted accidentally.

**Solution**

Search globally for the resource ID indicated by the error by clicking the search button in the upper right corner to check whether the erroneous resource exists.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/nVXnaSCDR1OKj7RhR6nOsA/en-us_image_0000002262335589.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=690A517B37EA9773297B89411ABD562550550C5FB7F56F1EAC8F1E8575456708)
