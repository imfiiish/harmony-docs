---
title: "How Can I Replace the Certificate of My Message Receipt Server?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-faq-12
fileName: push-faq-12
lang: en
section: "Guides and API references > Guides > Application Services > Push Kit > FAQs"
updated: "2026-12-02 11:49:21"
---
# How Can I Replace the Certificate of My Message Receipt Server?

- Scenario 1: Both the new and old certificates are issued by commercial CAs, or both are self-signed certificates issued by the same CA.
  You only need to replace the old certificate with the new one on your message receipt server, without making any modification in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html).
- Scenario 2: The new certificate is issued by a commercial CA, but the old certificate is a self-signed certificate.
  You need to replace the old certificate with the new one on your message receipt server, and sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) to modify the message receipt settings accordingly. During the replacement, the message receipt service will not be interrupted.
  To modify the message receipt settings, perform the following steps:
  1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), click **Development and services**, and find and click the desired project in the project list. Then, go to **Grow** > **Push Kit** > **Settings**.
  2. Select the app whose message receipt settings need to be modified, and click **Modify** next to **App receipt**.
  3. On the **Select receipt** page displayed, select a message receipt whose certificate needs to be replaced and click **Modify** in the **Operation** column.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/F_3p0tbCT4WWp9AmR4SyRg/en-us_image_0000002828550509.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=03BFDB6344F9897A66D8184436103D13A9583DA8052ED8141E32531D0888737C)
  4. On the **Configure receipt** page, check the latest certificate information detected by the message receipt service. You do not need to modify the information.
  5. Click **Submit** to save the information.
  6. Click **OK** to go back to the **Settings** page.
- Scenario 3: Both the new and old certificates are self-signed certificates but are issued by different CAs.
  To prevent the message receipt service from being interrupted during certificate replacement, you need to sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and set the new certificate as a backup certificate before replacing the old certificate on your message receipt server.
  The message receipt service will trust both the old and backup certificates within 30 days, after which the old certificate will be replaced with the backup certificate if the certificate on your message receipt server has been replaced.
  To set a backup certificate, perform the following steps:
  1. Repeat the first three steps in scenario 2 to open the **Configure receipt** page.
  2. On the **Configure receipt** page, click **Set backup certificate** and enter information about the new certificate.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/zd0jKZatQNyQhRasKhBruA/en-us_image_0000002828670441.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=723E18C8A785AA59FA7FABB13D790C5F4A67FDA619A72EFDC440FA2242F0E574)
  3. Click **Submit** to save the information.
  4. Click **OK** to go back to the **Settings** page.

How to obtain the CA information of the certificate on your message receipt server

- If the certificate has been installed on the message receipt server and the server is accessible, you can create a new receipt configuration and enter the callback address. Then, the CA information of the current certificate will be displayed.
- If the certificate is not installed on the message receipt server, you can obtain the certificate CA information from the certificate.

The message receipt service will store the certificate CA information, and verify the certificate CA information to ensure that message receipts are correctly sent to the configured message receipt address.
