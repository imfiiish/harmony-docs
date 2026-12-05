---
title: "Releasing an Atomic Service"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-harmonyos-releaseservice-0000001946273965
fileName: agc-help-harmonyos-releaseservice-0000001946273965
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Releasing an App > Releasing an App (APP)"
updated: "2026-06-01 03:30:21"
---
# Releasing an Atomic Service

After developing, debugging, and testing an atomic service, you can submit a release request in AppGallery Connect. After the request is approved, users can search for your atomic service on AppGallery.

- This guide applies only to the release of existing atomic services running on HarmonyOS 4.X or earlier versions. By default, a newly created atomic service runs on HarmonyOS 5.0 or later. For details about how to release such an atomic service, please refer to Releasing an Atomic Service.
- Currently, atomic services can be released only in the Chinese mainland.

#### Before You Start

- Configure the project signing information in DevEco Studio using the release certificate and release profile, and build an APP package that carries the release signing information. The APP package must meet the requirements listed in the following table.
  | Specification | Description |
  | --- | --- |
  | APP package size | 10 MB or less. |
  | Size of each module in the APP package | For an atomic service adopting the stage model:The size of each module of any type in your atomic service must not exceed 2 MB.The total size of a module and the [Harmony Shared Packages (HSPs)](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hsp) it depends on via the dependency mechanism is 2 MB at most. NOTE: **If an HSP is required by both an entry package and subpackages, it is only counted in the size of the entry package and not again in the subpackages.** For example, if an atomic service contains an **entry** package and subpackage 1, the **entry** package depends on HSP 1 and HSP 2, and subpackage 1 depends on HSP 1 and HSP 3, then the size of the **entry** package = **entry** package itself + HSP 1 + HSP 2, and the size of subpackage 1 = subpackage 1 itself + HSP 3. The total size of all modules for a device type of an atomic service is 10 MB at most. For an atomic service adopting the FA model: The size of each HAP is 10 MB at most. |
  | Number of modules in the APP package | For an atomic service adopting the stage model: For a device type, there can be only one **entry** package and 0 to *N* **feature** packages or HSPs.For an atomic service adopting the FA model: For a device type, there can be only one **entry** package and no **feature** package or HSP. |
  | HAP type | All HAPs in an atomic service package must be installation-free. Specifically speaking: For an atomic service adopting the stage model, ensure that the **bundleType** field in **AppScope/app.json5** is set to **atomicService**.For an atomic service adopting the FA model, ensure that the **installationFree** field in **src/main/config.json** of every HAP is set to **true**. |
  | APP package name | Ensure that the APP package name is the same as the package name automatically generated during [atomic service creation](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-createharmonyapp-0000001945392297) in AppGallery Connect. |
- Properly prepare the following items.
  | Item | Description | Needed for Apps Released in the Chinese Mainland | Needed for Apps Released Outside the Chinese Mainland |
  | --- | --- | --- | --- |
  | App icon | Prepare the app icon according to the [specifications for app visual assets](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-app-material-requirement-0000001146534651). | Yes | No |
  | For open testing | If you want to release an open testing version, [create a test user list for open testing](https://developer.huawei.com/consumer/en/doc/development/AppGallery-connect-Guides/agc-userlist-introduction-0000001071318960). | Yes | No |
  | Privacy permission description | Check whether your atomic service needs to obtain user privacy information. If so, prepare a description of the permissions, the range of devices where the permissions are used, a video of the usage scenario, and the reasons for using the permissions. | Yes | No |
  | Privacy statement | Privacy statement URL: If your app collects or processes user information, provide a valid URL to your privacy statement, and ensure that the URL is accessible from the Internet.Data subject right URL: Provide a URL for users to exercise their privacy rights, including deleting, modifying, and exporting their personal data. | Yes | No |
  | Electronic copyright certificate | Prepare an electronic copyright certificate in PDF format. | Yes | No |
  | App copyright certificate or agency certificate | Prepare the copyright certificate or agency certificate for your atomic service. | Yes | No |

#### Configuring App Information

Configure basic information about your app, which includes the compatible devices as well as the app name, app icon, and app category displayed on the app details page on AppGallery.

#### Accessing the App information Page

1. Sign in to AppGallery Connect and click the One-stop platform for atomic services card below Getting started.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/uyLkLA-eR1Sg-oDE6JMYfg/en-us_image_0000002532468293.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3FE93C65EBE269BB21520CFEA482EA1D5552CD08D7650D4614BA7E0DB3468EE)
2. Select the atomic service to be released from the drop-down list in the upper left corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/9v3ldq3LRwaZuNlFOvQqcw/en-us_image_0000002567513976.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=6998555812A38B6CC031F0A9256E79D9FA72FC152A6F381112788FE15AD17C75)
3. In the navigation tree on the left, choose **App information** below **Atomic service release** and configure app information.
  When configuring app information, click **Save** at any time you want to save your modifications.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/_IATIH7_Sk-G9huzu_osXg/en-us_image_0000002532548209.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA6104747B4E4E26994079680CDBCDE8AFD5797041228818CAF6A8C926B4409B)

#### Configuring Supported Devices

The device types selected when you created an atomic service are automatically selected by default in the **Devices supported** parameter in the **Basic information** area. You can change the device types as needed.

Select the supported device types in AppGallery Connect based on the device types declared in your package (that is, the enumerated values of [deviceTypes](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#devicetypes) in the **module.json5** configuration file). Ensure that the device types declared in your package cover all the supported device types selected here.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/NdO4hJFbS5SDUO9McSKP0w/en-us_image_0000002477105150.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BDB78826EB1F1A6344C902F077D6329D061252EB74B18FF4C78ED9A31A66869)

**Before configuring supported device types, pay attention to the following:**

- If you select Router during atomic service creation, you cannot select other device types.
- Before releasing an atomic service, you can change the supported device types, including adding and deleting device types. However, once the atomic service is released, you can only add but cannot delete device types during an update of the atomic service.
- For Vision devices, you can also select Remote control as the input device.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/3BKm11slRH2IFbwmIPxn1w/en-us_image_0000002464709985.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=376456D7BD234992C6675FCE00DF033891D1FAA63FD37E9AC70A7B9B93E38B80)
- The compatibility configuration displayed after **Mobile phone** or **Tablet** is selected for **Devices supported** only takes effect for HarmonyOS NEXT apps and atomic services.

#### Configuring Basic Localization Information (App Languages, Name, and Icon)

In the **Localization** area, you can configure the atomic service languages and name, and upload an atomic service icon.

1. Configure atomic service languages.
  The default language selected for your atomic service during atomic service creation is displayed here by default. To add another language for the atomic service, click **Manage languages** next to **Language** in the **Localization** area.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/J2qjTQOtSU6T2vFvIL3Fyw/en-us_image_0000002065761081.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA84A4F884F01E3FFDC38C07F98BBE99BDB7DB983E02C7D3BD122DC899BADFB1)
  If you have configured multiple languages, select the languages from the
  Language
  drop-down list box and complete basic localization settings in each language. You can upload visual assets for each language. If no visual assets are uploaded for a language, the visual assets in the default language will be used.
  - If a language has a green check mark displayed on the right, basic localized settings have been completed for it.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/Y9bGARlKScSXX9iyOMn5fQ/en-us_image_0000002030312540.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B1A7465DD092EBE0AA7EA00AC79CF937FC93FC1976053CDA72A2B0CBC077E27)
  - If the basic localized settings are not completed for a language, a message in red is displayed.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/8vO_gGD1QH2QP-_txzxEQg/en-us_image_0000002065721109.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=A4BEE14147C487F053A9C8CF9C1314029B530F65E52FC4F5C5ADE63BD803AF2D)
2. Enter an atomic service name.
  The default name is the one set for your atomic service during atomic service creation. The name can be modified but must meet the following requirements:
  - The atomic service name must be the same as that in the package and comply with rules in Atomic Service Information.
  - The atomic service name must not be identical to any atomic service that meets the following conditions: it is under the same account, uses the same language, targets the same device type, and is in one of the following states: publicly available, under release review (submitted within the past month), or removed (with approval completed within the past 180 days).
  - The atomic service name must not be identical to any HarmonyOS app or atomic service under other developers' accounts that meets the following conditions: it uses the same language and is in one of the following states: publicly available, under release review (submitted within the past month), or removed (with approval completed within the past 180 days).
  If the system displays a message indicating that the atomic service name already exists, use another name. If you find any infringement or piracy, file an appeal through the [interaction center](https://developer.huawei.com/consumer/en/doc/distribution/app/agc-help-interaction-center-0000001146518763).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/3Ki_Hwl7RbK6CjnV6UR3UQ/en-us_image_0000002372126937.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB88948182FC8CF670A9BFB6BA33EF72FA34D2D0C9D7977B76BDAEDB03645E06)
3. Upload an atomic service icon for each type of device on the corresponding tab page. The atomic service icon must be the same as that in the package and comply with rules in Atomic Service Information and Specifications for App Visual Assets.
  The device tab pages displayed depend on the supported device types you have selected. The figure below is just an example.
  - For an atomic service designed for mobile phones, tablets, or watches, use the atomic service icon generation tool to automatically generate a standard icon. Otherwise, the atomic service may be rejected due to a non-standard icon.
  - Mobile phones and tablets share the same visual asset, which can be uploaded on the Mobile phone/Tablet tab page.
  - Sports watches and smart watches share the same visual asset, which can be uploaded on the Watch tab page.
  - For visual assets to be displayed on Vision devices, upload them on the Vision tab page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/Fne1PZWdQyeLBma-py09pg/en-us_image_0000002464672121.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=EAC4041FCCDA47C305361938372317BDAEFB5F6445D05F8F56BEFD3D72C18EB9)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/9SZZCBPSTqekyKUPr1FoDw/en-us_image_0000002431313714.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=A4DA2734CB6C1B639F3638D85BE213A0AA3ACF243132A493990C58239E81989A)

#### Setting an App Category, Tags, and Qualifications

Select the category to which your atomic service belongs and atomic service tags in the **Categorization** area based on the functions and content provided by your atomic service. Then submit the required qualification documents. Click [here](https://developer.huawei.com/consumer/en/doc/app/80302) to learn more about the requirements for qualification documents.

For apps running on watches, only categories can be set, while tags cannot.

1. Click Set to access the Category tags and qualifications page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/Yfi7vevTTSSJ5AfB0BMkpw/en-us_image_0000002338290474.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C090137B5378492DB6C33156E290F06BE11CE1C4ECA2D149592064A9BF90A9B)
2. Select a level-2 category from the App category drop-down list box.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/QTNQJbYOTqm8YEiayZuEHQ/en-us_image_0000002500788440.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA58F309B6B3B8EFEA59F8C812D1A39F35C86EB8A769E06A18E8C547705C3572)
3. Click Add tag next to App tag and select tags.
  You can select up to five tags, and filter them by level-2 category during selection.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/R4v2SPowRc6TcNYcKtWTIg/en-us_image_0000002500628588.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4C21D844DAFDDE5E60758C1BE1E5E73BE6E460DC4687D707A5B947518EB6FF8)
4. After you select a category and tags, the UI will display all qualification documents that you need to upload. The qualification documents are associated with the selected category and tags.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/I3Zno6xGQWukF2PrrRfreA/en-us_image_0000002500788544.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1BE5999FED70362D62F4890F22AAD25E1E914AF61FDA505A3A7B1E3E2E9BBBF)
5. Click Upload next to each qualification document, upload the qualification document according to the instruction, and select the validity period of the qualification document.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/rJ8jIVbRQWC1HwGvnstTsg/en-us_image_0000002287266301.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DC01755E9EC2FFA24CB52C417F5818B373B9FDE4FC3E3A3CBDE1FEB98B822C8)
6. Click Submit in the upper right corner of the page to submit your qualification documents. Huawei operations personnel will review your qualification documents within 1 to 3 working days. While the review is pending, you can click the refresh icon next to Pending review to check the review status or click View in the Operation column to view the uploaded qualification documents.
  The configured tags can take effect only after the qualification documents are approved.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/NwAc7WMsRQSzCNp8vamuEA/en-us_image_0000002287378973.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2B987C731A096646647700514FB942E92535D05AD3C6240658D0448C604D063)
7. After your qualification documents and tags have been approved, click Add tag and select tags that have taken effect. If you have selected multiple tags, click Set as primary tag to set one of them as the primary tag. The primary tag must be associated with the app category you have selected.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/e4kIEOYwSlqi9yAf7EAqrQ/en-us_image_0000002252701120.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=6113FD44863CA3FA09FCE6F57015F13A0FFB3948F84DD5CEE7441ABFA8A4E4AE)

Note that if the **Category tags and qualifications** menu is not displayed for your atomic service, you can directly select a category and tags in the **Categorization** area on the **App information** page.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/jlMcj4Z4T-K37LqzTDsIbA/en-us_image_0000002202509786.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C3F78C6E6F4BF2ACAE5C53C8B2AFA6DD5D925385A3BAED3BF4D5DB17F03F7AB)

You can apply to Huawei operations personnel for access to the **Category tags and qualifications** menu if needed. After receiving your email, Huawei operations personnel will arrange a support specialist for you within 1 to 3 working days. Send a request email according the following requirements:

- Email address: agconnect@huawei.com
- Email subject: [Request for atomic service qualification review]-[Company name]-[Developer ID]. For details about how to query information such as the developer ID, please refer to Viewing App Basic Information.
- Email body: Please specify the reason of your request.

#### Configuring Service Information

You can also configure your service information, which will be available to users in regions where your atomic service is accessible. We may also provide your customer service contact details for atomic service inquiries. Please ensure all information is accurate. Your service information includes:

- Read-only parameters: Provider name, Provider name in English, Developer name, and Developer name in English
- Optional
  - Website: Enter a valid URL starting with http:// or https://. This parameter is available only for app-type atomic services of enterprise/individual developers in the Chinese mainland and enterprise developers outside the Chinese mainland.
  - Customer service phone number: Please use the format of International calling code/National calling code-Phone number, for example, 0086-137*xxxxxxxx* and 0755-*xxxxxxxx*.
  - Email: Enter a valid email address.
  - Customer service QQ: Enter a valid QQ number.
  - App issue feedback path: Enter a path for atomic service issue feedback, for example, AppGallery > Me > Help.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/3E8_iypkSbixQfASWoX-Pw/en-us_image_0000002371608804.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=F496EBD5ACD6DFB8AF61E6EBD71A7D6AA9C7E2F5DBFD8461BB23BB46192C2078)

#### Uploading Your Package

After entering the atomic service information, you can upload the package. AppGallery Connect performs a basic validity check on the uploaded package. Only the package that passes the check can be selected during version release.

- Ensure that the API version of the package matches the HarmonyOS version on which the atomic service runs. For atomic services running on HarmonyOS 3.1, 4.0, or earlier, only packages with API version earlier than 10 can be uploaded.
- The package for sports watches contains JavaScript source code required for the standard JavaScript runtime of sports watches. Please keep the code asset safe.
- The device scope declared in the package must include all devices selected as supported in AppGallery Connect. Compatible devices do not need to be included.

1. In the navigation tree on the left, choose Package management below Atomic service release and click Upload in the upper right corner of the page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/TQyJClr_SsqDQSr4B55xVg/en-us_image_0000002532469215.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=338F691D19F74794820CCFDE2A0445C2481056E40FC112C11C76E34CB8798D6F)
2. In the Upload package window, select a usage scenario, specify whether your package will be available in the Chinese mainland, and click the plus sign (+) to upload the atomic service package.
  If the uploaded package needs to be released only for testing, you can select **Only testing**. If the package needs to be released officially on the entire network, select **Testing and official release**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/aQfGi0slQKqIt1Y8f7vdmw/en-us_image_0000002073133682.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E1534519F912316E1E3795B758DE7CECDD2DF8800323248F75AC9FD5760E339)
3. After the upload is complete, a record is generated on the package management page, displaying the basic information about the package.
  - File name: file name of the package.
  - Package name: name of the atomic service package, which corresponds to the bundleName field in the package.
  - Version(Version code): version name and version number, which correspond to the versionNumber and versionCode fields in the package, respectively.
  - Build version: build version number, which is used to distinguish different test sub-versions of the same major version. It corresponds to the buildVersion field in the package. If the package does not contain the buildVersion field, -- is displayed.
  - Device type: supported device types, which corresponds to the deviceTypes field in the package.
  - Usage scenario: package usage scenario selected during package upload.
  - Uploaded: time when the package was uploaded.
  - Status: validity check result.
    - Passed: The package fully complies with HarmonyOS ecosystem specifications and can be submitted for release. You can click View report to view the details.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/gjhAz56-SVyVL7VCZe1Oyg/en-us_image_0000002554729251.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=00F9D8EDBE2A9FB2D6B0F6061318A4395997450ADF1D7192E551698487EBC1C9)
    - To be optimized: The package can be submitted for release, but there are some issues that may lead to rejection during review or negatively impact user experience. You are advised to click View report to view the detailed check result and further optimize your package.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/rnxYkpyLSiiCxM3sIqBpeg/en-us_image_0000002523809346.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=6AF963C26DA3B62F1B610A43D8EE05A50EDCF61833A6BA4521365777F95BCB82)
    - Failed: The package does not meet the basic release requirements and cannot be released.
      - If a result code is displayed next to Failed, for example, 993, as shown in the following figure, you can click the result code link to view the FAQs and make modifications based on the causes and suggestions provided in the FAQs.
        ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/Ki0MccVsSfesC9fkGuB-Ew/en-us_image_0000002554849289.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=3CAC7938C7B0618EAF6EC109E8FF93BB04CF6BE6977F932D846E4A7AA0D885FE)
      - If View report is displayed next to Failed, click View report to access the check result details page.
        ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/X4Za1MK_RQuIEuoklF-ddQ/en-us_image_0000002526692802.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFEAB4607709DA0D2768C35F7857E82213D302FE604C49564927E2455A97ECBB)

#### Configuring Version Information

Now, you can select the package to be released, configure the release countries/regions and copyright information, and submit your atomic service to AppGallery Connect for review.

#### Selecting the Package to Be Released

1. In the navigation tree on the left, click Draft under Version information. In the App version area, click Select version.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/iHWdckRkS6Sf7_5VASVajQ/en-us_image_0000002268758858.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B18F46F3BB21E05537E95D6FAA18BD12DBBB4E9F3522E1B1F637C157C3E1486)
2. Select the package uploaded on the Package management page and click Select.
  When selecting a package, you can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/bcqJPrs5TVmGxLt0D2NeKQ/en-us_image_0000002111636582.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD9EEAC0D805180E444F49EB1EB34FC6A57EAEF8D7B249337FBE6D635353F5A5) in front of the file name to view the package details, such as the package name, SHA-256, size, and API version. Ensure that the package information is the same as that of your version to be released.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/1stEQDtDSOqfTAlZzTxHRw/en-us_image_0000002030327216.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=081698EC696667658530F06B5E574D4BFD51C3F846DA6A1F47576E18CD1C12D3)
  If the message "No version available" is displayed, the possible causes are as follows:
  - You have not uploaded a package for the atomic service. In this case, click Upload to go to Package management to upload your package.
  - The uploaded package failed to be parsed. In this case, click Upload to go to Package management, resolve the problem based on the error information in the Status column, and upload the package again.
  - You have set Usage scenario to Only testing when uploading the package. In this case, click Upload to go to Package management, upload the package again, and make sure that Testing and official release is selected for Usage scenario.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/FRCrNXs4T42OiuzgFmaJSg/en-us_image_0000002030327600.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=513501A050E611CACBFB4C5B36923FFF5C8FD7CE2D582EEF5E643BFBACA524B5)

#### Managing Release Countries/Regions

In the **Country/Region for release** area, select countries/regions in which your atomic service will be released based on your needs. Currently, atomic services can be released only in the Chinese mainland.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/8Py0yc20SHShAwmcHFLsPQ/en-us_image_0000001945674788.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=3BA76E8737CB47A58C293D2A7FE7C21CFDCB7BDCC8706DB836D8DC9E6A072450)

#### Configuring Basic Localization Information (Full Introduction and Brief Introduction)

In the **Localization** area, configure the full introduction and brief introduction for your atomic service.

- The Language drop-down list box displays all languages you have set on the app information page. If you have configured multiple languages on the app information page, select the languages from the Language drop-down list box and complete basic localization settings for each language. You can upload visual assets for each language. If no visual assets are uploaded for a language, the visual assets in the default language will be used.
- In the Language drop-down list box, you can only switch between available languages; adding or deleting languages is not supported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/DSJHTb12SeSLGV6W6IftSw/en-us_image_0000002545422533.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=76BB50CCB7BD15561AB23669DA39DF9ED7F8914A583CEF86A6AD03800639E013)

| Parameter | **Description** |
| --- | --- |
| Full introduction | This parameter is mandatory. Describe the functions and positioning of your atomic service, with up to 8000 characters. |
| Brief introduction | This parameter is mandatory. Briefly describe the features of your atomic service. A good brief introduction can help acquire more taps. A maximum of 17 characters are allowed. |

#### Deciding Whether the Version Is for Open Testing

Open testing allows specified users to test your atomic service. Only invited test users can access your atomic service for testing, while others cannot view it.

Currently, open testing of atomic services is supported only in the Chinese mainland and is limited to mobile phones, tablets, and smart watches.

- Select No to release the version as a formal one.
- Select Yes to release the version for open testing and complete required configurations.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/Sj6DqBQRTn2PqbJzEGHcNw/en-us_image_0000001917565130.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=40FF4707DFAE98A332D53ECEE36E0286E9A5AE119CCFFD50F851EFFA7947F18B)

#### Configuring In-App Purchases

Select one or more types of in-app purchases supported in your atomic service, such as payments for virtual items or subscribing to memberships.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/O5pc2HcgSpyCFBv5eyBv3w/en-us_image_0000001917405222.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=784F8905A64590A112442366DBF43670E64C4E8E04481DE2B5BACBC2C55017C7)

#### Configuring Content Rating

Age rating information is mandatory for you to describe the intended audience of your app. Age ratings displayed on AppGallery help users find apps suitable for their ages, especially for minors.

Fill out the questionnaire, and you will get the age rating result.

1. Click Set.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/nsAQYmgkTHSu4beH64zfsA/en-us_image_0000001338811305.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4D5D4736700EC69ADD1150142BB27C41A1A71AFEF6EFE4A8902EF75094A0D97)
2. Click Start questionnaire as prompted.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/UsltMxxkTamGOC6uH3utXA/en-us_image_0000001286251756.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=5DDB0F5EA3E2C3EC145B79F676702EF30C62978F3AAED1903A7BCDA8EA718F20)
3. Answer questions as required. If you want to modify an answer, click the corresponding position to answer again. If you cannot complete the questionnaire now, click Save for later use.
  Please answer the questions in the age rating questionnaire based on the actual situation. False statements about your app content may lead to app removal or freezing.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/BxjMYp0vS2mEdpcZWCd6xg/en-us_image_0000001286411824.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=63FBBE10D65C76F840AA4410321B73271BDB6CEE7894CB1219964BD1526B3E59)
4. After answering all the questions in the questionnaire, click Verify to view the youngest age group applicable to your app.
  If the content rating result is **Rating rejected**, view the detailed rejection reason on the page, modify the content, and upload your app again.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/RXz9MpioTSmuI48ikntsjA/en-us_image_0000001286571912.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=D42ED8A7D6593D333D2C3F762F76916124C762FBBCEB8D50414416F04C70E06F)
5. Based on the youngest age group applicable to your app, select the expected age rating based on the app requirements, and click Submit.
  If the age rating of your app is **16+** or lower, but you think the content is more suitable for users over 18, you can select **Rated 18+** under **Your expected age rating**, and your app's content rating will be **18+** on AppGallery.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/viD1IBWuTy-o1Fn5TuUg5g/en-us_image_0000002381608136.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=EAB1BB5E935293CE95E369609C18BD074F3854F4FC636CB1590CD24AC5F67C31)
  If you have categorized your app as a **Kids** app and you have selected rating **3**, 7, or **12** for this app, you will be prompted to confirm whether this app is intended only for kids again.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/iKJBplNjT--A3dPhc9TxuQ/en-us_image_0000001518953561.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9B48D4EB32989925FD876BD89E255349C99212C84DFE0730BC5F8352807D4AE)
  - If you select Yes and your app's category is Kids, by clicking OK, your content rating configuration will be successfully submitted.
  - If you select Yes but your app's category is not Kids, you need to change its category to Kids. You can click the link in the prompt to go to the App information page and change the category.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/lBjs_KAbTp-j0MWQsnxCig/en-us_image_0000001468192938.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=A3132ED1CE8013F9BD9C4DE307B681F2713FD75C4E828D27C8AAEF5537E3AC11)
  - If you select No, by clicking OK directly, your content rating configuration will be successfully submitted.
6. After the rating is submitted, view the age rating result in the Content rating area.
  The age rating questionnaire is subject to changes. When that happens, you will be instructed to fill out the questionnaire again and submit your app for release.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/M9VOcKF2RCK3loyZAPZWeQ/en-us_image_0000001286600326.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=81359ED3C8B535DC57CE759F0A8448009E6F89A2988C8DBDEF216ABA7B80587A)
  You can click **Set** in the **Content rating** area to fill out the new questionnaire.
  If you want to update your app, and the new version contains content that is no longer in accordance with the answers that you provide earlier in the age rating questionnaire, you need to fill out the questionnaire again in AppGallery Connect by clicking **Set** to update the answers. Otherwise, your earlier answers will be applied to your new app version.

If you have any other questions, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=9069).

#### Configuring Privacy Permissions

If your package needs to obtain sensitive privacy permissions or restricted permissions from users, configure relevant information in the **Privacy description** area. Otherwise, go to the next step. The reason for using a permission cannot exceed 500 characters.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/5ibmfZBrTH2ilRzEEdsMdw/en-us_image_0000002464813429.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADDAD74699B60F23F1114C353292B5B359F09425F3BAA3414C2023B90BA9A20D)

- If your package needs to obtain sensitive privacy permissions from users, you must describe the reason for each permission. There is no need to upload a usage scenario video.
  Enter the reason for using each permission by referring to [Specifications and Suggestions for the reason Field](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions#specifications-and-suggestions-for-the-reason-field). If the reason you set for the **reason** field is automatically displayed here, you do not need to enter the reason again.
- If your package needs to obtain restricted permissions from users, you must describe the reason for each permission. In addition, upload a usage scenario video for each permission.
  - Upload a video in .mov, .mp4, .MOV, or .MP4 format (H.264 encoding), with a maximum size of 500 MB.
  - Enter the reason for using each permission by referring to Specifications and Suggestions for the reason Field. If the reason you set for the reason field is automatically displayed here, you do not need to enter the reason again.
  If your package requires restricted permissions, ensure that you have requested these permissions successfully before creating a release profile. Otherwise, your atomic service will be rejected. If you have not requested these permissions, request them and [a release profile](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-add-releaseprofile-0000001914714796), and upload your package again.

#### Configuring a Privacy Statement

In the

Privacy statement

area, provide relevant URLs.

- Privacy policy URL: Users can access this website to understand how your atomic service processes sensitive user data and device data.
- Data subject right URL: Users can access this website to exercise their rights, for example, deleting, modifying, and exporting their personal data.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/ZNbEfKK9TsyOMT4w-2avNA/en-us_image_0000002464602877.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BB4E0719904C157E84BF40F78C0AC9A1829984D67D98BC7F5B08ED950DF3A0F)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/iA0adE2ARdql7SIUvLbjlQ/en-us_image_0000002464567865.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=A610BE49C6E29BF8533D0D5232E3457F4465124B7689FD70AECE7C62CBC21BD5)

#### Configuring AI Function Declaration

According to laws and regulations, when an app is released or submitted for review, the app service provider must specify whether the app provides the generative AI service. For details, please refer to [FAQs About Labeling Content Generated by Artificial Intelligence](https://developer.huawei.com/consumer/en/doc/app/50111-10).

- If the package does not contain AI-generated content, select Not involved for Generative AI service.
- If the package contains AI-generated content, select Involved for Generative AI service. Then select the generative AI service type, and proceed to Category tags and qualifications > Add tag to upload AI content identification materials or relevant qualification documents.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/NWBSsrhWRGSTXzCgWuXScw/en-us_image_0000002514700874.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DF67977017D3C334FF7E6865260FA99F1C01B1506D2590C99E316644ED46269)

#### (Optional) Setting Copyright Information

For some existing atomic services that do not support independent qualification reviews, you are required to upload the necessary qualification documents for releasing the atomic services in the **Copyright information** area. If you have submitted the qualification documents through the **Category tags and qualifications** menu, skip this step.

- App copyright certificates or agency certificates are optional. Upload JPG, PNG, or BMP files. By default, five image upload boxes are displayed. To add more images, click the plus sign (+) in the dotted box. You can add up to 10 images, each not exceeding 15 MB.

If the number of copyright proof images exceeds the maximum, you are advised to combine the images before uploading them.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/WS8RJ96JTJS_i1sTP3lcKA/en-us_image_0000002202525066.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C1D685E1E0483D5430CD2AB0DF7C95DAD84BA8A5B8C30F1A06B9DE999EE69E8)

#### Configuring the Review Information

In the

For reviewer

area, enter remarks that you need to leave to Huawei reviewers. The information will be displayed only to reviewers.

- The remarks can be any additional information that may help with the review, including special configurations required during testing.
- If authentication is required during the review of functions such as sign-in, information query, and payment, provide a test account for Huawei reviewers to test these functions.
- If your atomic service needs to interact with devices, you also need to submit your testing records. You may upload up to five files in DOCX format (no larger than 15 MB each) or MP4 format, with a total maximum size of 500 MB for all files. Submitting files that record your own testing process will make your atomic service more likely to be approved.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/W7qHH0EUSDOe8a3X1zRGwA/en-us_image_0000002290893889.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=FBB779AD2FF06AF393F1A31B81E629A48D966DB2A47061512FBA79AD3C48FE71)

#### Scheduling Your Atomic Service Release

You can release the atomic service either immediately after it is approved or at a specified time.

The specified time is set in your local time, which will then be automatically converted into the UTC time before being displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/D_ltJbwfSs-k5MRpCWkjAg/en-us_image_0000001917405338.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=70CEEA97932EBCC559A2B0CF2EF8740FFF265C6089398713FCEC21559CE2C211)

#### Submitting for Review

1. Click Submit in the upper right corner. In the displayed dialog box, confirm the version number, and click OK.
2. After the atomic service is submitted, you can view its status in Status on the Version information page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/eG53kGNlTYWJxDlhJHrQbw/en-us_image_0000002431356188.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=006EE81090F2F9B71CB25D82D150B9FABAE12503BA8C8535BE73D7FDD0A68847)

#### Manually Releasing an Atomic Service

If you have set a specific release time for an approved atomic service, you can manually release it at any time before the set release time. To do so, click **Release now** in the upper right corner of the **Version information** page and then click **OK** in the displayed dialog box. Manual release will take effect in a few minutes.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/H9ULeJDiRP-IMDoA1WDQbQ/en-us_image_0000001917405358.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E25AB834929D741AD1B45805B0C5D0D468D357C6D0B0DDB6B6F12B1AFD799E7)

After your atomic service is successfully released, AppGallery Connect will re-sign the atomic service to ensure that the atomic service source is valid and the atomic service can be properly installed. Re-signing does not change the signature of your atomic service or affect subsequent atomic service updates.
