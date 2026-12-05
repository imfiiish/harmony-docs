---
title: "Configuring Localized Information (App Name and Icon)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-nameicon-0000002306265009
fileName: agc-help-release-app-nameicon-0000002306265009
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Releasing an App > Releasing a HarmonyOS App"
updated: "2026-01-13 12:36:12"
---
# Configuring Localized Information (App Name and Icon)

You can add languages supported by your app and configure the localized information for each language.

For example, if you set Simplified Chinese as the default language and configure localized information only in Simplified Chinese, the information will be displayed in Simplified Chinese in all countries/regions where your app is released. If you have also configured localized information in English, users who set the language to English will see the information in English. In countries/regions where English is supported but Chinese is not, the information will be displayed in English.

1. Sign in to AppGallery Connect and click Apps and atomic services.
2. Select the app to be released.
3. In the navigation pane on the left, choose Release app > App information.
4. In the Localization area, configure information for each language.
  By default, the default language set when the app was created will be used. Click **Manage languages** to select languages you want to add in the displayed dialog box.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260113203612.31057644951273514996405858344294:50001231000000:2800:B629778475D188239264851161B465C6A668B321FE21F2E4CBE37B516A125FEC.png)
  After configuring multiple languages, you need to select each configured language from the **Language** drop-down list box and configure the app name and icon. If such information is not configured for a language, the information in the default language will be used.
  - If a language has a green check mark displayed on the right, basic localized settings have been completed for it.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260113203612.02481581759237690391951863292999:50001231000000:2800:3459E5E72BE214E7A8C5B0C72944E14E1E1E013BE9BD86B77A6B377B6A4DAC65.png)
  - If the basic localized settings are not complete for a language, a message in red is displayed.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260113203612.44675886448918304538787304026703:50001231000000:2800:3913C312FFDAB9F6980B06111BF618B01098520D813ECE470E761B94C12F0DC7.png)
5. Enter an app name.
  By default, it is the name set for your app during app creation. The name can be modified but must meet the following requirements:
  - The app name must be the same as that in the package and comply with rules in App Information.
  - If your app needs to be released in the Chinese mainland, its name must not be identical to any HarmonyOS app that meets the following conditions: it is under the same account, uses the same language, targets the same device type, its release regions include the Chinese mainland, and it is in one of the following states: publicly available, under release review (submitted within the past month), or removed (with approval completed within the past 180 days).
  - If your app needs to be released in the Chinese mainland, its name must not be identical to any HarmonyOS app or atomic service under other developers' accounts that meets the following conditions: it uses the same language, its release regions include the Chinese mainland, and it is in one of the following states: publicly available, under release review (submitted within the past month), or removed (with approval completed within the past 180 days).
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260113203612.84339083737213946712976234145125:50001231000000:2800:BD0C6E835099C3996168CAD72F27B092CE8109935D5CEE695237DD691CB49AD8.png)
    If the system displays a message indicating that the app name already exists, use another name. If you find any infringement or piracy related to the app name, file an appeal through the interaction center.
6. Upload an icon. If the app supports multiple device types, you need to select the corresponding device tabs to configure the icons. Below is an example. The app icon must be the same as that in the package and comply with rules in App Information and Asset Specifications.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260113203612.13894734816271885174125585349232:50001231000000:2800:A8C739052C420A2D65BDF788AD25E249A6FF090B301F7CD082A267C0A8B39900.png)
  - Mobile phones and tablets share the same assets, which can be uploaded on the Mobile phone/Tablet tab page.
  - Sports watches and smart watches share the same assets, which can be uploaded on the Watch tab page.
  - For assets to be displayed on Vision devices, upload them on the Vision tab page.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260113203612.99770472374470169684915208195207:50001231000000:2800:5784A954A3874D74F479F1696DDB95CA4D2AFBCB1797375EC316330B0BC842C4.png)
