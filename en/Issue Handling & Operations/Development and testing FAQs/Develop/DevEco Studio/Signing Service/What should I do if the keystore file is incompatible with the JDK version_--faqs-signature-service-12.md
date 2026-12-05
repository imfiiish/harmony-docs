---
title: "What should I do if the keystore file is incompatible with the JDK version?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-signature-service-12
fileName: faqs-signature-service-12
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Signing Service"
updated: "2026-05-15 01:46:26"
---
# What should I do if the keystore file is incompatible with the JDK version?

**Symptom**

The error message "init keystore failed: parseAlgParameters failed:ObjectIdentifier()" is displayed during packaging and signing.

**Possible Causes**

The keystore file is generated using a later JDK version, but the signing is performed using an earlier JDK version. As a result, the keystore file cannot be parsed due to compatibility issues, and the signing fails.

**Common Error Scenarios**

1. DevEco Studio automatically generates a keystore file (*.p12) using its preset JDK. However, the user uses a local JDK of an earlier version for signing. As a result, the signing fails.
2. The user uses a local JDK of a later version to generate a keystore file (*.p12), but uses DevEco Studio for packaging and signing. The preset JDK version in DevEco Studio is earlier than the user's JDK version. As a result, the signing fails.

**Solution**

Check the JDK version in use and the JDK version used to generate the keystore file to ensure that they match. To check the JDK version, perform the following steps:

1. Run the java -version command in the Terminal tab of DevEco Studio to view its preset JDK version. In this example, the preset JDK version in DevEco Studio is 21.0.6.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/TQdOPz5dRpOIVo9Fr_eeYQ/en-us_image_0000002422340574.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=68F9D1008DD9F7A520F5A688D434DF44C8448B888112E8352FB54AEEAF0486B0)
2. Run the java -version command in the CMD window to view the JDK version in the local system. In this example, the JDK version in the local system is 1.8.0_292, which is different from the preset JDK version in DevEco Studio in step 1.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/4I_42i3JSTqOQyBxGUTWNg/en-us_image_0000002342518430.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=37BD1FAD110C7BA2DAE493FB0BF4AB711C46F7F8B9ADBB72499DF0040DAA559A)
