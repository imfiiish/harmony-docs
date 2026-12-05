---
title: "What should I do if 'Could not load ${file1} (imported by ${file2}): Maximum call stack size exceeded' is reported during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-8
fileName: faqs-compiling-and-building-8
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:24"
---
# What should I do if "Could not load ${file1} (imported by ${file2}): Maximum call stack size exceeded" is reported during compilation?

**Symptom**

The stage model project fails to be compiled and built, and "ERROR: Could not load ${file1} (imported by ${file2}): Maximum call stack size exceeded" is reported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/KXkcZ4lrQr6pNgjTdg_xvw/en-us_image_0000002229758241.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A0C0ABDECF767D601E0C5D2779B583BFC30E0897D09584647FB20B1C7397F32)

**Solution**

This issue occurs because **file1** is located outside the current project. The procedure is as follows:

1. Right-click the project and choose New > Module... from the shortcut menu.
2. Select the Static Library template.
3. Add the HAR reference to dependencies in build-profile.json.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/hGuBllD0TmmloUA5t9K7yg/en-us_image_0000002194158380.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=4282F1848D933EF8483BD3B53D16B57FA439053CE4EA0710E6E98FEB50F9378A)
