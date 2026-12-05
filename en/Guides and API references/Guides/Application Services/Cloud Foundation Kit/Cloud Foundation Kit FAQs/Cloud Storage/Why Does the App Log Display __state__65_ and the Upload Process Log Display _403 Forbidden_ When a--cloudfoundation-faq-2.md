---
title: "Why Does the App Log Display ''state':65' and the Upload Process Log Display '403 Forbidden' When a File Fails to Be Uploaded Using Cloud Storage?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-faq-2
fileName: cloudfoundation-faq-2
lang: en
section: "Guides and API references > Guides > Application Services > Cloud Foundation Kit > Cloud Foundation Kit FAQs > Cloud Storage"
updated: "2026-12-02 11:49:30"
---
# Why Does the App Log Display ""state":65" and the Upload Process Log Display "403 Forbidden" When a File Fails to Be Uploaded Using Cloud Storage?

**Problem**

Two error messages are displayed when a file fails to be uploaded using Cloud Storage:

- The app log displays ""state":65".
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/IX0QI6dlQiSsPP12__-RvA/en-us_image_0000002800270290.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E8FE14608DCC319877C1A02998E79242D451CF745E2E86765E1196E541D9D42)
- The upload process log displays "403 Forbidden". (You can set the **No filters** mode and search with keyword **C01C50**.)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/OesWmn1zSqSgzJtmrg5hpw/en-us_image_0000002800110358.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FED77F47C9D3730D9FCB148ED6BE4AD96C89EDE292EA1769E056E0417FCE111)

**Solution**

To troubleshoot this issue, perform the following steps:

1. Verify that the app signing mode is correct. Currently, Cloud Foundation Kit supports two signing modes: [automatically signing an app associated with a registered app](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-auto#section6333421192714) or [manual signing](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual).
2. Ensure that you have obtained the user credential through [AuthProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cloudfoundation-cloudcommon#authprovider). If no user credential has been configured, the server will return the "403 Forbidden" error message.
