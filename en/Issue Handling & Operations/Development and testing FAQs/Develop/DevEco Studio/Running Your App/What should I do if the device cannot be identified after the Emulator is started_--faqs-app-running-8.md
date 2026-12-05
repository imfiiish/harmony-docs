---
title: "What should I do if the device cannot be identified after the Emulator is started?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-running-8
fileName: faqs-app-running-8
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Running Your App"
updated: "2026-05-15 01:46:24"
---
# What should I do if the device cannot be identified after the Emulator is started?

**Symptom**

Scenario 1: During debugging, if HAP fails to be installed and "Device not found or connected" is reported, check whether the device is correctly connected.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/DHd6o6RSTPGea3LXeAANnA/en-us_image_0000002229603797.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=F399728CF68ED12484DDA2B61D2A47A9A30A28E31B3975737C80DD7CA8FDAE2F)

Scenario 2: DevEco Studio cannot identify the connected device and "No device" is reported.

**Possible Causes**

The hdc process or Emulator is abnormal.

Solution

1. Run the following command to stop the hdc process, and then reconnect to the device:
  ```
  hdc kill
  ```
2. If the issue persists, restart the Emulator, and try again.
