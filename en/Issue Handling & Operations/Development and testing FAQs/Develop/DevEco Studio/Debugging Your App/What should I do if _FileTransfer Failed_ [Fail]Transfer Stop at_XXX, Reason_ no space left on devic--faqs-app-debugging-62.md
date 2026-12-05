---
title: "What should I do if 'FileTransfer Failed: [Fail]Transfer Stop at:XXX, Reason: no space left on device' is displayed during HAP installation on DevEco Studio?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-62
fileName: faqs-app-debugging-62
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:35"
---
# What should I do if "FileTransfer Failed: [Fail]Transfer Stop at:XXX, Reason: no space left on device" is displayed during HAP installation on DevEco Studio?

**Symptom**

The error message "FileTransfer Failed: [Fail]Transfer Stop at:XXX, Reason: no space left on device" is displayed during HAP installation on DevEco Studio.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/EabY8_nbSYisnrQ6023YKg/en-us_image_0000002356614812.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=581A9CBF8AF9895CD1AD9B1A2DF5F971073CF2EBD31846627719BE4BEAF8CDBB)

**Solution**

The device has insufficient disk space so that data cannot be written. Check the device disk space. If the Emulator is used, click **Wipe User Data** to clear the data, and then restart the Emulator.
