---
title: "How do I resolve the 'Invalid tag 'xxx' at 'xxx/xxx.json5'.' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-148
fileName: faqs-compiling-and-building-148
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:42"
---
# How do I resolve the "Invalid tag 'xxx' at 'xxx/xxx.json5'." error?

**Symptom**

The "Invalid tag 'xxx' at 'xxx/xxx.json5'." error is reported during compilation.

**Possible Causes**

In the indicated **parameterFile** configuration file, the tag used for the parameter defined in the **oh-package.json5** file in the project root directory contains invalid characters.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/HY7Zut_vSi-RmJy3MeP3tw/en-us_image_0000002229758505.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED78813F1F78171E3B75BAC201D9A64EB222F940E0DAD35999707560D1852100)

**Solution**

Make sure the tag starts with a letter or digit, contains a maximum of 60 characters consisting of only letters, digits, periods (.), hyphens (-), and underscores (_), and is not **latest**.
