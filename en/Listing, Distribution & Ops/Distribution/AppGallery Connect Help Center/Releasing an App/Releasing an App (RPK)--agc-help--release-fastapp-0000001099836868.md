---
title: "Releasing an App (RPK)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help--release-fastapp-0000001099836868
fileName: agc-help--release-fastapp-0000001099836868
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Releasing an App"
updated: "2026-06-01 03:30:15"
---
# Releasing an App (RPK)

After your app is developed and tested, you can submit it in AppGallery Connect for release. Once the request is approved, the app status changes to **Released**. Then your app will be available to users on AppGallery.

#### Flowchart

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/h49S-ogZTkaOUMPPy8eUTQ/en-us_image_0000001149159868.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B26E59ECF2B8334416D7E49BEF580B2BFBD8DF8E5EC0C9674ACA49599208E5D)

#### Before You Start

- Your app must comply with relevant review guidelines of AppGallery.
- Prepare your RPK that meets the following requirements:
  - If it is an RPK, it cannot exceed 20 MB; if it is an RPKS, it cannot exceed 40 MB.
  - The package name is not used by a released app.
  - The package name configured in the package must be the same as that you have set when creating the app in AppGallery Connect.
- Properly prepare the following items.
  | Item | Description | Needed for Apps Released in the Chinese Mainland | Needed for Apps Released Outside the Chinese Mainland |
  | --- | --- | --- | --- |
  | Release countries/regions | Determine the release countries/regions. | Yes | Yes |
  | For open testing | If you want to release an open testing version, [create a test user list for open testing](https://developer.huawei.com/consumer/en/doc/development/AppGallery-connect-Guides/agc-userlist-introduction-0000001071318960). | Yes | Yes |
  | Payment information | Free of charge. | Yes | Yes |
  | Privacy statement URL | If your app collects or processes user information, provide a valid URL to your privacy statement, and ensure that the URL is accessible from the Internet. | Yes | Yes |
  | (Optional) Privacy rights URL | Provide a URL for users to exercise their privacy rights, including deleting, modifying, and exporting their personal data. | Yes | Yes |
  | (Optional) Electronic copyright certificate | Prepare your app's electronic copyright certificate in PDF format. | Yes | No |
  | (Optional) App copyright certificate | Prepare the app copyright certificates or agency certificates by referring to [Business License and Certificate Review Requirements for Apps](https://developer.huawei.com/consumer/en/doc/app/80301). | Yes | No |
  | Publication approval number | If your app is a game app, ensure you have requested a publication approval number. | Yes | No |

#### Configuring App Basic Information

Configure basic information about your app, which includes the compatible devices as well as the app name, introduction, app icon, app screenshots, and introduction videos displayed on the app details page on AppGallery. When configuring app information, click **Save** at any time you want to save your modifications.

#### Configuring Compatible Devices

In the **Compatibility** area, you can select compatible devices for your app. For example, if you select **Mobile phone** and **Tablet** as compatible devices, users can download and install your app on mobile phones, tablets, and [tablet-like devices](https://developer.huawei.com/consumer/en/doc/distribution/app/TabletDevice) such as in-vehicle infotainment systems.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/q1HEhUjuRdiQLgzhW7XYYA/en-us_image_0000001921712530.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB18C9D74E687A6BFBF6394D4FBBF8DB16783B6B0E056B4917DEE11E597FC01A)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/p1WE91uPTUmqN9zV1RzQWQ/en-us_image_0000001921552978.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=A37E154DA712D2937ED5933FF3144762E392699B645ECE94C0FDDCDC73F05FF8)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/R5V8gFUnQcadjD8ARihIaA/en-us_image_0000002252581950.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=674863002844F1612727C770734748F9B9CE75025D5D4F1A2300BAAAE2A540A3)

| Device Type | Compatible Device |
| --- | --- |
| Mobile phone | Mobile phone and tablet |

#### Configuring Basic Localization Information

In the **Localization** area, you can configure information including the app languages, name, and introduction, and upload app visual assets.

1. Configure app languages.
  The default language selected for your app during app creation is displayed here by default. To add another language for the app, click **Manage languages** next to **Language** in the **Localization** area.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/MHiy3yszR7G2q0yjLY9PYg/en-us_image_0000001949755881.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=17467DBFD3EA8930D7C359395B7A63EBA7ED40004D57482B80CC6208EDA52C3F)
  If you have configured multiple languages, select the languages from the
  Language
  drop-down list box and complete basic localization settings in each language. You can upload visual assets for each language. If no visual assets are uploaded for a language, the visual assets in the default language will be used.
  - If a language has a green check mark displayed on the right, basic localized settings have been completed for it.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/IJznGvSJTBeCFbqLAaB2oA/en-us_image_0000001921557570.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=16BF4AD585F4E3C2C37C9B1ECA4B1AC921180E090A56DF4111900E0FA9B10932)
  - If the basic localized settings are not completed for a language, a message in red is displayed.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/mIUu7uIVRY2czW4j-XNvcA/en-us_image_0000001949756437.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=757C0113C503AF58169350CEF68F83CF91C46D0A80390DEE178416E5A29B4047)
2. Complete the app information, including the app name, full introduction, and brief introduction.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/SlX_kw5HRF29k3rkU89-Cw/en-us_image_0000002372213529.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DB63E50C3A3ACB64AA4A79669BC0126920C06A88F5F7AD845EA78FA1231B97F)
  | Parameter | **Description** |
  | --- | --- |
  | App name | This parameter is mandatory. By default, it is the name set for your app during app creation. Meet the following requirements when changing the app name: Comply with the app naming rules defined in [Creating a Quick App](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-createrpk-0000001912713192).The app name must be the same as that in the package. Otherwise, you cannot submit the app for release review. |
  | Full introduction | This parameter is mandatory. Describe the functions and positioning of your app, with up to 8000 characters. |
  | Brief introduction | This parameter is mandatory. Briefly describe the features of your app. A good brief introduction can help acquire more users. You can enter up to 80 characters. For a better display effect, you are advised to enter no more than 25 characters. |
3. Upload app assets, including the app icon, screenshots, and videos. For details about the visual asset specifications, please refer to App Information and Specifications for App Visual Assets.
  You can upload optional visual assets to make your app more appealing on AppGallery.

#### Selecting an App Category

Select the level-2 and level-3 categories for your app. For details about app categories, please refer to [Categorization](https://developer.huawei.com/consumer/en/doc/50103).

- Select an appropriate category. Huawei operations personnel may adjust your category based on relevant rules of AppGallery and send you an email notification. If you find that the level-2 and level-3 categories cannot be changed, contact Huawei operations personnel for assistance.

- Only level-2 categories are available for watch apps.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/wH_r3M4SQTy1TtlpBx1pVw/en-us_image_0000001921557574.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E777666E468865D630DC5F58EFFB8619459465CC75DE9CEBE53180EACE044DD)

- If your app is a game app, you need to select a game type.
  - Casual games mainly refer to games designed for light entertainment. For all sports racing, tower defense, indie games, and paid download games, please select this option.
  - Hardcore games mainly refer to games that rely heavily on the Internet and need multi-player collaboration and real-time battles.
    For all two-dimensional games except the paid download ones, please select **Hardcore game**.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/BRTCdWBnQ5ulM-iC-OVLKg/en-us_image_0000001949756441.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=302C347AE0A804AC3DE8F4735F6DBDA218F331297330CF433B949349A0C36892)

#### Configuring Service Information

You can also configure your contact information, which will be made available to users in countries/regions where your app is released and help users learn more about your app. Your service information includes:

- Read-only parameters: Provider name, Provider name in English, Developer name, and Developer name in English
- Optional parameter: Website (available only to non-game apps of enterprise/individual developers in the Chinese mainland and enterprise developers outside the Chinese mainland)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/MFbPGfYNQdK4ytnKWD2Yng/en-us_image_0000002389378837.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=39B8F9FCE16F30C07A4AD84A36AF8E3A45BCDFA373955FEE349A9F1BEB46EE23)

#### Completing Version Information

Configure version information, including managing release countries/regions and uploading app packages on the **Version information** page.

1. Sign in to AppGallery Connect and click Apps and atomic services.
2. Click the Android tab, click the app you want to release, and go to Distribute > Version information > Draft.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/medDjylDQzaSGI1UBsQizw/en-us_image_0000002598416761.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=643AB0107CC06D031BF36433992BFC5954D9A5AF462FC61230EBD20D9F0FFE81)

#### Managing Release Countries/Regions

Go to **Version information** > **Country/Region for release** and select release countries/regions based on your needs.

- If you select All countries/regions, the app will be released in 200 countries/regions. The app will be automatically released in any new countries/regions where AppGallery becomes available in the future.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/SmB4331NT2mHwJSIaxHmsA/en-us_image_0000002545966481.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=38B39CF6DA5001F7926ED62515F06C88F84E389838E1CF8154F97E62F3791844)
- If you select Selected countries/regions, your app will be released in the selected countries/regions. If you select New countries/regions, AppGallery will automatically distribute your app to all new countries/regions where AppGallery will be made available in the future.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/nnlHPLPCQHCwQ7MGoL9Fpw/en-us_image_0000002220879269.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD7E7B609AD374C672D31F7444DFB7F8F4498D268E7FE39B0C856310DF821F81)

- After you submit your app for review, we will check whether your app complies with local policies and religious/cultural practices of each release country/region. If not, we will remove the country/region from the release countries/regions of your app. To check the final release countries/regions of your app, go to Version information > Country/Region for release after your app is approved.

#### Deciding Whether the Version Is for Open Testing

Open testing is used to invite specific users to download your app version on Quick App Center and test it after they accept the invitation. This version is available only to invited users.

- Select No to release the version as a formal one.
- Select Yes to release the version for open testing and complete required configurations.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/mJ1DiDCkQOKrnaXIPie-Cw/en-us_image_0000001306578054.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=52D6D19FF746856B06AE94AB5D76A0E4FCD62C555541612188FD00C7C356AE4C)

#### Uploading Your Package

To release a quick app, only one RPK can be uploaded. For details, please refer to [Before You Start](#section12761327123615).

- If you did not define a package name when creating an app, AppGallery Connect will automatically read the package name from your uploaded app package and fill it on the App information page. The package name defined in each uploaded package of your app must be consistent.
- To pass the release review, you can test your app using Cloud Testing and Cloud Debugging, which can help locate and resolve issues before the official release. For details, please refer to Cloud Testing and Cloud Debugging.

You can upload your RPK following the steps required in each scenario:

- Scenario 1: You have prepared an RPK to be released.
  1. In the App version area, click Manage packages.
    You can test your app using Cloud Testing and Cloud Debugging, which can help locate and resolve issues before the official release. For details, please refer to [Cloud Testing](https://developer.huawei.com/consumer/en/doc/development/AppGallery-connect-Guides/agc-cloudtest-introduction-0000001083002880) and [Cloud Debugging](https://developer.huawei.com/consumer/en/doc/development/AppGallery-connect-Guides/agc-clouddebug-introduction-0000001057034023).
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/Ee4qREX3QRiAHcn4Ar4WGg/en-us_image_0000001343233849.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=48CD20E027D31B5D41D4F662288CD5C34131B65D9BCEE54F76E24786748C96E6)
  2. In the Manage packages dialog box, click Upload and upload your package. Select the uploaded package and click Select. Then the package information is displayed in the App version area.
    - You can test your app using Cloud Testing and Cloud Debugging, which can help locate and resolve issues before the official release. For details, please refer to Cloud Testing and Cloud Debugging.
    - To delete a package no longer needed, click Delete in the Operation column. Note that only packages of draft versions can be deleted.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/nEqNTT39TNiOgkOTm4KQHQ/en-us_image_0000001465069094.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED41DDD1B74BC486F7D17A3BD0C2C156F44E13143A69200B51CD46A01311A4A4)
- Scenario 2: You have prepared an HTML5 app and want to distribute your quick app to mobile phones.
  1. On the Version information page, click Generate RPK based on HTML5 URL in the App version area.
    Once an HTML5 app is converted to a quick app online in AppGallery Connect, you cannot directly modify it but modify the HTML5 app first, and then convert the HTML5 app to a quick app again. To prevent the hassle, you are advised to [use IDE for offline conversion](https://developer.huawei.com/consumer/en/doc/development/quickApp-Guides/quickapp-h5-to-quickapp-offline-0000001079648146).
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/UkngSeqbRLyZxfDMyAvKQw/en-us_image_0000001290914094.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=CEACE0A9F57ED4F1E91B0450B5B96E40431894D98880146BDEAA30F82D45AEA1)
  2. In the displayed dialog box, enter required information and click Next.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/2ER1CuT4RSSBvmGY8zsvAw/en-us_image_0000001142175390.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=0947BCFA990B604B30B633F98E0AB68CDCFB5B2E266ABF901765859AB8E24A65)
    | Parameter | Description |
    | --- | --- |
    | HTML5 URL | URL of an HTML5 app. |
    | RPK name | RPK name of your quick app. |
    | Version code | App version code. Example: **1.0.0** |

#### Configuring Payment Information

#### Payment Type

Quick apps can be offered as free ones only.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/xM747syrRNSEddb00QGpBw/en-us_image_0000001142016406.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFBA93FAC1526B31D6CF6006205C4AF2796A77697028360F9DC0CDF50E63EC89)

#### In-App Purchases

Select one or more types of in-app purchases supported in your app, such as payments for virtual items or subscribing to memberships.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/EQdAajxmRyK-N_vGhmik7Q/en-us_image_0000001186523071.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=C45DBDF43EF899FAA547FE3B86EDDD9A01EFA14BEC6561241438185FD806B499)

#### Configuring Content Rating

Age rating information is mandatory for you to describe the intended audience of your app. Age ratings displayed on AppGallery help users find apps suitable for their ages, especially for minors.

Fill out the questionnaire, and you will get the age rating result.

1. Click Set.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/0y9fgx-5QgKao-Tjb63ZaQ/en-us_image_0000001338811305.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=EDFAAAC2F5AE237B499D70997687319493B5B64E22D1F60380EBB36CCD1DB33C)
2. Click Start questionnaire as prompted.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/I-weJWJER1qKU691cILkbg/en-us_image_0000001286251756.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9C07F7839ADCC59CBAAB8C10B5A08DFFA08233C1D9A2D6CA274336CA3F4CDA0)
3. Answer questions as required. If you want to modify an answer, click the corresponding position to answer again. If you cannot complete the questionnaire now, click Save for later use.
  Please answer the questions in the age rating questionnaire based on the actual situation. False statements about your app content may lead to app removal or freezing.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/sue1rmJkQtujFqO6E_fUpQ/en-us_image_0000001286411824.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD0D0EF00E49E5E85183DA48EEE78F144A243DB04F922F5D27747302D75BCA65)
4. After answering all the questions in the questionnaire, click Verify to view the youngest age group applicable to your app.
  If the content rating result is **Rating rejected**, view the detailed rejection reason on the page, modify the content, and upload your app again.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/1VjVCpl_TcmJhqHbZioRpw/en-us_image_0000001286571912.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=2CEF454F237C8DF89C8551EE6804E33832246F8B038F316FBC1BAEEA8B782128)
5. Based on the youngest age group applicable to your app, select the expected age rating based on the app requirements, and click Submit.
  If the age rating of your app is **16+** or lower, but you think the content is more suitable for users over 18, you can select **Rated 18+** under **Your expected age rating**, and your app's content rating will be **18+** on AppGallery.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/n5bYC1YJQUqVfCaejccYAA/en-us_image_0000002381608136.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=5EF24152ADAD868CE34D5658B1D05828C4F7DB989AA8DF726E3A8BF0DEA6E134)
  If you have categorized your app as a **Kids** app and you have selected rating **3**, 7, or **12** for this app, you will be prompted to confirm whether this app is intended only for kids again.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/gtwsOFH5SAeIHGydCjRk7w/en-us_image_0000001518953561.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4227291DBAACF80A75AC4C94CDE277752718499CBCC35109AAE64BA4514CC33)
  - If you select Yes and your app's category is Kids, by clicking OK, your content rating configuration will be successfully submitted.
  - If you select Yes but your app's category is not Kids, you need to change its category to Kids. You can click the link in the prompt to go to the App information page and change the category.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/iZa9W_N2TqW3WRLG42H7Sw/en-us_image_0000001468192938.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2F4CDEC1CEFE704ECD3E90CF8C1D6D9A428672D6693708F6520D2D4BBC32D95)
  - If you select No, by clicking OK directly, your content rating configuration will be successfully submitted.
6. After the rating is submitted, view the age rating result in the Content rating area.
  The age rating questionnaire is subject to changes. When that happens, you will be instructed to fill out the questionnaire again and submit your app for release.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/gcjKzIbmS4yMcIf9jbBAUg/en-us_image_0000001286600326.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=A911027AD60E387336061BC5056DA02D054259416179433416E12773FD92A0C6)
  You can click **Set** in the **Content rating** area to fill out the new questionnaire.
  If you want to update your app, and the new version contains content that is no longer in accordance with the answers that you provide earlier in the age rating questionnaire, you need to fill out the questionnaire again in AppGallery Connect by clicking **Set** to update the answers. Otherwise, your earlier answers will be applied to your new app version.

If you have any other questions, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=9069).

#### Providing a Privacy Statement

Provide URLs relevant to your privacy statement for review. For details about how to protect user privacy, check relevant clauses in [AppGallery Review Guidelines](https://developer.huawei.com/consumer/en/doc/app/50104-07).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/G83KHyFFSjWp6auJwMb8qg/en-us_image_0000001200976913.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3B7658D5355A76AB7A2D32F6B80506B87C07CE479FED1705C7D3E375823795E)

- Privacy policy URL (mandatory): If your app needs to collect and process user information, provide the URL to your privacy statement. The URL will be added to your app details page, which can redirect users to your statement about how you will process their sensitive data and device data.
  The privacy policy must describe how your app collects, uses, and shares user data. It is recommended that you provide it for such scenarios as:
  - Apps for children
  - Apps that involve account registration or access to an existing user account, or otherwise specified by relevant laws
  - Apps that collect user or device data
- Data subject right URL (optional): Provide a URL for users to exercise their privacy rights, including deleting, modifying, and exporting their personal data.

#### Configuring AI Function Declaration

According to laws and regulations, when an app is released or submitted for review, the app service provider must specify whether the app provides the generative AI service. For details, please refer to [FAQs About Labeling Content Generated by Artificial Intelligence](https://developer.huawei.com/consumer/en/doc/app/50111-10).

- If the package does not contain AI-generated content, select Not involved for Generative AI service.
- If the package contains AI-generated content, select Involved for Generative AI service. Then select the generative AI service type, and proceed to Copyright information > Authorization letter and other materials to upload AI content identification materials and relevant qualification documents.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/ERX3ahd0QJC2vqZbSI2anw/en-us_image_0000002546381281.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=43C59A18AD642E3989AFD0E2288F54CA0159F96BCB810B322217651582F65381)

#### Configuring Copyright and Publication Approval Number Information

#### Copyright Information

App copyright certificates or agency certificates are optional. You can only upload JPG, PNG, or BMP images, and each image cannot exceed 15 MB. By default, five image upload boxes are displayed. To add more images, click the plus sign (+) in the dotted box. You can add up to 10 images.

Click [here](https://developer.huawei.com/consumer/en/doc/app/80301) to learn more about the requirements for copyright qualification documents.

If the number of copyright proof images exceeds the maximum, you are advised to combine the images before uploading them.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/2liZGhCdRGGrl5VNJmji4g/en-us_image_0000001423632874.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=F61EF02D7FD2E966C421CBC6D292EDBA457A20017649DF045552BBF72B7A9B0B)

#### Publication Approval Number (for Game Apps Only)

Provide a publication approval number if your app:

- Is a game app.
- Supports mobile phones.
- Will be distributed to the Chinese mainland.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/8rutj06kQvK32T0kxtcz-Q/en-us_image_0000001457696821.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=8FC1CDC308B664F3DBD8A2B0106150B633DB6A82C4FE9B000FE2D2288F4C3CE5)

- Publication number (mandatory): Enter the value as required.
- Proof (mandatory): Upload images of the publication approval document or the authorization letter in JPG, JPEG, PNG, or PDF format. By default, three image upload boxes are displayed. To add more images, click the plus sign (+) in the dotted box. You can upload up to five images, each not exceeding 4 MB. If you upload a letter of authorization, also provide its validity period.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/HYMkjPcJRTusAd18eoSESg/en-us_image_0000001198250898.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=E22810821998825094CF8585D055450468200447EB387B69EC2AE34A5E031CC7)
  Click [here](https://developer.huawei.com/consumer/en/doc/app/80301) to learn more about the requirements for publication approval documents.
  If the number of your publication approval images exceeds the maximum, you are advised to combine the images before uploading them.

#### Completing Other Version Information

#### Review Information

If you select **Mobile phone** for **Device**, the **For reviewer** area will be displayed, where you can provide a test account for our reviewer to verify app functions including sign-in, in-app content browsing, and in-app purchases.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/Gc3-cEKoRO-k6qFPGDt5Gg/en-us_image_0000001242650825.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDA34B69C3FC9FEC0B505D91E30C3EF34F4E6ACF4D5D8F5BBF2E198421B2642F)

The **Remarks** text box is displayed in the **Release** area when your app supports Vision devices or watches, where you can enter release remarks of 10 to 300 characters for our app reviewer.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/CHGZlwBhRp-wlK2NkXDW7w/en-us_image_0000001426103881.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=EDF92A2FC6324C0CA19C42BA1F12796796A05FCB30FD18344404F4FFA11DF6D3)

#### Family Sharing

The family sharing function applies only to apps released in countries or regions that include the Chinese mainland. After you turn on this function, up to six family members can use this app free of charge.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/ENtWhkVCT7K9k32XOxmYAg/en-us_image_0000001186523113.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8013B2C00020B55A5D70AD9BF7A4B1EDABCB66B1E6EE699DD24C2438B711710)

#### Scheduling Your App Release

If you select **Mobile phone** for **Device**, you can choose to release your app either immediately after it is approved or at a specified time (accurate to seconds).

The specified time is set in your local time, which will be automatically converted into the UTC time.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/pjGZjboaQOuDa_jGDGRQMQ/en-us_image_0000001197770962.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA821C46ED3E6BCAEC868B4DD3B9C70ED8CBCC513FDCF8C920A13052CF0110FF)

#### Submitting for Review

1. Confirm that all your release information is correct and click Submit.
  If the app name contains sensitive words, the system may display a dialog box. In this case, you must return to the **App information** page to change the app name.
2. In the displayed dialog box, confirm the version number, and click OK.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/EsKrAhz8RNmwCuoC579OOw/en-us_image_0000001142223180.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B4E9498553FDEE676A244DC61A34E7DED777330912E94C80322713A3B8E428D)
  After the app is submitted, you can view its review status by checking the **Status** parameter.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/_sYCBDluQKGUoN4kFsIbVg/en-us_image_0000001187983327.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=887814D90526FB59C022770725E91FB0CC090E5D9323F7549164577D62867310)
  App review usually takes 1 to 3 working days. If your app is rejected, an email will be sent to the email address that you have provided in your contact information.
  - Vision apps to be released in the Chinese mainland must be approved by both AppGallery and the National Radio and Television Administration, which may take longer for the review to be completed.
  - An app version under review cannot be modified directly. To modify its information, you need to cancel the review first. For details, please refer to Sending a Review Reminder or Canceling Review.
  - When the version is released, its status changes to Released.
    - If you need to update details of a released app (including the app name and introduction), please refer to Updating the Details of a Released App.
    - If you want to change your app's release countries and regions, change the app package, or release an open testing version, you are advised to release a new app version, whose version code must be later than that of the released app version.

#### Modifying the Release Time

If your app has been approved and the specified release time has not arrived, you can still change the release time. After the change, click **Submit**. In the displayed dialog box, click **OK**. Changing the release time does not require manual review.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/ZbcXx0GqTreq_SGHeaLs-Q/en-us_image_0000001141483164.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=5939B59FBA6B386BE1484220D6225A2AF8E7021BDDA69D192DBB4EDC439CC893)

#### Manually Releasing an App

If you have set a specific release time for an approved app, you can manually release it at any time before the set release time. To do so, click **Release now** in the upper right corner of the **Version information** page and then click **OK** in the displayed dialog box. Manual release will take effect in a few minutes.

Currently, manual release is available only for mobile apps.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/BbvUdcRdTNqjMz28zImH8Q/en-us_image_0000001242970813.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4DAA608415BBD2D58ADC8C7B87CE3E4E0B4F00DAB13C6F901E0A3F1D627A134)
