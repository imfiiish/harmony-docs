---
title: "What should I do if 'FileTransfer Failed: Error while Deploy Hap' is displayed during HAP installation on DevEco Studio?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-35
fileName: faqs-app-debugging-35
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:34"
---
# What should I do if "FileTransfer Failed: Error while Deploy Hap" is displayed during HAP installation on DevEco Studio?

**Symptom**

The error message "FileTransfer Failed: Error while Deploy Hap" is displayed during HAP installation on DevEco Studio.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/xsdsnT4jTP2NA9SjCJd73Q/en-us_image_0000002215508376.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8D838BC356D671DE678C5645A127243B59DDF3ECDA0FD545F66CEF74B316B46)

**Solution**

If a real device is used: Replace the data cable or the USB port on the PC and try again.

If the Emulator is used:

- In the device list window of the local emulator, click Wipe User Data to clear the emulator data, start the emulator, and run the project again.
- Open the command line tool, go to sdk\default\openharmony\toolchains in the DevEco Studio installation directory, run the hdc kill -r command, and start the emulator and run the project again.
