---
title: "What should I do if 'Failed to get the device apiVersion' is reported when a project is run on the local Emulator?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-running-5
fileName: faqs-app-running-5
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Running Your App"
updated: "2026-05-15 01:46:20"
---
# What should I do if "Failed to get the device apiVersion" is reported when a project is run on the local Emulator?

**Symptom**

The error "Failed to get the device apiVersion" is reported when a project is run on the local Emulator.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/gGUGujMDT76LEHV7rZcr8Q/en-us_image_0000002194317932.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=C593B6879447C80AFAE5695E96FA7C229B9BAABBB87F530B38E4BB7235A6E85A)

**Solution**

Run the project again in either of the following ways:

- In the Local Emulator window, click Wipe User Data to clear the Emulator data, restart the Emulator, and run the project again.
- Open the command line tool, go to the default/base/toolchains directory under the HarmonyOS SDK installation directory, and run the following command to restart the hdc server:
  ```
  ./hdc kill -r
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/UxQgjNiwT5CI1vNvtwoDnQ/en-us_image_0000002229758185.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=534F1FBDD4B99038580D271B6001389EFDDC17DD4D4238A9366ECD6AD384548A)
