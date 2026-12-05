---
title: "How Do I Fix the Error of an Incomplete Certificate Chain?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-faq-14
fileName: iap-faq-14
lang: en
section: "Guides and API references > Guides > Application Services > IAP Kit > FAQs"
updated: "2026-12-02 11:49:20"
---
# How Do I Fix the Error of an Incomplete Certificate Chain?

If your certificate does not match anyone in the built-in trust store of IAP Kit, it will not be trusted by IAP Kit. In this case, you need to create a complete certificate chain.

The following procedure will use Google Chrome, which generally auto-validates certificate chains, to create a complete certificate chain.

You can also use other tools to do this as you prefer.

1. View the server certificate.
  Visit the [HUAWEI Developers](https://developer.huawei.com/consumer/en/) website, click the icon for viewing website information in the address box, click **Connection is secure**, and click the icon for showing certificate information. In the window that is displayed, click the **Details** tab.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/ZGU4FIEgTyKOTDLuWfTEUw/en-us_image_0000002828550317.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C24A320B5131EFFACB3BAA00B9497AB3A10801A6B0FEF0C1C428AFEB596CC6E)
2. Export the server certificate chain as a file.
  Click the server certificate and click **Export**. In the **Save As** window, set **Save as type** to **Base64-encoded ASCII, certificate chain (.pem;.crt)** and click **Save**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/6UDBKnv-SMqy0JIPm0bjaw/en-us_image_0000002828670247.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=015F3C9234910480E23F099E26C02FBE1D22AA0FFAAF92A9FEF41065011BCD45)
3. Use a text editor to open the exported certificate chain file in .crt format. You will see the certificate content (server certificate, intermediate certificate, and root certificate from top to bottom) in PEM format, which is similar to that shown in the following figure. Then, send the certificate chain file to the IAP server.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/VgtWzJdPTvWr_ZUPeUcQfw/en-us_image_0000002800270356.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=57FFEE17C7678FBEA40F310F036C74A7251D0370978D1CE9B14DE9B83204DDA9)
