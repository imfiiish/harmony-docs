---
title: "What should I do if the signing certificate file fails to be parsed?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-signature-service-14
fileName: faqs-signature-service-14
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Signing Service"
updated: "2026-05-15 01:46:28"
---
# What should I do if the signing certificate file fails to be parsed?

**Symptom**

The error message "DerValue.getOID, not an OID 49 Detail: Please check the message from tools" is displayed during packaging and signing.

**Possible Causes**

The parsing failure may be caused by a non-standard certificate file or damaged certificate file.

**Common Error Scenarios**

An incorrect certificate file is configured in **Certpath file**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/Qbb_Jw3kRwq7RI99Pp7F7w/en-us_image_0000002342518434.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EC18A227864356C01C48A7F1382E07E4655292FEDECDF94AC68B61CF5D3043D)

**Solution**

Check whether the certificate file configured in **Certpath file** is a standard certificate file as follows:

Run the **keytool -printcert -file ${Certpath file}** command in the **Terminal** window of DevEco Studio.

- Correct certificate file format

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/5RtGK1TxQtmdDyXUS5zGNQ/en-us_image_0000002376516257.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=15873FFAAC192AE3E7AED1DF10F5E330B2C39A51463370D62ED3F5AC801203A8)

- Incorrect certificate file format

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/e29AWwbLT8uV69mL5XkuwQ/en-us_image_0000002376396377.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DE008CDF64F338373AE3FAB34B6B88E10E0207AAAFCA7CB063F959EA03C28AC)
