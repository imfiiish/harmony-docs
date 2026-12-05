---
title: "What should I do if 'compatibleSdkVersion and releaseType of the app do not match the apiVersion and releaseType on the device.' is displayed during HAP installation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-22
fileName: faqs-app-debugging-22
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:25"
---
# What should I do if "compatibleSdkVersion and releaseType of the app do not match the apiVersion and releaseType on the device." is displayed during HAP installation?

**Symptom**

The error message "compatibleSdkVersion and releaseType of the app do not match the apiVersion and releaseType on the device." is displayed during HAP installation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/aWgTbyFdSsaB7XMhr5yyHg/en-us_image_0000002247307937.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=881BFF69109F7F23288FE0C291B859A8B9F5C835FB792A1E5051E7B8C8755639)

**Solution**

This issue occurs because the minimum compatible SDK version configured in your project is later than the device image version.

You can run the **hdc shell param get const.ohos.apiversion** command to query the API version of the current device and compare it with the API version of the **compatibleSdkVersion** field configured in the project-level **build-profile.json5** file. If the versions do not match, adopt the following solutions:

Solution 1: Upgrade the device image version to match the version required by your project. You can do this through the system settings on the device.

Solution 2: Decrease the API version of your project. Click in the upper right corner ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/o5Nz3KmBSmmdmynTHHvg5w/en-us_image_0000002489396138.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=4CBD8D358A3726AAE01A472B840A444B851BE50B7481FDCB1D235A30CBCF58C7) of DevEco Studio and select a lower version for Compatible SDK.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/Dyky1TNSSq2xaJVn1s4jjQ/en-us_image_0000002521676021.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A58BAF21C4EEA987A2DB269461E97A86F81EE8298DEF1AB9708CC5CE4CF118B)

- If "[Fail]ExecuteCommand need connect-key? please confirm a device by help info" is returned after the command is executed, multiple debugging devices may be connected or the Emulator and real device are used at the same time.
  - If both the Emulator and real device are connected, disconnect the Emulator.
  - If multiple devices are connected, you need to use the -t parameter to specify the identifier of the target device each time when executing the command. You can run the hdc list targets command to query the connected devices, and then run the hdc -t *connect-key* shell param get const.ohos.apiversion command to specify the target device to be connected. connect-key is the device identifier, that is, the information returned by the hdc list targets command.
