---
title: "What should I do if the password of the keystore file is incorrect?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-signature-service-13
fileName: faqs-signature-service-13
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Signing Service"
updated: "2026-05-15 01:46:27"
---
# What should I do if the password of the keystore file is incorrect?

**Symptom**

The message "Init keystore failed: keystore password was incorrect" is displayed during application packaging and signing.

**Possible Causes**

The password of the keystore file is incorrect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/SJH-dC7LQQiWhC6TwxtxyA/en-us_image_0000002487813226.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D53B4E87EF779D1E99E96EEC05179DC66B3BF14D9429A5FC681E2A28322543C)

**Solution**

Use the correct password of the keystore file. To verify the password, perform the following steps:

Open the **Terminal** window in DevEco Studio and run the **keytool -list -keystore ${Store file} -storepass ${Store password}** command.

- Correct password

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/QJx_iQ8eTBOmBNCDr6m8IQ/en-us_image_0000002376396373.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=13A03E07B1CE0A22759F92A5A36613BF6B515E7E02E37529E0591BCF805E90FB)

- Incorrect password

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/Z4YwtNMUToutwtsxti8B5g/en-us_image_0000002342678234.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=3AB8B0848BC67D135A64716489A9F70D830A50F5E6AA5E3B681212461C60783E)
