---
title: "What should I do if 'Failed to connect to unix-abstract-connect' is displayed when C++ debugging is started?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-25
fileName: faqs-app-debugging-25
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:32"
---
# What should I do if "Failed to connect to unix-abstract-connect" is displayed when C++ debugging is started?

**Symptom**

The error message "Failed to connect to unix-abstract-connect://\*\*\*\*\*\*\*\*\*.sock: Connection shut down by remote side while waiting for reply to initial handshake packet" is displayed when C++ debugging is started.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/eQBBdTVJTdiknhzoQX8FyQ/en-us_image_0000002194158920.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=40857332F7CD9B1C9EDD455963EBE428682CEEFA5D2DAFAB960038D805C3D659)

**Solution**

1. Make sure the device image version matches the DevEco Studio version.
2. If a release certificate is used for signing, switch to a debug certificate and perform signing again.
3. Go to /data/local/tmp/debugserver/ and delete the folder with the same name as the application package.
