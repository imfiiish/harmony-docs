---
title: "What should I do when the message 'failed to install bundle. install debug type not same' is displayed during HAP installation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-57
fileName: faqs-package-structure-57
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:37"
---
# What should I do when the message "failed to install bundle. install debug type not same" is displayed during HAP installation?

**Cause**

The debugging information of the HAP to be installed is inconsistent with that of the HAP already installed on the device.

**Solution**

1. Check the debug configuration of the application on the device, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/sy-dk-fxQWiyoQOyoXvW3w/en-us_image_0000002229758797.png?HW-CC-KV=V1&HW-CC-Date=20261205T130703Z&HW-CC-Expire=31536000000&HW-CC-Sign=AED8E0682FF48FE3DC9521ED7770FCCF34FA12C445C23CB8D849A7EE7575A71A)
2. Check whether the value of the debuggable field (default value: false) in the build-profile.json5 file of the module is the same as the debug configuration. If they are different, change them to be the same.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/IFJvcNkkRwCUNjFhtGtsgQ/en-us_image_0000002229604297.png?HW-CC-KV=V1&HW-CC-Date=20261205T130703Z&HW-CC-Expire=31536000000&HW-CC-Sign=A3F2B4CBAC4B275D6CF4A73A3053CF476AC75025D70204B716E748E88057D3A9)
