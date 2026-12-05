---
title: "What should I do if the signature verification fails?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-signature-service-16
fileName: faqs-signature-service-16
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Signing Service"
updated: "2026-05-15 01:46:29"
---
# What should I do if the signature verification fails?

**Symptom**

The error message "Verify Signature failed" is displayed during packaging and signing.

**Possible Causes**

The private key in the keystore file used for signing does not match the certificate. As a result, the tool fails to verify the signature.

**Scenario**

1. In the packing and signing scenario, the public key in the certificate file does not match the private key corresponding to **keyalias** in the keystore file.

2. In the package integrity verification scenario, the signed HAP file is tampered with.

**Solution**

Scenario 1: Check whether the configured certificate file matches the keystore file. Perform the following steps:

1. Check the signature configuration.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/ESB6W_zHR1-pi9Sr12Ensw/en-us_image_0000002342678238.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=3618FDBF5F6C939BFAC1F4B11995A37E744D0B1297135565E088C2070297A5D6)

2. View the certificate public key information (**SubjectKeyIdentifier**) associated with the signature key in the keystore file. For example, run the **keytool -list -v -keystore ${Store file} -storepass ${Store password} -alias ${Key alias}** command.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/f90JdGlrSB-YfvzDVhaWXw/en-us_image_0000002342518438.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6CFBDA797108541383091445C5728DC6926560D4B1A7393026FA88211C69B00)

3. Check the public key information in the configured certificate file. The certificate applied for from AppGallery has the following information: **CN=Huawei CBG Developer Relations CA G2, OU=Huawei CBG, O=Huawei, C=CN**. For example, run the **keytool -printcert -file ${Certpath file}** command.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/0ovFCwnmTx-n4Ba5DtwkLw/en-us_image_0000002376516261.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=85B9C43F15695FA94B99EA8E05DAF3D4D0B030FF10E856793E5612D125D4534B)

If the public key information (**SubjectKeyIdentifier**) in step 2 does not match that in step 3, the configured certificate file does not match the keystore file.

Scenario 2: Repackage and resign.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/ch7d3wAzTfOfh90QmRBV6Q/en-us_image_0000002376396381.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=D066E0F331E022D18058B8CE4163F1DBF1E91E71929915EB521EBF9114EE37F5)
