---
title: "What should I do if 'error: failed to start ability' is displayed during HAP installation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-23
fileName: faqs-app-debugging-23
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:26"
---
# What should I do if "error: failed to start ability" is displayed during HAP installation?

**Symptom**

The error message "error: failed to start ability error: ability visible false deny request" is displayed during HAP installation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/u7h4UDJJR8OzmUhk4hH9_w/en-us_image_0000002229758621.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=328E493B483214C3161090CC9922C73B3E19AE533DCB366BBFF3CC4C99F0080D)

**Solution**

- For project developed using the stage model, open the module.json5 file and set exported under abilities to true.
- For project developed using the FA model, open the config.json file and set visible under abilities to true.
