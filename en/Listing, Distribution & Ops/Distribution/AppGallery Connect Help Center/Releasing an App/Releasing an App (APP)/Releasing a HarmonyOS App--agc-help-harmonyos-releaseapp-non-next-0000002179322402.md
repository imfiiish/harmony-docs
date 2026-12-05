---
title: "Releasing a HarmonyOS App"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-harmonyos-releaseapp-non-next-0000002179322402
fileName: agc-help-harmonyos-releaseapp-non-next-0000002179322402
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Releasing an App > Releasing an App (APP)"
updated: "2026-04-02 12:30:31"
---
# Releasing a HarmonyOS App

After developing, debugging, and testing a HarmonyOS app, you can submit a release request in AppGallery Connect. After the request is approved, users can search for your HarmonyOS app on AppGallery.

This guide applies only to the release of existing apps running on HarmonyOS 4.X or earlier versions. By default, a newly created app is running on HarmonyOS 5.0 or later. For details about how to release such an app, please refer to [Releasing a HarmonyOS App](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-0000002271695230).

#### Before You Start

- Your app must comply with relevant review guidelines of AppGallery. If your app is a joint operations app, it needs to pass all items listed in the checklist for joint operations apps.
- Configure the project signing information in DevEco Studio using the release certificate and release profile, and build an APP package that carries the release signing information. The APP package must meet the requirements listed in the following table.
  | Specification | Description |
  | --- | --- |
  | APP package size | The size cannot exceed 4 GB. |
  | HAP size | After you upload your APP package, AppGallery Connect will verify the size of each HAP in the APP package and determine whether the size meets the requirements of the device types that the HAP declares to support. If the APP package size is valid but a HAP size is too large, the system will display a message. In this case, the APP package will also fail to be uploaded. Therefore, you need to ensure that each HAP meets the size requirements:The maximum size of a HAP is 4 GB for mobile phones and tablets, 2 GB for smart watches and Vision devices, and 20 MB for sports watches.For a HarmonyOS app package that supports only one device type, the size of a HAP cannot exceed the upper limit supported by that device type. For example, if a HarmonyOS app package supports only sports watches, the size of the HAP cannot exceed 20 MB.For a HarmonyOS app package that supports multiple device types, if a HAP in the APP package supports a single device type, the size of the HAP cannot exceed the upper limit supported by that device type. If a HAP in the APP package supports multiple device types, the size of the HAP cannot exceed the smallest upper limit supported by these device types. CAUTION: Currently, only smart watch apps can be released as [paid ones](#section137771918185719). If you want to distribute your app to a smart watch and other devices (such as a sports watch and a mobile phone) and want the smart watch app to be a paid app, package your smart watch app separately. That is, create an app for the smart watch and another app for other devices. |
  | HAP type | All HAPs in a HarmonyOS app package must be non-installation-free. Specifically speaking: For an app adopting the FA model, ensure that the **installationFree** field in **src/main/config.json** of every HAP is set to **false**.For an app adopting the stage model, ensure that **bundleType** in **AppScope/app.json5** is set to **app**. (If **bundleType** does not exist in the file, then the app is regarded as an app by default.) |
  | APP package name | The APP package name configured in the package must be the same as that you have set when [creating the app](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-createharmonyapp-0000001945392297) in AppGallery Connect. |
- Properly prepare the following items.
  | Item | Description | Needed for Apps Released in the Chinese Mainland | Needed for Apps Released Outside the Chinese Mainland |
  | --- | --- | --- | --- |
  | Visual assets | Prepare the [app visual assets](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-app-material-requirement-0000001146534651), which include the app icon, screenshots, and videos. | Yes | Yes |
  | Release countries/regions | Determine the release countries/regions. | Yes | Yes |
  | For open testing | If you want to release an open testing version, [create a test user list for open testing](https://developer.huawei.com/consumer/en/doc/development/AppGallery-connect-Guides/agc-userlist-introduction-0000001071318960). | Yes | Yes |
  | Payment information | Currently, only apps dedicated for smart watches support paid downloads. HarmonyOS apps for other device types can only be downloaded free of charge. If your app is a paid app, plan its supported currencies and corresponding prices. To make your app a paid one, also enable [Merchant Service](https://developer.huawei.com/consumer/en/console/setting/merchant) and sign the [HUAWEI Developers Merchant Service Agreement](https://developer.huawei.com/consumer/en/console/setting/merchant). | Yes | Yes |
  | Privacy permission description | Check whether your app needs to obtain user privacy information. If so, prepare a description of the permissions, the range of devices where the permissions are used, a video of the usage scenario, and the reasons for using the permissions. | Yes | Yes |
  | Privacy statement | Privacy statement URL: If your app collects or processes user information, provide a valid URL to your privacy statement, and ensure that the URL is accessible from the Internet.Data subject right URL: Provide a URL for users to exercise their privacy rights, including deleting, modifying, and exporting their personal data. | Yes | Yes |
  | Electronic copyright certificate | Prepare an electronic copyright certificate in PDF format. | Yes | No |
  | App copyright certificate or agency certificate | Prepare the app copyright certificates or agency certificates by referring to [Business License and Certificate Review Requirements for Apps](https://developer.huawei.com/consumer/en/doc/app/80301). | Yes | No |
  | Publication approval number | If your app is a game app, ensure you have requested a publication approval number. | Yes | No |

#### Configuring App Information

Configure basic information about your app, which includes the compatible devices as well as the app name, app icon, and app category displayed on the app details page on AppGallery.

#### Accessing the App information Page

1. Sign in to AppGallery Connect and click Apps and atomic services.
2. Click the HarmonyOS tab and click Edit in the Operation column of the app to be released.
3. In the navigation tree on the left, click App information and configure app information.
  When configuring app information, click **Save** at any time you want to save your modifications.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/39FC_yd1QqKWmhpBf2gagg/en-us_image_0000002240140380.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=32BA76A8279854D53FC6BF9F54CDDA6C706F4CE7D035BFF2AE2D7DBBB12F4F75)

#### Configuring Supported Devices

The device types selected when you created an app to be released are automatically selected by default in the **Devices supported** parameter in the **Basic information** area. You can change the device types as needed.

Select the supported device types based on the device types declared in your package (that is, the enumerated values of [deviceTypes](https://developer.huawei.com/consumer/en/doc/harmonyos-guides-V2/module-configuration-file-0000001427744540-V2#EN-US_TOPIC_0000001573929365__devicetypes) in the **module.json5** configuration file). Ensure that the device types declared in your package cover all the supported device types selected in AppGallery Connect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/Mhvxh1GfTp2LaNK-8rnXZg/en-us_image_0000002289038088.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFAE5795D23766226F1270A9C42A4EC221E5BCF6D64A61B682C7C8CF1EA3A6BF)

**Before configuring supported device types, ensure the following:**

- If you select Router during app creation, you cannot select other device types.
- Before releasing an app, you can still change the supported device types, including adding and deleting device types. Once the app is released, you can only select but cannot deselect device types during an update of the app. For example, if you have selected Mobile phone for an app that has been released, you cannot deselect this option when updating the app.
- For Vision devices, you can also select Remote control as the input device.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/GpAgBYjpTeWpn-yH--Kanw/en-us_image_0000002323743169.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=3EE77ED89B71B6EF37794E0D619E87582AE725637EE7D643FF9D041C441A7EB9)
- The compatibility configuration displayed after **Mobile phone** or **Tablet** is selected for **Devices supported** only takes effect for HarmonyOS NEXT apps or atomic services.

#### Configuring Basic Localization Information (App Languages, Name, and Icon)

In the **Localization** area, you can configure the app languages and name, and upload an app icon.

1. Configure app languages.
  The default language selected for your app during app creation is displayed here by default. To add another language for the app, click **Manage languages** next to **Language** in the **Localization** area.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/pzAFpbsbQGGaSWFYPfHKIg/en-us_image_0000002214688433.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=750AE12BEF55F2CEC863A1F1DFCC15249E42B9872607262F782F4CF6B231F475)
  If you have configured multiple languages, select the languages from the
  Language
  drop-down list box and complete basic localization settings in each language. You can upload visual assets for each language. If no visual assets are uploaded for a language, the visual assets in the default language will be used.
  - If a language has a green check mark displayed on the right, basic localized settings have been completed for it.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/6BXLc_61RT2ZiKZByLt9kA/en-us_image_0000002179482214.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FD58954CA030973A9A01236CC7494685796A1F2C2469759C8E0B1F4F4130CDE)
  - If the basic localized settings are not completed for a language, a message in red is displayed.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/kGmkvrYcQMuqz2OTGgqYog/en-us_image_0000002179482218.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=CEBE37BA70C2403DDCE64B4E8F4DD2585DEAE66CB55ECB9821C939C09479C65E)
2. Enter an app name.
  By default, it is the name set for your app during app creation. The name can be modified but must meet the following requirements:
  - The app name must be the same as that in the package and comply with rules in App Information.
  - If your app needs to be released in the Chinese mainland, its name must not be identical to any HarmonyOS app that meets the following conditions: it is under the same account, uses the same language, targets the same device type, its release regions include the Chinese mainland, and it is in one of the following states: publicly available, under release review (submitted within the past month), or removed (with approval completed within the past 180 days).
  - If your app needs to be released in the Chinese mainland, its name must not be identical to any HarmonyOS app or atomic service under other developers' accounts that meets the following conditions: it uses the same language, its release regions include the Chinese mainland, and it is in one of the following states: publicly available, under release review (submitted within the past month), or removed (with approval completed within the past 180 days).
  If the system displays a message indicating that the name already exists, use another name. If you find any infringement or piracy, file an appeal through the [interaction center](https://developer.huawei.com/consumer/en/doc/distribution/app/agc-help-interaction-center-0000001146518763).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/1nO11-tVS9-9Od_6yp2VZA/en-us_image_0000002338128238.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=412F5F3026DAE808E54720608D17A0A739663820A853A3CB9F48F5071F650E76)
3. Upload an app icon for each type of device on the corresponding tab page. The app icon must be the same as that in the package and comply with rules in App Information and Specifications for App Visual Assets.
  The device tab pages displayed depend on the supported device types you have selected. The figure below is just an example.
  - Mobile phones and tablets share the same visual asset, which can be uploaded on the Mobile phone/Tablet tab page.
  - Sports watches and smart watches share the same visual asset, which can be uploaded on the Watch tab page.
  - For visual assets to be displayed on Vision devices, upload them on the Vision tab page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/_jLNGwaMSEOn1KW5pF17ZA/en-us_image_0000002338288186.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D2B3F4DD5B730DAF0EDB34F3B4275DD54AD3F3B24B34ED436F62B36B8D24733)

#### Selecting an App Category

Select the category to which your HarmonyOS app belongs and app tags in the **App category tags** area based on the functions and content provided by your app.

For apps running on watches, only categories can be set, while tags cannot.

1. Select a level-2 category from the Category drop-down list box.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/zw4IKvw_TtySE3d0hAXHCA/en-us_image_0000002214688453.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4E77FF8C9F9A55A0C401BAA5DF7A287A2B212196EBDC594573F9BF66C991F69)
  If your HarmonyOS app is a game, you need to select a game type.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/csGkTdvuRwuaItJxQICxig/en-us_image_0000002179482234.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=2244879908662F07063F8C7B27CE05F992478D82C7BE4BFACF563141571EC314)
  - Casual games are designed for entertainment. Common subgenres include casual competitive games, sports and racing, tower defense, sandbox, simulation and management, action roguelikes, and indie games.
  - Hardcore games mainly refer to games that rely heavily on the Internet and need multi-player collaboration and real-time battles.
    For all two-dimensional games except the paid download ones, please select **Hardcore game**.
2. Select app tags.
  You can select a maximum of five tags, and set one tag as the primary tag. The primary tag must be associated with your level-2 category. You can filter tags by level-2 category.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/QLvh91FtR8Sz2j6_nPiHfA/en-us_image_0000002214688457.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=0613D4F9173DFC0CAEF017CBF7C1CB89D865AF00F83D5448D39B3E3F0FF77F80)

#### Configuring Service Information

You can also configure your service information, which will be available to users in regions where your app is accessible. We may also provide your customer service contact details for app inquiries. Please ensure all information is accurate. Your service information includes:

- Read-only parameters: Provider name, Provider name in English, Developer name, and Developer name in English
- Optional
  - Website: Enter a valid URL starting with http:// or https://. This parameter is available only for non-game apps of enterprise/individual developers in the Chinese mainland and enterprise developers outside the Chinese mainland.
  - Customer service phone number: Please use the format of International calling code/National calling code-Phone number, for example, 0086-137*xxxxxxxx* and 0755-*xxxxxxxx*.
  - Email: Enter a valid email address.
  - Customer service QQ: Enter a valid QQ number.
  - App issue feedback path: Enter a path for app issue feedback, for example, AppGallery > Me > Help.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/vbgFemOnSzW73AGEs4t-xg/en-us_image_0000002371448944.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=D677663B2DCD8E6B8F19F83171A22B43CB3F350C8FC472C4E8B5CA30F4A779C5)

#### Uploading Your Package

After entering the app information, you can upload the package. AppGallery Connect performs a basic validity check on the uploaded package. Only the package that passes the check can be selected during version release.

- Ensure that the API version of the package matches the HarmonyOS version on which the app runs. For apps running on HarmonyOS 3.1, 4.0, or earlier, only packages with API version earlier than 10 can be uploaded.

- The package for sports watches contains JavaScript source code required for the standard JavaScript runtime of sports watches. Please keep the code asset safe.

- The device scope declared in the package must include all devices selected as supported in AppGallery Connect. Compatible devices do not need to be included.

1. In the navigation tree on the left, choose Package management and click Upload in the upper right corner of the page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/rq0RGTBnQSqgNncMK8lWfQ/en-us_image_0000002240111510.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=9351C9EEE638BB1190672ECAB7A28815EE694F8DF376875C4D90A929237C7106)
2. In the Upload package window, select a usage scenario, determine whether your package will be available in the Chinese mainland, and click the plus sign (+) to upload the app package.
  If the uploaded package needs to be released only for testing, you can select **Only testing**. If the package needs to be released officially on the entire network, select **Testing and official release**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/HGcmIJFARwydGZRwIPBfog/en-us_image_0000002214688477.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=6942829FCA06D957F41A6BD5143967AD6F82129079A0998A1EED9FA90F79DADD)
3. After the upload is complete, a record is generated on the package management page, displaying the basic information about the package.
  - File name: file name of the package.
  - Package name: name of the package, which corresponds to the bundleName field in the package.
  - Version(Version code): version name and version number, which correspond to the versionNumber and versionCode fields in the package, respectively.
  - Build version: build version number, which is used to distinguish different test sub-versions of the same major version. It corresponds to the buildVersion field in the package. If the package does not contain the buildVersion field, -- is displayed.
  - Device type: supported device types, which corresponds to the deviceTypes field in the package.
  - Usage scenario: package usage scenario selected during package upload.
  - Uploaded: time when the package was uploaded.
  - Status: validity check result.
    - Passed: The package fully complies with HarmonyOS ecosystem specifications and can be submitted for release. You can click View report to view the details.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/GvNn06t2TMifnt1wn-UG_Q/en-us_image_0000002523648024.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=C62A6109385E69253E3C24A5942D3159349EAA331097FB299BBF7C260439A6E1)
    - To be optimized: The package can be submitted for release, but there are some issues that may lead to rejection during review or negatively impact user experience. You are advised to click View report to view the detailed check result and further optimize your package.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/9r8uZmLaSPC_byPMBglNEA/en-us_image_0000002554849029.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=757D7CD81472F99959A0ABE832476560DCC675E267BA1024177332EBE2205E02)
    - Failed: The package does not meet the basic release requirements and cannot be released.
      - If a result code is displayed next to Failed, for example, 993, as shown in the following figure, you can click the result code link to view the FAQs and make modifications based on the causes and suggestions provided in the FAQs.
        ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/hzP_OBP6QeGtCFLpibb-Yw/en-us_image_0000002523809174.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=152B45663E5536F947B1B3BFC652F07588F08186AFEBCF44585F22692B91C225)
      - If View report is displayed next to Failed, click View report to access the check result details page.
        ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/JkgYmJtiS322xxX83Vk9Eg/en-us_image_0000002554729075.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7AABC489F01CEDDDB97E200EE1AC0F284819DE8AEF898EFAF1638C638FCACD6)

#### Configuring Version Information

Now, you can select the package to be released, configure the release countries/regions, and copyright information, and submit your app to AppGallery Connect for review.

#### Selecting the Package to Be Released

1. In the navigation tree on the left, click Draft under Version information. In the App version area, click Select version.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/5afpE4uDRZKUj8_1c8h5wA/en-us_image_0000002268665166.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8737A6E4CC209ACAAE84DA6B8A1921E7338F6D3D8DC615CD278032253747E30)
2. Select the package uploaded on the Package management page and click Select.
  When selecting a package, you can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/Vz4CGBS6T469uJYd0yxLVw/en-us_image_0000002214842925.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=354A50D4343BD1849C1E6EBB024D259E2F34D25F4BEF4CA7ED79301651705401) in front of the file name to view the package details, such as the package name, SHA-256, size, and API version. Ensure that the package information is the same as that of your version to be released.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/p02m_eFvSH6RafBEWVTXvg/en-us_image_0000002179322590.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=DED3D883FEBED03AB846D35C944EB8D593E985C6F6AE3F4C40473303AD2E0BB4)
  If the message "No version available" is displayed, the possible causes are as follows:
  - You have not uploaded a package for your app. In this case, click Upload to go to Package management to upload your package.
  - The uploaded package failed to be parsed. In this case, click Upload to go to Package management, resolve the problem based on the error information in the Status column, and upload the package again.
  - You have set Usage scenario to Only testing when uploading the package. In this case, click Upload to go to Package management, upload the package again, and make sure that Testing and official release is selected for Usage scenario.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/acUU92NVTE-dRogLUMr36Q/en-us_image_0000002304406161.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=4136A1A970AB1B01592F7B02C59A0636306E3A4E0313A9CE5A6789BF5701B428)

#### Managing Release Countries/Regions

After you submit your app for review, we will check whether your app complies with local policies and religious/cultural practices of each release country/region. If not, we will remove the country/region from the release countries/regions of your app. To check the final release countries/regions of your app, go to **Version information** > **Country/Region for release** after your app is approved.

In the **Country/Region for release** area, select the countries/regions in which your app will be released based on your needs.

- If you select All countries/regions, the app will be released in 200 countries or regions. The app will be automatically released in any new countries/regions where AppGallery becomes available in the future.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/dBQb3VPcRDOxPu6XsuEAhQ/en-us_image_0000002545846615.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=30F8C3AEE464DE9981BF5E2C8DCB6CA26B1AE999D04C4A5B0099683BDAC4EC37)
- If you select Selected countries/regions, your app will be released in the selected countries/regions. If you select New countries/regions, AppGallery will automatically distribute your app to all new countries/regions where AppGallery will be made available in the future.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/8np5PDMtSLWHCAw3baHeUw/en-us_image_0000002514526676.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BB659D36FA6F865F926CC1C271A98F1CEF6D2B8918BEB50BD125D6FECB9CB67)

#### Configuring Basic Localization Information (Full Introduction, Brief Introduction, New Features, and Visual Assets)

In the **Localization** area, configure the full introduction, brief introduction, and new features of your app, and upload its visual assets.

- The Language drop-down list box displays all languages you have set on the app information page. If you have configured multiple languages on the app information page, select the languages from the Language drop-down list box and complete basic localization settings for each language. You can upload visual assets for each language. If no visual assets are uploaded for a language, the visual assets in the default language will be used.
- In the Language drop-down list box, you can only switch between available languages; adding or deleting languages is not supported.

1. Complete the app information including the full introduction, brief introduction, and new features.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/Kjafou4EQDGCrrDFP_lvNg/en-us_image_0000002392638105.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=86463AE338C1351E8D1AC063B0034388C9DDB6EE278C2C36CAB8C385CAE59BDA)
  | Parameter | **Description** |
  | --- | --- |
  | Full introduction | This parameter is mandatory. Describe the functions and positioning of your app, with up to 8000 characters. |
  | Brief introduction | This parameter is mandatory. Briefly describe the features of your app. A good brief introduction can help acquire more users. Enter a maximum of 17 characters in Chinese or 80 characters in other languages. |
  | New features | This parameter is optional. Describe the features of the new version with up to 500 characters for the Chinese mainland site and 1000 characters for other sites. The new features will be displayed on the update screen of AppGallery, helping you increase your app downloads. |
2. Upload visual assets such as screenshots or videos for each device type. For details about the visual asset specifications, please refer to App Information and Specifications for App Visual Assets.
  The device tab pages displayed depend on the supported device types you have selected. The figure below is just an example.
  - Mobile phones and tablets share the same visual asset, which can be uploaded on the Mobile phone/Tablet tab page.
  - Sports watches and smart watches share the same visual asset, which can be uploaded on the Watch tab page.
  - For visual assets to be displayed on Vision devices, upload them on the Vision tab page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/f3lgkLBCQ82c1abtJmXlSg/en-us_image_0000002275186049.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=44D37BE1911CACFF7EC2343DF6F9BDA7E17F0022E77D91D954DB39901F30DD74)

#### Deciding Whether the Version Is for Open Testing

Open testing is used to invite specific users to download and test your app version. The version for testing is available only to invited users.

Currently, open testing for HarmonyOS apps supports only mobile phones, tablets, and smart watches.

- Select No to release the version as a formal one.
- Select Yes to release the version for open testing and complete required configurations.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/U6tqreH1S66yjdVpaLyl4A/en-us_image_0000002214688593.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1CE9D39B0E42B5593BCDE1ADCFED11ABCF2DA58511904C398C9558E7641EDA5)

#### Configuring Payment Information

You can choose whether to offer your app as a paid or free one in the **Payment information** area.

The payment type cannot be changed after a formal version is released.

- Free: Users can download your app from AppGallery for free.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/3lg8AB9YRBqiJSU4BLN9NA/en-us_image_0000002179482370.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=A984066424964F1EBDC2D894041570C4DC7FB04328C9823BD45EC641786C8D47)
- Paid: Users need to make a payment to download your app. To make your app a paid one, also enable Merchant Service and sign HUAWEI Developers Merchant Service Agreement.
  - You can set your app as a paid one when only Sports watch is selected for Devices supported.
  - Currently, the paid download capability for smart watch apps is available only to invited developers. If you want to get invited, send a request to Huawei operations personnel. After receiving your email, Huawei operations personnel will arrange a support specialist for you within 1 to 3 working days. Send a request email according the following requirements:
    - Email address: developer@huawei.com
    - Email subject: [Enabling paid download for my smart watch app]-[App name]-[App ID]-[Company name]-[Developer ID]. For details about how to query information such as the developer ID, please refer to Viewing App Basic Information.
  - Paid HarmonyOS apps do not support promotional pricing.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/cKYjS45FRGW0dGTYcw4E7A/en-us_image_0000002214843005.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAF5A69DAA136385903CD36736588C94E2A720DD9228C8269B33F04EC32115DF)
  Set **Default currency** in the **Payment information** area. Then click **View and edit** to access the **App price** page where you can set **Default price (tax included)** and **Pinned country/region**. The following table describes the parameters.
  Before clicking **View and edit** to configure app price information, remember to click **Save**.
  | Parameter | Description |
  | --- | --- |
  | Default currency | Currency in which your app price is displayed by default. The one that you selected in the **Payment information** area is displayed here. The price defined by **Default price (tax included)** is in the default currency. For example, if the default currency is CNY, the default price will be displayed in CNY. |
  | Default price (tax included) | App price displayed in the default currency. Enter a non-zero integer or a number with two decimal places. After **Default price (tax included)** is set, click **Convert prices** to convert the default price to local prices of other countries/regions based on exchange rates. For details, please refer to the [conversion rules](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-conversion-rule-description-0000001146614687). You can also manually change an app price for a specified country/region in the list as required. NOTE: In the event of an exception, such as not finding an exchange rate when converting the price for a specific country/region, you need to manually enter the app price. If the currency in a country/region has changed, you need to reset the price as prompted before submitting the app for review. Otherwise, the price information cannot be saved. |
  | Pinned country/region | You can pin some countries/regions on the top so you can view and edit their local prices at ease. These countries/regions will be displayed on the top after the setting is saved. |

#### Configuring In-App Purchases

Select one or more types of in-app purchases supported in your app, such as payments for virtual items or subscribing to memberships.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/1oDnBk6nSESwCK00O6F44A/en-us_image_0000002214688605.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2BCD41DA59BB96CEC508E9FDF3CF9859A11F9B912F950AB5E0CC6239B6F38D3)

#### Configuring Content Rating

Age rating information is mandatory for you to describe the intended audience of your app. Age ratings displayed on AppGallery help users find apps suitable for their ages, especially for minors.

Fill out the questionnaire, and you will get the age rating result.

1. Click Set.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/yyJ_ANmJQmOkPef-q2ULjA/en-us_image_0000001338811305.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=67CB56D8B87F7D5F099278B07102E5FC5124BC85A56C89844331E54CB56BE3C0)
2. Click Start questionnaire as prompted.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/MFUVXE51TaeQgEx4rz8ebQ/en-us_image_0000001286251756.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=C22982115FD76CE437528C223615ED50FAFD332EF32097DB0BF77859FACB97A6)
3. Answer questions as required. If you want to modify an answer, click the corresponding position to answer again. If you cannot complete the questionnaire now, click Save for later use.
  Please answer the questions in the age rating questionnaire based on the actual situation. False statements about your app content may lead to app removal or freezing.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/Z_x7MmEkSjqObCgnLXX6KA/en-us_image_0000001286411824.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=C05B9770FC27B71C0706912D81E5C10986A5466DC93322E61795AFD9821A1CA2)
4. After answering all the questions in the questionnaire, click Verify to view the youngest age group applicable to your app.
  If the content rating result is **Rating rejected**, view the detailed rejection reason on the page, modify the content, and upload your app again.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/e6iA1wo3QAilsM0bMCPuyg/en-us_image_0000001286571912.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA7918C8734EC186643E567CC825E31102D484BFD2DA797FBA92941C512C5D53)
5. Based on the youngest age group applicable to your app, select the expected age rating based on the app requirements, and click Submit.
  If the age rating of your app is **16+** or lower, but you think the content is more suitable for users over 18, you can select **Rated 18+** under **Your expected age rating**, and your app's content rating will be **18+** on AppGallery.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/7YUtLgIISMWqBrJqC3Ez7Q/en-us_image_0000002381608136.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=3194A08B3321ECCA2A4D56A9FE998F1B3E6249D45B65CFDBB7463A84B58358F7)
  If you have categorized your app as a **Kids** app and you have selected rating **3**, 7, or **12** for this app, you will be prompted to confirm whether this app is intended only for kids again.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/pSR9r5RzQ-qyGbuX_A4EeQ/en-us_image_0000001518953561.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=F04EE70AB7BF2F494BAEBFC33892CD8E5E7ECE7BE5AD7C7FFB7454DCC3204ADB)
  - If you select Yes and your app's category is Kids, by clicking OK, your content rating configuration will be successfully submitted.
  - If you select Yes but your app's category is not Kids, you need to change its category to Kids. You can click the link in the prompt to go to the App information page and change the category.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/fSgvczeoRtqCVbCOXb_Npw/en-us_image_0000001468192938.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=670A73B2625836C260F27E37D09EC016D3652B601175E31B227AE59E500FEC53)
  - If you select No, by clicking OK directly, your content rating configuration will be successfully submitted.
6. After the rating is submitted, view the age rating result in the Content rating area.
  The age rating questionnaire is subject to changes. When that happens, you will be instructed to fill out the questionnaire again and submit your app for release.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/JdP0RWMOTr2uA13hHGP-qg/en-us_image_0000001286600326.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2EA42B3C91EC4D28229BBE177E6739219AAC11915685B93D1A7D6B186DBF5E6)
  You can click **Set** in the **Content rating** area to fill out the new questionnaire.
  If you want to update your app, and the new version contains content that is no longer in accordance with the answers that you provide earlier in the age rating questionnaire, you need to fill out the questionnaire again in AppGallery Connect by clicking **Set** to update the answers. Otherwise, your earlier answers will be applied to your new app version.

If you have any other questions, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=9069).

#### Configuring Privacy Permissions

If your package needs to obtain sensitive privacy permissions or restricted permissions from users, configure relevant information in the **Privacy description** area. Otherwise, go to the next step. The reason for using a permission cannot exceed 500 characters.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/Jl5QqZzLRxitMYSkh7yDNA/en-us_image_0000002179482438.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=623B845E8558ECC954C0E2C1A8D289F91A42782BCC3F57489639E4E8FBA3EACC)

- If your package needs to obtain sensitive privacy permissions from users, you must describe the reason for each permission. There is no need to upload a usage scenario video.
  Enter the reason for using each permission by referring to [Specifications and Suggestions for the reason Field](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions#specifications-and-suggestions-for-the-reason-field). If the reason you set for the **reason** field is automatically displayed here, you do not need to enter the reason again.
- If your package needs to obtain restricted permissions from users, you must describe the reason for each permission. In addition, upload a usage scenario video for each permission.
  - Upload a video in .mov, .mp4, .MOV, or .MP4 format (H.264 encoding), with a maximum size of 500 MB.
  - Enter the reason for using each permission by referring to Specifications and Suggestions for the reason Field. If the reason you set for the reason field is automatically displayed here, you do not need to enter the reason again.
  If your package requires restricted permissions, ensure that you have requested these permissions successfully before creating a release profile. Otherwise, your app will be rejected. If you have not requested these permissions, request them and [a release profile](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-add-releaseprofile-0000001914714796), and upload your package again.

#### Providing a Privacy Statement

In the

Privacy statement

area, provide relevant URLs.

- Privacy policy URL: Users can access this website to understand how your app processes sensitive user data and device data.
- Data subject right URL: Users can access this website to exercise their rights, for example, deleting, modifying, and exporting their personal data.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/CJutKk5sSc6G88CrQONTXw/en-us_image_0000002275027625.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2C0DA3D93B5EC37BD05AB79FE049E770113271326AA0E3CCC7802C1ED76325E)

#### Adding Privacy Tags

- Privacy tags can be displayed to users on AppGallery only if the AppGallery client version is 11.2.2.300 or later.
- You need to configure privacy tags for a HarmonyOS app that supports mobile phones, tablets, PCs/2-in-1 devices, or Vision devices.

You can choose whether to display privacy tags on your app details page, helping users learn about how your app will use their personal data.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/Wyd-lV-LS9yl66d8IhV5yQ/en-us_image_0000002214688665.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D9B36C5A8A6B09E8B5F5DFD50A7598887D68E622C3121F3DC55663AD62668DA)

- If your app does not collect user data, set Collect personal data to No.
- If your app collects user data, set Collect personal data to Yes and set privacy tags as follows:
  - For details about service scenarios and data items in each scenario, please refer to AppGallery Privacy Tag Service Description.
  - Do not select Advertising and marketing if your app does not involve such service scenarios.
  1. Set Collect personal data to Yes.
  2. In the Service scenario area, select one or more scenarios in which your app will use user data.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/CsSmflPLTueBvaVLejojYA/en-us_image_0000002179322742.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=36B34D18457B75BD5ED4C13FD80C7BC5184E56195A35197D4C63A4EB266A6C96)
  3. On the tab page of a selected scenario, click +Add in the lower left corner.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/aoGJigKaRKW1YbNPoUBAZQ/en-us_image_0000002179482482.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECB2A92196B3348386A5EC12E781B39F17D944407C1F64650C52C87A0F1681E2)
  4. Add data items for the selected scenario and click OK.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/aleuFDkkRyyQppsB0eHpWw/en-us_image_0000002214843117.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A58F29B6F8E01C325B1BAC78CE4330A8BFB5D0BBD2FE256EB218B0C04FE51E7)
  5. Confirm all added data items of the selected scenarios on the Summary tab page.
    For each scenario, add at least one data item. If you have not added any data item for a selected scenario, a red dot is displayed in the upper left corner of its tab page.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/x31kdJrORw-HdL5-in3eVA/en-us_image_0000002214688721.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB92E501586A3ABB0DEC659E1EF61EF59D583E6E067D97094CBDD78758D9E946)
  6. (Optional) If you want to delete a data item from a scenario, go to its tab page and click Delete next to the data item.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/oQu6M-2aTYyfJHjxlk2q4A/en-us_image_0000002179322806.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C8863CE510C4EA50C9729397FC68296E41B4E6FD411683B21186DA087D240FA)

#### Configuring AI Function Declaration

According to laws and regulations, when an app is released or submitted for review, the app service provider must specify whether the app provides the generative AI service. For details, please refer to [FAQs About Labeling Content Generated by Artificial Intelligence](https://developer.huawei.com/consumer/en/doc/app/50111-10).

- If the package does not contain AI-generated content, select Not involved for Generative AI service.
- If the package contains AI-generated content, select Involved for Generative AI service. Then select the generative AI service type, and proceed to Copyright information > Authorization letter and other materials to upload AI content identification materials and relevant qualification documents.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/8UaF3-hHRLKgkiKF2q7qeQ/en-us_image_0000002514700500.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=2939772117001D948E0B8374BF81A3EF15D8A5A2DF62CD9B9A30489190B8C045)

#### Setting Copyright Information

In the **Copyright information** area, upload the qualification materials required for releasing your HarmonyOS app.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/HyDEzIkuQ4qVrf8n1_Tiow/en-us_image_0000001474270117.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=64FFC2C1BE2E40E829BD253B59048B91B94A50123F48D34CDE757E6BD98107D7)

The requirements for copyright information slightly vary depending on the app type and release country/region.

- If your app is released in countries/regions including the Chinese mainland:
  App copyright certificates or agency certificates are mandatory for mobile apps. You can only upload JPG, PNG, or BMP images, and each image cannot exceed 15 MB. By default, five image upload boxes are displayed. To add more images, click the plus sign (+) in the dotted box. You can add up to 10 images.
- If your app is released outside the Chinese mainland:
  App copyright certificates or agency certificates are optional. You can only upload JPG, PNG, or BMP images, and each image cannot exceed 15 MB. By default, five image upload boxes are displayed. To add more images, click the plus sign (+) in the dotted box. You can add up to 10 images.

Click [here](https://developer.huawei.com/consumer/en/doc/app/80301) to learn more about the requirements for copyright qualification documents.

If the number of copyright proof images exceeds the maximum, you are advised to combine the images before uploading them.

#### Configuring the Publication Approval Number (for Game Apps Only)

If your HarmonyOS app is a game and supports mobile phones and tablets, provide the game's publication approval number.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/-7mWG1GgSs-mOi1r_BGHJQ/en-us_image_0000002214688741.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E77DFB8AD4B3C63FBE90B3B41754B222B6EE24D633A8C1F7421C378FC7011C7)

- Publication number (mandatory): Enter up to 50 characters as required.
- Proof (mandatory): Upload images of the publication approval document or the authorization letter in JPG, JPEG, PNG, or PDF format. By default, three image upload boxes are displayed. To add more images, click the plus sign (+) in the dotted box. You can upload up to five images, each not exceeding 4 MB. If you upload a letter of authorization, also provide its validity period.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/MlCXJQN-SNWxVlEN-DyiPA/en-us_image_0000002179322826.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=E536F0A2E18A820F4C60373D4AD9A47216983F9004EAC012D04ACCD3D4410159)
  Click [here](https://developer.huawei.com/consumer/en/doc/app/80301) to learn more about the requirements for copyright and publication approval documents.
  If the number of your publication approval images exceeds the maximum, you are advised to combine the images before uploading them.

#### Configuring the Review Information

In the

For reviewer

area, enter remarks that you need to leave to Huawei reviewers. The information will be displayed only to reviewers.

- The remarks can be any additional information that may help with the review, including special configurations required during testing.
- If authentication is required during the review of functions such as sign-in, information query, and payment, provide a test account for Huawei reviewers to test these functions.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/jN9f3SnkT3aZAAXp0hyINg/en-us_image_0000002179482514.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=261A4A9E5AD64BF32FD64322E3118B1D375818E71651C98A86C8EC47D39B8A81)

#### Scheduling Your App Release

You can release the app either immediately after it is approved or at a specified time.

The specified time is set in your local time, which will then be automatically converted into the UTC time before being displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/Wtybpo9XQJa_FprIdgoHOA/en-us_image_0000002214688745.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=61123823057EC4CB31F300CE00AB5D1C9706A49F08391259E9AD939407EFFE15)

#### Submitting for Review

1. Click Submit in the upper right corner. In the displayed dialog box, confirm the version number, and click OK.
2. After the app is submitted, you can view its status in Status on the Version information page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/WkneXCzjQPmpX0Cseh9avQ/en-us_image_0000002240104830.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A1D3BA9A044124F058001125DF6B07200DD73458804BFBFB7EAE6062F0439F0)

#### Manually Releasing an App

If you have set a specific release time for an approved app, you can manually release it at any time before the set release time. To do so, click **Release now** in the upper right corner of the **Version information** page and then click **OK** in the displayed dialog box. Manual release will take effect in a few minutes.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/LAjQ9DfbRfSPvHdNJXk9Jg/en-us_image_0000002179482534.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=824B92C0B250772C487118AA6CC72E93D0497979128F64983F019C5DE9DBD593)

After your app is successfully released, AppGallery Connect will re-sign the app to ensure that the app source is valid and the app can be properly installed. Re-signing does not change the signature of your app or affect subsequent app updates.
