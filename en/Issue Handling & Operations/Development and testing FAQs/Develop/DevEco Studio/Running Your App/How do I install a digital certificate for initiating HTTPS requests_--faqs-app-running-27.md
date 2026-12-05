---
title: "How do I install a digital certificate for initiating HTTPS requests?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-running-27
fileName: faqs-app-running-27
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Running Your App"
updated: "2026-05-15 01:46:33"
---
# How do I install a digital certificate for initiating HTTPS requests?

**Symptom**

When using a network proxy to send HTTPS requests, you need to install the digital certificate of the website server.

**Solution**

1. Drag and upload the certificate to the Emulator. You can view the uploaded file in the Phone > Downloads directory.
2. The certificate can be installed in the following way:
  - Choose Settings > WLAN > ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/nHQKsUkpSkO1fQAbkpoOvQ/en-us_image_0000002395407910.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F389D2F8FC6AC6C501DA529FF38ED9F5542C5206338E0941A9895F701AE5638) > Install certificates > CA certificates, and select the PEM certificate to install it.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/XGOVJCSYTGmQkMWGtB8Ctg/en-us_image_0000002229758177.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=102B4F8479334CADD74267B339BDF4DC78BBDC15FC38AC56942DA57786DA336D)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/H8Qq2E8tRn6jJpLy619j6w/en-us_image_0000002194317924.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=79D57000897897DE9447C75BAEB7AE60B155407600D03A5211AA4CDD14E387EF)
  - Run the following command on the CLI of the local host to open the certificate management window:
    ```
    hdc shell aa start -a MainAbility -b com.ohos.certmanager
    ```
    Select **Install from storage** and choose the PEM certificate for installation.
