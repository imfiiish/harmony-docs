---
title: "What should I do if the hdc cannot access the device after installing the VPN software astrill?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-performance-analysis-kit-68
fileName: faqs-performance-analysis-kit-68
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Quality > Technical Quality > O&M"
updated: "2026-05-15 01:47:00"
---
# What should I do if the hdc cannot access the device after installing the VPN software astrill?

**Symptom**

The hdc cannot access the device. The **hdc list targets -v** command returns the "unknown" status.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/STL29Wy3RtmOit6KQPzl6w/en-us_image_0000002474863621.png?HW-CC-KV=V1&HW-CC-Date=20261205T130702Z&HW-CC-Expire=31536000000&HW-CC-Sign=87914E1F1E33A72467B967A692ECB713A4E1BFECE21A77A9DB37B1C494DF4D08)

Viewing the **hdc.log**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/1SbTHw9GQ0-6GyXuTHTjow/en-us_image_0000002474943789.png?HW-CC-KV=V1&HW-CC-Date=20261205T130702Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E3D6D6A103EFF1AFABA3FA8F01B7140B2C1E7CD82E3273FED4B88DD0EF17E90)

**Possible Causes**

There are system compatibility issues. This problem occurs when the VPN tool astrill is installed on Windows 10.

**Solution**

- For the current hdc version, you are advised to uninstall the VPN software, rather than simply closing it.
- Upgrade to the latest version by referring to the hdc Version Mappings and try again.
