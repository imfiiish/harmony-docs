---
title: "How do I resolve the 'The type of target device does not match the device type configured by module: xxx' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-141
fileName: faqs-compiling-and-building-141
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:41"
---
# How do I resolve the "The type of target device does not match the device type configured by module: xxx" error?

**Symptom**

The "The type of target device does not match the device type configured by module: xxx" error is reported during compilation.

**Possible Causes**

The type of the specified target device does not match the device type configured for the module.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/ND64EKZTRZKYIkP-F7i17A/en-us_image_0000002194158392.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D62EBEBBB413F4C8078C15FE222C3DC93315201A2D04DA0944D70D9C15AED3C)

**Solution**

1. Make sure the device types specified under targets in the build-profile.json5 file in the module directory contain the required device type.
2. Make sure the deviceTypes field configured in src/main/module.json5 in the module directory contains the required device type.
3. Check whether the hvigorfile.ts or Hvigor Script Files contains any code that might modify the deviceTypes settings of the module. If such code exists, ensure that the final settings include the required device type.
