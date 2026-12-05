---
title: "Releasing an App (APK)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-releaseapkrpk-0000001106463276
fileName: agc-help-releaseapkrpk-0000001106463276
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Releasing an App"
updated: "2026-06-01 03:30:12"
---
# Releasing an App (APK)

After your app is developed and tested, you can submit it in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/) for release. Once the request is approved, the app status changes to **Released**. Then your app will be available to users on AppGallery.

#### Before You Start

- Your app must comply with relevant review guidelines of AppGallery. If your app is a joint operations app, it needs to pass all items listed in the checklist for joint operations apps.
- Prepare your APK that meets the following requirements:
  - The package must be smaller than 4 GB.
  - The package name is not used by a released app.
  - The package name configured in the package must be the same as that you have set when creating the app in AppGallery Connect.
  - If you need to distribute your app to the Chinese mainland, the app name (in Simplified Chinese) must be the same as that set on the App information page.
- Properly prepare the following items.
  | Item | Description | Needed for Apps Released in the Chinese Mainland | Needed for Apps Released Outside the Chinese Mainland |
  | --- | --- | --- | --- |
  | Release countries/regions | Determine the release countries/regions. | Yes | Yes |
  | For open testing | If you want to release an open testing version, [create a test user list for open testing](https://developer.huawei.com/consumer/en/doc/development/AppGallery-connect-Guides/agc-userlist-introduction-0000001071318960). | Yes | Yes |
  | Payment information | If your app is a paid app, plan its supported currencies and corresponding prices. To make your app a paid one, also enable [Merchant Service](https://developer.huawei.com/consumer/en/console/setting/merchant) and sign the [HUAWEI Developers Merchant Service Agreement](https://developer.huawei.com/consumer/en/console/setting/merchant). | Yes | Yes |
  | Privacy permissions | Determine the user privacy information that your app may collect. | Yes | Yes |
  | Privacy statement URL | If your app collects or processes user information, provide a valid URL to your privacy statement, and ensure that the URL is accessible from the Internet. | Yes | Yes |
  | Privacy rights URL | Provide a URL for users to exercise their privacy rights, including deleting, modifying, and exporting their personal data. | Yes | Yes |
  | Electronic copyright certificate | Prepare your app's electronic copyright certificate in PDF format. | Yes | No |
  | App copyright certificate | Prepare the app copyright certificates or agency certificates by referring to [Business License and Certificate Review Requirements for Apps](https://developer.huawei.com/consumer/en/doc/app/80301). | Yes | No |
  | Publication approval number | If your app is a game app, ensure you have requested a publication approval number. | Yes | No |

#### Configuring App Basic Information

Configure basic information about your app, which includes the compatible devices as well as the app name, introduction, app icon, app screenshots, and introduction videos displayed on the app details page on AppGallery. When configuring app information, click **Save** at any time you want to save your modifications.

#### Configuring Compatible Devices

In the **Compatibility** area, you can select compatible devices for your app. For example, if you select **Mobile phone** and **Tablet** as compatible devices, users can download and install your app on mobile phones, tablets, and [tablet-like devices](https://developer.huawei.com/consumer/en/doc/distribution/app/TabletDevice) such as in-vehicle infotainment systems.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/Yc6CPZvVQwSw-Ahm-zzuKw/en-us_image_0000002252825730.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7990DAA77134935EFEADFB2218431A24C3B29B94DDDEEF81BB52B7987B5D416)

| Device Type | Compatible Device |
| --- | --- |
| Mobile phone | Mobile phones, tablets, and Huawei watches |
| Watch | Smart watches and children's watches |
| Vision | Compatible devices: Vision devicesInput devices: remote controls |
| Telematics | No compatible devices are supported. |

#### Configuring Basic Localization Information

In the **Localization** area, you can configure information including the app languages, name, and introduction, and upload app visual assets.

1. Configure app languages.
  The default language selected for your app during app creation is displayed here by default. To add another language for the app, click **Manage languages** next to **Language** in the **Localization** area.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/6sL1BQcdT9uuVz9M-YGvLw/en-us_image_0000001957522593.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD0ED815244B4DDB7FEDFAD9C25C7C0104ECCA9999540B27D4F31E25C12B2640)
  If you have configured multiple languages, select the languages from the
  Language
  drop-down list box and complete basic localization settings in each language. You can upload visual assets for each language. If no visual assets are uploaded for a language, the visual assets in the default language will be used.
  - If a language has a green check mark displayed on the right, basic localized settings have been completed for it.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/mjh8ZjmPTAe7qT219UAHvg/en-us_image_0000001949531121.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=1BB36361582DA801DD84B4F67078CE9B440327A9C0B8375BAA4C84040EC68C0D)
  - If the basic localized settings are not completed for a language, a message in red is displayed.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/7wdljRagTs-IB1OE5EV-Gw/en-us_image_0000001921171926.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=C489D23E81DF0503D039F724F2F0EFE07C38AF22CA044BE814F7A5B00541FF71)
2. Complete the app information including the app name, full introduction, brief introduction, and new features.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/UZvfVfOySzqlPDlx6T8caw/en-us_image_0000002338294072.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=04B4501F4C423C1152C439591229FC9021C19EE39F05AC347FB18F0FD662DF0E)
  | Parameter | **Description** |
  | --- | --- |
  | App name | This parameter is mandatory. By default, it is the name set for your app during app creation. A read-only app name indicates that it cannot be changed.If an app name can be changed, the new app name must meet the following requirements:Comply with the app naming rules defined in [Creating an Android App](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-createapk-0000001912873100).If your app release countries and regions include the Chinese mainland and your languages include Simplified Chinese, the app name in Simplified Chinese must be the same as that in the APK. Otherwise, the app release request cannot be submitted. NOTE: Your app name in Simplified Chinese cannot be changed. |
  | Full introduction | This parameter is mandatory. Describe the functions and positioning of your app, with up to 8000 characters. |
  | Brief introduction | This parameter is mandatory. Briefly describe the features of your app. A good brief introduction can help acquire more users. You can enter up to 80 characters. For a better display effect, you are advised to enter no more than 25 characters. |
  | New features | This parameter is optional. Describe the new features in your new version, with up to 500 characters. The new features will be displayed on the update screen of AppGallery, helping you increase your app downloads. |
3. Upload app visual assets, including the app icon, screenshots, and videos. For details about the visual asset specifications, please refer to App Information and Specifications for App Visual Assets.
  You can upload optional visual assets to make your app more appealing on AppGallery.

#### Selecting an App Category

Select the level-2 and level-3 categories for your app. For details about app categories, please refer to [Categorization](https://developer.huawei.com/consumer/en/doc/50103).

- Select an appropriate category. Huawei operations personnel may adjust your category based on relevant rules of AppGallery and send you an email notification. If you find that the level-2 and level-3 categories cannot be changed, contact Huawei operations personnel for assistance.

- Only level-2 categories are available for watch apps.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/gfO9ULUbSmGFUIx5WJEbWg/en-us_image_0000001949531125.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=B70FD50EE034AD66B45DD2B5F6BA38396819B8CB23816FA7737EFA1131B4ECCC)

If your app is a game app, you need to select a game type.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/ZdXvMMI0StOpLsJDoigTww/en-us_image_0000002457197184.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9F2FD05D30CBC5DE457248F242A42279706BC144BD6EBDB91736195D20EC6B1)

- Casual games are designed for entertainment. Common subgenres include casual competitive games, sports and racing, tower defense, sandbox, simulation and management, action roguelikes, and indie games.
- Hardcore games feature real-time online multiplayer battles or cooperative play. They include shooters, MOBAs, role-playing, card-based strategy, war strategy (SLG), and anime-style games, with social interaction, character progression, PvP/PvE modes, and other gameplay features, emphasizing online engagement and regular content updates.
  For all two-dimensional games except the paid download ones, please select **Hardcore game**.

#### Configuring Service Information

You can also configure your contact information, which will be made available to users in countries/regions where your app is released and help users learn more about your app. Your service information includes:

- Read-only parameters: Provider name, Provider name in English, Developer name, and Developer name in English
- Optional parameter: Website (available only to non-game apps of enterprise/individual developers in the Chinese mainland and enterprise developers outside the Chinese mainland)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/ferklGbET2St95_b6Of1xA/en-us_image_0000002389378837.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=B211E5C019440471093A95B3A74DD07562763ACE54E456B9E487BEAC9D5F6819)

#### Completing Version Information

Configure version information, including managing release countries/regions and uploading app packages on the **Version information** page.

1. Sign in to AppGallery Connect and click Apps and atomic services.
2. Click the Android tab, click the app you want to release, and go to Distribute > Version information > Draft.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/My_1RWJAT5u0UhhUgtC75w/en-us_image_0000002598416761.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2F21677392CFC6B4DB58C138F168158D7EB0D8452055A2ABFC95FEECE062CB3)

#### Managing Release Countries/Regions

Go to **Version information** > **Country/Region for release** and select release countries/regions based on your needs.

- If you select All countries/regions, the app will be released in 200 countries/regions. The app will be automatically released in any new countries/regions where AppGallery becomes available in the future.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/-IkE5-0fSPOVmIoMVZUtSQ/en-us_image_0000002545966481.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C271B439C91FBB9CD23237D6D42A970C439432086FE9D0A8D5BFF74C172BBA9)
- If you select Selected countries/regions, your app will be released in the selected countries/regions. If you select New countries/regions, AppGallery will automatically distribute your app to all new countries/regions where AppGallery will be made available in the future.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/gspTgOYhReG0FK45rJy34g/en-us_image_0000002220879269.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=77BC0ED905D936B8CBB2AFCEF6FCCAB42F549059CDA6C3F21921DD65BE0931A3)

- After you submit your app for review, we will check whether your app complies with local policies and religious/cultural practices of each release country/region. If not, we will remove the country/region from the release countries/regions of your app. To check the final release countries/regions of your app, go to Version information > Country/Region for release after your app is approved.

#### Deciding Whether the Version Is for Open Testing

Open testing is used to invite specific users to download and test your app version. The version for testing is available only to invited users.

- Select No to release the version as a formal one.
- Select Yes to release the version for open testing and complete required configurations.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/mf_kCMAIRZSR2qipdjuJsg/en-us_image_0000001141470566.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5C270F1BC5035CCF5684B5B6DE46AB95212F07D04F6C49FD47BCEEF0899A2CB)

#### Uploading Your Package

To release a common app, only one APK can be uploaded. For details, please refer to [Before You Start](#section12761327123615).

- If you did not define a package name when creating an app, AppGallery Connect will automatically read the package name from your uploaded app package and fill it on the App information page. The package name defined in each uploaded package of your app must be consistent.
- To pass the release review, you can test your app using Cloud Testing and Cloud Debugging, which can help locate and resolve issues before the official release.

1. In the App version area, click Manage packages.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/kxTMLyrFRw2_KK8FdJnptg/en-us_image_0000001320579074.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=12F1E508DC42C6CD02AEFE871CD39638C0137DE7816C6E745E6399C8F9A8212F)
2. In the Manage packages dialog box, click Upload and upload your package. Then select the uploaded package and click Select. The package information will be displayed in the App version area.
  - When you distribute an APK to mobile phones, ensure that the uploaded package is a 64-bit one. Otherwise, your app may fail to be submitted for release review.
  - You can test your app using Cloud Testing and Cloud Debugging, which can help locate and resolve issues before the official release.
  - To delete a package no longer needed, click Delete in the Operation column. Note that only packages of draft versions can be deleted.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/viZhFTwGTDCoEgFWzmQ-nw/en-us_image_0000001515350081.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD5D7DE7FCFDF8994A2628D836EAC4DC88366252DD0EC65BEC07695905D47B3C)

#### Configuring Payment Information

#### Payment Type

You can choose whether to offer your app as a paid or free one in the **Payment information** area. Currently, apps for watches and Vision devices can only be offered as free ones.

The payment type cannot be changed after a formal version is released.

- Free: Users can download your app from AppGallery for free.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/R8Sl9hcRQPuq6zBQj6bu6A/en-us_image_0000001186802883.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C4E4135A5F945E634A3F70154D54675C477BDA09F1C0E1A0761694D41DD42A1)
- Paid: Users need to make a payment to download your app.
  To make your app a paid one, also enable [Merchant Service](https://developer.huawei.com/consumer/en/console/setting/merchant) and sign the [HUAWEI Developers Merchant Service Agreement](https://developer.huawei.com/consumer/en/console/setting/merchant).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/c4rGWLV_SzCUmIhM6J5RDQ/en-us_image_0000001141802904.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=15BA9FA0B6910C4822FDA5F2ECC1FE4EFD25B845AB8ACEA46D6710BAC8782F1F)
  Set **Default currency** in the **Payment information** area. Then click **View and edit** to access the **App price** page where you can set **Default price (tax included)** and **Pinned country/region**. The following table describes the parameters.
  Before clicking **View and edit** to configure app price information, remember to click **Save**.
  | Parameter | Description |
  | --- | --- |
  | Default currency | Currency in which your app price is displayed by default. The one that you selected in the **Payment information** area is displayed here. The price defined by **Default price (tax included)** is in the default currency. For example, if the default currency is CNY, the default price will be displayed in CNY. |
  | Default price (tax included) | App price displayed in the default currency. Enter a non-zero integer or a number with two decimal places. After **Default price (tax included)** is set, click **Convert prices** to convert the default price to local prices of other countries/regions based on exchange rates. For details, please refer to the [conversion rules](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-conversion-rule-description-0000001146614687). You can also manually change an app price for a specified country/region in the list as required. NOTE: In the event of an exception, such as not finding an exchange rate when converting the price for a specific country/region, you need to manually enter the app price. If the currency in a country/region has changed, you need to reset the price as prompted before submitting the app for review. Otherwise, the price information cannot be saved. |
  | Pinned country/region | You can pin some countries/regions on the top so you can view and edit their local prices at ease. These countries/regions will be displayed on the top after the setting is saved. |
- For Android apps on mobile phones or tablets, if you select Paid, you can also apply for the AppTouch membership service for the apps.
  Before applying for the service, you can refer to the [introduction to AppTouch and its usage](https://developer.huawei.com/consumer/en/doc/distribution/app/jieshao-0000001063049556) first. If you want to enable the AppTouch membership service, select **Apply for the AppTouch membership service**. Your request for this service will be submitted when you submit your app for review.
  Click the **AppTouch membership service** link to quickly go to the **AppTouch membership** page to view the review progress and result.
  Currently, the AppTouch membership service is not supported in the Chinese mainland. Therefore, you are not advised to select this option if your app will be released only in the Chinese mainland.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/0dNaUgl9SNmmqh5QHUW98g/en-us_image_0000001550890640.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=C92233D0B0F43305499F7A56EDFE8D4D414EF05219600CB25D1735E67E465E40)

#### In-App Purchases

Select one or more types of in-app purchases supported in your app, such as payments for virtual items or subscribing to memberships.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/mDilacZmQfWxl2W1kfye5w/en-us_image_0000001186523071.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4FE58FA17A75194C3BD3ABA7D0B7B78EA8906AAE7A30C18795C6B162F443763)

#### Configuring Content Rating

Age rating information is mandatory for you to describe the intended audience of your app. Age ratings displayed on AppGallery help users find apps suitable for their ages, especially for minors.

Fill out the questionnaire, and you will get the age rating result.

1. Click Set.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/VV3dmPABRQKvG8Ot9Tmt5g/en-us_image_0000001338811305.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6B9E9D65A02359E22DFB62088988F49C5A03E946CE1E1A243F5654707692DDE)
2. Click Start questionnaire as prompted.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/3ako4vC2R76iGOEMiwiYFQ/en-us_image_0000001286251756.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=7FEA6BE40C2635EA9C8C1E2E518530295CF6C5E9420D18C5ACC1FFAE8BCC5ED0)
3. Answer questions as required. If you want to modify an answer, click the corresponding position to answer again. If you cannot complete the questionnaire now, click Save for later use.
  Please answer the questions in the age rating questionnaire based on the actual situation. False statements about your app content may lead to app removal or freezing.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/HAH340GSQFywAE_HIbNjBg/en-us_image_0000001286411824.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=57666697391745A1C8A4000381A75ABD5B3ED709C9A8822F1CADD45B109B2039)
4. After answering all the questions in the questionnaire, click Verify to view the youngest age group applicable to your app.
  If the content rating result is **Rating rejected**, view the detailed rejection reason on the page, modify the content, and upload your app again.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/N23yg1N-Q_yN-1aCM1oHsg/en-us_image_0000001286571912.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=55B61DBA17503935F52C8DD281EA93CF4B9509443799F0F21FAA13D82F45F732)
5. Based on the youngest age group applicable to your app, select the expected age rating based on the app requirements, and click Submit.
  If the age rating of your app is **16+** or lower, but you think the content is more suitable for users over 18, you can select **Rated 18+** under **Your expected age rating**, and your app's content rating will be **18+** on AppGallery.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/R7PovNaCRYCOhv0tWBrHHg/en-us_image_0000002381608136.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=E8C1D724BABBB33B9B508FA4D9F3D491EB6F0718D5A29017E4029E096545BDE0)
  If you have categorized your app as a **Kids** app and you have selected rating **3**, 7, or **12** for this app, you will be prompted to confirm whether this app is intended only for kids again.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/zkANdcqMSlioxDeG2p6e2Q/en-us_image_0000001518953561.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE8AD33BC5A34D05CF6B95FEDAF0F66054873DE201A67957955921A3428D9EE6)
  - If you select Yes and your app's category is Kids, by clicking OK, your content rating configuration will be successfully submitted.
  - If you select Yes but your app's category is not Kids, you need to change its category to Kids. You can click the link in the prompt to go to the App information page and change the category.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/mC2qoD13SfyxP8hM_yhh8A/en-us_image_0000001468192938.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE4528B7A0429A2B2483F5FF110D8266DE2002D32C989095A5781B4E33A89815)
  - If you select No, by clicking OK directly, your content rating configuration will be successfully submitted.
6. After the rating is submitted, view the age rating result in the Content rating area.
  The age rating questionnaire is subject to changes. When that happens, you will be instructed to fill out the questionnaire again and submit your app for release.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/89tWViN_SKuhEK9LInvGpQ/en-us_image_0000001286600326.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=410BA7819DC94CFCB42E5A755EF4733BA2A5373C4CB63D5D42C67301558464DA)
  You can click **Set** in the **Content rating** area to fill out the new questionnaire.
  If you want to update your app, and the new version contains content that is no longer in accordance with the answers that you provide earlier in the age rating questionnaire, you need to fill out the questionnaire again in AppGallery Connect by clicking **Set** to update the answers. Otherwise, your earlier answers will be applied to your new app version.

If you have any other questions, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=9069).

#### Configuring Privacy Permissions

If your APK package (for mobile phones only) requests sensitive permissions, the **Privacy Description** area will be displayed.

#### Common Privacy Permissions

Describe your permission usage by referring to our description example.

If your APK package uploaded requires access to location information in the background, you need to describe the reason for not using foreground location access permissions instead.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/aMMQHxNdRfixkXEmy_Nv8g/en-us_image_0000001141483122.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7B43DB2640CD9D922BCD56DD4DCEFFDC2DAB44BE2DBFC52785292CBEDB1A44C)

#### Highly Sensitive Permissions

If your app package requests highly sensitive permissions in addition to [common sensitive permissions](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-releaseapkrpk-0000001106463276#section16150162611118), also provide a description about the highly sensitive permission usage.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/FpakO6nOQqOWd4tUlISaNg/en-us_image_0000001141802918.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=46AEB9F835EA5722606C808EDD772A4B5DC15066F692BDC10EA0A54A403B97FB)

- Scenarios: Select the use scenarios (mandatory) where your app may require highly sensitive permissions.
- Demo video: If you have prepared an MOV or MP4 video (optional) that demonstrates how your app uses highly sensitive permissions, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/JNJuFC0KSkeL2t7AB-jxsw/en-us_image_0000001186523087.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=92774CA988F0B73514B7C53265D024631E791C050AF4C520DD9548859590D133) and upload it to provide reference for our review personnel. The video cannot exceed 500 MB.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/mKuGq2zsRc6a5PaStw24FA/en-us_image_0000001141483130.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=6CC21842475785E4F1106A5BFFF19977DA5C69A38FFF95195372EC1AC6E6A355)

#### Providing a Privacy Statement

Provide URLs relevant to your privacy statement for review. For details about how to protect user privacy, check relevant clauses in [AppGallery Review Guidelines](https://developer.huawei.com/consumer/en/doc/app/50104-07).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/3JiJhBvdSSWkoPSz6HOp4g/en-us_image_0000001154897330.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=C395A4228BCA398B83B3883A09988273598F7BAE23953ED7A49073DA5B7E8A68)

- Privacy policy URL (mandatory): If your app needs to collect and process user information, provide the URL to your privacy statement. The URL will be added to your app details page, which can redirect users to your statement about how you will process their sensitive data and device data.
  The privacy policy must describe how your app collects, uses, and shares user data. It is recommended that you provide it for such scenarios as:
  - Apps for children
  - Apps that involve account registration or access to an existing user account, or otherwise specified by relevant laws
  - Apps that collect user or device data
- Data subject right URL (optional): Provide a URL for users to exercise their privacy rights, including deleting, modifying, and exporting their personal data.

#### Adding Privacy Tags

Privacy tags can be displayed to users on AppGallery only if the AppGallery client version is 11.2.2.300 or later.

You can choose whether to display privacy tags on your app details page, helping users learn about how your app will use their personal data.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/gPOhr7KtSBCe6JakiJcSBQ/en-us_image_0000001425971937.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=A11786AEDAB98E2BD5E2D6AEB65AF5BB6243F62C12573CA1E18C0074286BB4F3)

- If your app does not collect user data, set Collect personal data to No.
- If your app collects user data, set Collect personal data to Yes and set privacy tags as follows:
  - For details about service scenarios and data items in each scenario, please refer to AppGallery Privacy Tag Service Description.
  - Do not select Advertising and marketing if your app does not involve such service scenarios.
  1. Set Collect personal data to Yes.
  2. In the Service scenario area, select one or more scenarios in which your app will use user data.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/Hb13ZjN2QE2tMz5dX7uAWQ/en-us_image_0000001437227653.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FF29F880D5D674E5ADBA914FB3A970E8E9E0072863DCD06E3405341335BDCCE)
  3. On the tab page of a selected scenario, click +Add in the lower left corner.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/SAkUFqq8Ty-puoIKMi-yYQ/en-us_image_0000001386588454.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9611B62107972A3FF81FA5F463DEFC6C08AEC9D05624E9064E2DEF0757715AA)
  4. Add data items for the selected scenario and click OK.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/Gg6DadlPQMaUkGIAvpUB1Q/en-us_image_0000001186802913.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=563A0711FDD9D7DD8BCB0E02E191CFC317A01C9194D6D2E222EC8521AD413114)
  5. Confirm all added data items of the selected scenarios on the Summary tab page.
    For each scenario, add at least one data item. If you have not added any data item for a selected scenario, a red dot is displayed in the upper left corner of its tab page.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/i-NqEh86SVqud33aOuofZA/en-us_image_0000001386748154.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=87C4C506B90BC53D73679E17503A73498658FBB363CD1C0299D7891B34548824)
  6. (Optional) If you want to delete a data item from a scenario, go to its tab page and click Delete next to the data item.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/FXkJu5YuQfmw-ZNFy8hLMg/en-us_image_0000001387067778.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A9A70B9204B4A0EAABAB33F383B7E14C5A4CA6A0DD3837F49376D0BFC6DBA0B)

#### Configuring AI Function Declaration

According to laws and regulations, when an app is released or submitted for review, the app service provider must specify whether the app provides the generative AI service. For details, please refer to [FAQs About Labeling Content Generated by Artificial Intelligence](https://developer.huawei.com/consumer/en/doc/app/50111-10).

- If the package does not contain AI-generated content, select Not involved for Generative AI service.
- If the package contains AI-generated content, select Involved for Generative AI service. Then select the generative AI service type, and proceed to Copyright information > Authorization letter and other materials to upload AI content identification materials and relevant qualification documents.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/nHP9YbsIQJiSvaJN_gX9tA/en-us_image_0000002546381223.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=2CB64E91430B806FF84E39541AA0654CBC9ED8BAB5CC4A897AA96742854A74DF)

#### Configuring Copyright and Publication Approval Number Information

#### Copyright Information

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/jE8uBjqmQF6_9OwZYc9ueA/en-us_image_0000001474270117.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=74AB346490B4C1E7FF9ECBA9585F283582B7BB97335E303D9658638FBBE48954)

The requirements for copyright information slightly vary depending on the app type and release country/region.

- If your app is released in countries/regions including the Chinese mainland:
  App copyright certificates or agency certificates are mandatory for mobile apps. You can only upload JPG, PNG, or BMP images, and each image cannot exceed 15 MB. By default, five image upload boxes are displayed. To add more images, click the plus sign (+) in the dotted box. You can add up to 10 images.
- If your app is released outside the Chinese mainland:
  App copyright certificates or agency certificates are optional. You can only upload JPG, PNG, or BMP images, and each image cannot exceed 15 MB. By default, five image upload boxes are displayed. To add more images, click the plus sign (+) in the dotted box. You can add up to 10 images.

Click [here](https://developer.huawei.com/consumer/en/doc/app/80301) to learn more about the requirements for copyright qualification documents.

If the number of copyright proof images exceeds the maximum, you are advised to combine the images before uploading them.

#### Publication Approval Number (for Game Apps Only)

Provide a publication approval number if your app:

- Is a game app.
- Supports mobile phones.
- Will be distributed to the Chinese mainland.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/2qu1Gc2aQVu2M32f4PzOEA/en-us_image_0000001407371820.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=DFB2FDFA64996F00A08EFB99F1C4106C2011DE23A54CDB0993ADFB3D46CB7A01)

- Publication number (mandatory): Enter the value as required.
- Proof (mandatory): Upload images of the publication approval document or the authorization letter in JPG, JPEG, PNG, or PDF format. By default, three image upload boxes are displayed. To add more images, click the plus sign (+) in the dotted box. You can upload up to five images, each not exceeding 4 MB. If you upload a letter of authorization, also provide its validity period.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/YIoPD4YdRIKhKH0R1-EJCQ/en-us_image_0000001186523107.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=99FD26023E27BE099984B80BA5B38CEDE45178BC099367DF1B85DCB05C8C6ED7)
  Click [here](https://developer.huawei.com/consumer/en/doc/app/80301) to learn more about the requirements for publication approval documents.
  If the number of your publication approval images exceeds the maximum, you are advised to combine the images before uploading them.

#### Completing Other Version Information

#### Review Information

If your app supports mobile phones, the **For reviewer** area is displayed for you to enter remarks about app review. If app sign-in is required during review, provide a test account for Huawei reviewers to check the sign-in, information query, and purchase functions in your app.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/wO2lOSFnRqSZyOsllTCU3g/en-us_image_0000001141483150.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=22ACA0321CF03BDB6A931C48BB11624EF58E3FEAC625A5AF94FF023BF26DB4B3)

The **Remarks** text box is displayed in the **Release** area when your app supports Vision devices or watches, where you can enter release remarks of 10 to 300 characters for our app reviewer.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/pi8qgbthQ5a1kjdakcP6FA/en-us_image_0000001426171725.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=70D2EFBE7532567BF4642A8A77BBF0DD0928990234530041FE17035A539F4E88)

#### Others

If you select **Watch** for **Device**, you can provide an official URL for downloading your APK package and allow AppGallery Connect to obtain the latest version of your app from this URL.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/LscyQnKzS32eaPR2uaKawg/en-us_image_0000001141802946.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D9C590317DD74D5AC515D302712B6AA0F2593142EE1F3B83D30747D9FEBFACA)

#### Family Sharing

The family sharing function applies only to apps released in countries or regions that include the Chinese mainland. After you turn on this function, up to six family members can use this app free of charge.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/sj5ZZ2XVT7qqs0uGhXa9EA/en-us_image_0000001186523113.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=B75874CCBED5531BFD7CCA1F4483128C28DC800DB7D6A35DC2F845F1C0EBB7DF)

#### Scheduling Your App Release

If you select **Mobile phone** for **Device**, you can choose to release your app either immediately after it is approved or at a specified time (accurate to seconds).

The specified time is set in your local time, which will be automatically converted into the UTC time.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/xGvzqJ-NTMCjFdHP-p4OOw/en-us_image_0000001141483158.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=E85DB3623F0E1176BAAF76EA16166258C6188FCA69467AEDF4BF739609130CC0)

#### Submitting for Review

1. Confirm that all your release information is correct and click Submit.
  - If your APK is too large, it may take some time for AppGallery Connect to parse your APK. A message will be displayed in this case. You need to wait for a while.
  - If the app name contains special characters, the system may display a dialog box. In this case, you must return to the App information page to change the app name.
2. In the displayed dialog box, confirm the version number, and click OK.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/oUa5fCl_QMeYvnVwJUnaaA/en-us_image_0000001141802952.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B803FF60C86DC66A92DC975A3DF451CD564177B48D4A3E1509F0C10F252878E)
  After the app is submitted, you can view its review status by checking the **Status** parameter.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/j1V_EyYKRx6GKtZxk8QkTQ/en-us_image_0000001188946427.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A5AECADFC8B60A899665578F7A847FFD14913347D8430BEB79211EEF755D8E0)
  App review usually takes 1 to 3 working days. If your app is rejected, an email will be sent to the email address that you have provided in your contact information.
  - Vision apps to be released in the Chinese mainland must be approved by both AppGallery and the National Radio and Television Administration, which may take longer for the review to be completed.
  - An app version under review cannot be modified directly. To modify its information, you need to cancel the review first.
  - When the version is released, its status changes to Released.
    - If you need to update details of a released app (including the app name and introduction), please refer to Updating the Details of a Released App.
    - If you want to change your app's release countries and regions, change the app package, or release an open testing version, you are advised to release a new app version.

#### Modifying the Release Time

If your app has been approved and the specified release time has not arrived, you can still change the release time. After the change, click **Submit**. In the displayed dialog box, click **OK**. Changing the release time does not require manual review.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/rUjV2oUlR42Gr67xEaYgPQ/en-us_image_0000001141483164.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=F49E99ECE36CA89A27C819549CD3E35EB2C305E386C5FE803A1CCCC39C1EDC76)

#### Manually Releasing an App

If you have set a specific release time for an approved app, you can manually release it at any time before the set release time. To do so, click **Release now** in the upper right corner of the **Version information** page and then click **OK** in the displayed dialog box. Manual release will take effect in a few minutes.

Currently, manual release is available only for mobile apps.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/H4b6XVyJQY6gRb1f4RWZRQ/en-us_image_0000001186802941.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=1969C45FC13E5D79C5A934EC5D76E27E8EF337E06418FC378EFB618FD01EE870)
