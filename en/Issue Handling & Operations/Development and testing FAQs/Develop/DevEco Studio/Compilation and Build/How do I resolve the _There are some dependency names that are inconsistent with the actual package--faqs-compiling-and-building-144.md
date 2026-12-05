---
title: "How do I resolve the 'There are some dependency names that are inconsistent with the actual package names.' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-144
fileName: faqs-compiling-and-building-144
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:42"
---
# How do I resolve the "There are some dependency names that are inconsistent with the actual package names." error?

**Symptom**

The dependency name does not match the package name.

**Possible Causes**

The specified dependency name does not match the name defined in the **oh-package.json5** file of the corresponding dependency package.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/jEVwSetITa6eAgXiH0OvrQ/en-us_image_0000002229758445.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=17A84CF377A75C7233BC8EC21EFED3BE29B1F6DDDA06823ABCB564872C23FF72)

**Solution**

Change the dependency name to match the name defined in the **oh-package.json5** file of the corresponding dependency package.
