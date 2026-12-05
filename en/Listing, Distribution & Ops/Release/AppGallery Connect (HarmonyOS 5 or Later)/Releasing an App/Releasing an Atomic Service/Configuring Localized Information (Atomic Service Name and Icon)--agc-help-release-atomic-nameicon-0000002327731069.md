---
title: "Configuring Localized Information (Atomic Service Name and Icon)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-nameicon-0000002327731069
fileName: agc-help-release-atomic-nameicon-0000002327731069
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Releasing an App > Releasing an Atomic Service"
updated: "2026-06-01 04:04:34"
---
# Configuring Localized Information (Atomic Service Name and Icon)

You can add languages supported by your atomic service and configure the localized information for each language.

For example, if you set Simplified Chinese as the default language and configure localized information only in Simplified Chinese, the information will be displayed in Simplified Chinese in all countries/regions where your atomic service is released. If you have also configured localized information in English, users who set the language to English will see the information in English. In countries/regions where English is supported but Chinese is not, the information will be displayed in English.

1. Sign in to AppGallery Connect and click the One-stop platform for atomic services card below Getting started.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/banyiTekSAaXfDzoKW1mkQ/en-us_image_0000002532346259.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7B5B305A4BBBC6FCD50C8C5D3DA27E0DF62AF5273E0195965CB4EFC23017C9C)
2. Select the atomic service to be released from the drop-down list in the upper left corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/0QjiZnxpQDCSPVSuM-zFMQ/en-us_image_0000002567485884.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=159879DBAF9EC10F9774A97610B8F3C61C807A316285D7AA69D7953F57A540A9)
3. In the navigation pane on the left, choose **Atomic service release** > **App information**.
4. In the Localization area, configure information for each language.
  By default, the default language set when the atomic service was created will be used. Click **Manage languages** to select languages you want to add in the displayed dialog box.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/RdDO6j6kSmyDEaftBwBrKw/en-us_image_0000002387068889.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B73E9720B5FC5593C2B9F0ECBD775DDA3A445DAC8CC62506C118A8C684B9379)
  After configuring multiple languages, you need to select each configured language from the **Language** drop-down list box and configure the atomic service name and icon. If such information is not configured for a language, the information in the default language will be used.
  - If a language has a green check mark displayed on the right, basic localized settings have been completed for it.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/3Mrrj3AnS5q7o0T_WYhw-w/en-us_image_0000002353189856.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=8AF299BDEEB205AACC5ACA5AB09DE0FD532E85AB4D255145597F49563EDC846E)
  - If the basic localized settings are not complete for a language, a message in red is displayed.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/hpuPuGwfTp27y4HRccPB5w/en-us_image_0000002386989537.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C4F1298504898400461AEF39425F7A327359E7D960B985B5D8F45151BDF9A6B)
5. Enter an atomic service name.
  The default name is the one set for your atomic service during atomic service creation. The name can be modified but must meet the following requirements:
  - The atomic service name must be the same as that in the package and comply with rules in Atomic Service Information.
  - The atomic service name must not be identical to any atomic service that meets the following conditions: it is under the same account, uses the same language, targets the same device type, and is in one of the following states: publicly available, under release review (submitted within the past month), or removed (with approval completed within the past 180 days).
  - The atomic service name must not be identical to any HarmonyOS app or atomic service under other developers' accounts that meets the following conditions: it uses the same language and is in one of the following states: publicly available, under release review (submitted within the past month), or removed (with approval completed within the past 180 days).
    If the system displays a message indicating that the atomic service name already exists, use another name. If you find any infringement or piracy related to the atomic service name, file an appeal through the interaction center.
6. Upload an atomic service icon. If the atomic service supports multiple device types, you need to select the corresponding device tabs to configure the icons. Below is an example. The atomic service icon must be the same as that in the package and comply with rules in Atomic Service Information and Asset Specifications.
  - Mobile phones and tablets share the same assets, which can be uploaded on the Mobile phone/Tablet tab page.
  - Sports watches and smart watches share the same assets, which can be uploaded on the Watch tab page.
  - For assets to be displayed on Vision devices, upload them on the Vision tab page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/Yb44LnYoSPOQFDjV0TL4Hw/en-us_image_0000002360638272.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FE6427EA393CCC20A899411DC612AACEF8B372AB642FB37168D8D1A91C91928)
