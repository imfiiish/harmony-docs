---
title: "What should I do if 'App Launch: To run and debug the Harmony device, configure the HarmonyOS runtime.' is reported during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-41
fileName: faqs-compiling-and-building-41
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:36"
---
# What should I do if "App Launch: To run and debug the Harmony device, configure the HarmonyOS runtime." is reported during compilation?

**Symptom**

DevEco Studio compilation fails and "App Launch: To run and debug the Harmony device, configure the HarmonyOS runtime." is reported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/XBsu5GEJQpuFvFayrXQ8qA/en-us_image_0000002229604181.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=23CA658028DF59845C1ECA16147EA6C9558B16E58275B7A1AC178BAD9E4AD192)

**Solution**

Modify the **build-profile.json5** file, log in to your HUAWEI ID, and sign the file again.

1. In the build-profile.json5 file in the root directory, change "runtimeOS": "OpenHarmony" to "runtimeOS": "HarmonyOS".
2. Choose File > Project Structure > Signing Configs to configure signing.
3. Select Support HarmonyOS and Automatically generate signature.
4. Click Sign In.
5. Log in to your HUAWEI ID and enter your mobile number and verification code as prompted.
