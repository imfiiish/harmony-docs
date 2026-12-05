---
title: "Configuring Localized Information (Name and Icon)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-game-name-0000002365090802
fileName: agc-help-release-game-name-0000002365090802
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Releasing an App > Releasing a HarmonyOS Game"
updated: "2026-07-16 01:36:21"
---
# Configuring Localized Information (Name and Icon)

Select the languages supported by your game and configure the localized information for each language.

For example, if you set Simplified Chinese as the default language and configure only the localized information for Simplified Chinese, the localized information in Simplified Chinese will be displayed in all countries/regions where your game is released. If you also configure localized information in English (US), the localized information in English (US) will be displayed on devices whose default language is English (US). In countries/regions that support English (US) but not Simplified Chinese, the localized information in English (US) will be displayed on devices.

#### Before You Start

Prepare game icons in different languages for different device types in advance based on the [app information review guidelines](https://developer.huawei.com/consumer/en/doc/app/50104-01) and [asset specifications](https://developer.huawei.com/consumer/en/doc/agc-help-app-visual-asset-spec-0000002277607976).

#### Procedure

1. Sign in to AppGallery Connect, click Apps and atomic services, and select the game to be released.
2. In the navigation pane on the left, choose Release app > App information.
3. In the Localization area on the right, configure information for each language.
  By default, the default language set when the game was created will be used. Click **Manage languages** to select languages you want to add in the displayed dialog box.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/gS6uvYAwSlatGFIEvDbFaA/en-us_image_0000002503292429.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1F9077E02CF3CF3A1F8531B61AFEC95F9ED86FF9BA7D1BC7CD9DA74FA51464F)
  After configuring multiple languages, you need to select each configured language from the **Language** drop-down list box and configure the game name and icon. If such information is not configured for a language, the information in the default language will be used.
  - If a language has a green check mark displayed on the right, basic localized settings have been completed for it.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/_5QlKyKqT4u4PAAALYqTDA/en-us_image_0000002503132505.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=C23C1B950CEE909EE84B76547302D24EA07AF0A1406CF015FE807988485CBED9)
  - If the basic localized settings are not complete for a language, a message in red is displayed.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/lPobR4oMSRW2_BbAg94iqQ/en-us_image_0000002503292433.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=E012BF294CB7E93FCC62D256A38E36AF8250E8FBDBC4F990B71D50D4C58084DE)
4. Enter a game name.
  The default name is the one set for your game during game creation. The name can be modified but must meet the following requirements:
  - The name must be the same as that in the game package.
  - If your game needs to be released in the Chinese mainland, its name must not be identical to any HarmonyOS app or atomic service that meets the following conditions: it is under the same account, uses the same language, targets the same device type, and belongs to the same app type (HarmonyOS app or atomic service).
  - If your game needs to be released in the Chinese mainland, its name must not be identical to any HarmonyOS app or atomic service under other developers' accounts.
    App names are protected by intellectual property rights. Using a name that is identical to another app name may lead to infringement disputes and unnecessary legal risks. Select a unique and recognizable name that reflects the app's features and avoids infringement risks. If the system displays a message indicating that the game name already exists, use another name. If you find any infringement or piracy related to the game name, file an appeal through the interaction center.
5. Upload game icons.
  If the game supports multiple device types, you need to select the corresponding device tabs to configure the icons.
  The following screenshot is for reference only. The game icons must be the same as those in the package.
  - Mobile phones and tablets share the same assets, which can be uploaded on the Mobile phone/Tablet tab page.
  - Sports watches and smart watches share the same assets, which can be uploaded on the Watch tab page.
  - For assets to be displayed on Vision devices, upload them on the Vision tab page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/AevCe267TMagvx3karQTEg/en-us_image_0000002538929029.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=9016DBE501F76E1308985748E546BA8CD2FF724C586C12B040675B17BAE51D4B)
