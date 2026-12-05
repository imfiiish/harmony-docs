---
title: "Creating an Atomic Service"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-atomic-service-0000002247795706
fileName: agc-help-create-atomic-service-0000002247795706
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Apps"
updated: "2026-01-09 06:52:34"
---
# Creating an Atomic Service

An app ID is a key element for app development and release as it uniquely identifies an app. To release an atomic service on AppGallery or use services provided by AppGallery Connect, you need to create an atomic service for your package in AppGallery Connect to generate a unique app ID.

You need to create an atomic service for each package. To distribute a package to multiple device types, you can select multiple device types when configuring supported devices, without needing to create multiple atomic services.

#### Before You Start

[Register as a Huawei developer](https://developer.huawei.com/consumer/en/doc/start/registration-and-verification-0000001053628148) and [complete identity verification](https://developer.huawei.com/consumer/en/doc/start/atpopb-0000001062836624).

#### Procedure

**Step 1:** [Create an app ID for your atomic service.](#section16423184171915)

Before creating an atomic service, generate a unique app ID for it.

**Step 2**: [(Optional) Enable Huawei open capabilities for your atomic service.](#section1817619495251)

If your atomic service needs to use open capabilities, enable them in AppGallery Connect.

**Step 3**: [Create an atomic service to be associated with the app ID.](#section1502161513011)

After an app ID is generated, you need to create an atomic service to be associated with the app ID. The created atomic service will be displayed in the **Apps and atomic services** list only after this step is complete.

#### Creating an App ID for an Atomic Service

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose App IDs. On the page displayed, click New in the upper right corner.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260109145234.50233420114577673953848724809255:50001231000000:2800:9C92113D612F36D9563A29887AEAB250BB0D763FAD946DF43020DE1D57658792.png)
3. On the Set basic app information page, set basic atomic service information and click Next.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260109145234.48564901381149606280383048733369:50001231000000:2800:60B731D6982D20BB07712C18BAFF16C92309D3B7E80AE2ACDF2494DE3BA4B567.png)
  | Parameter | Description |
  | --- | --- |
  | App type | Select **Atomic service**. |
  | App name | Name of an atomic service displayed on the details page on AppGallery. The atomic service name cannot contain vulgar or sensitive words related to pornography, gambling, and drugs, and cannot be the same as that of any HarmonyOS NEXT app or atomic service released by other developers. If the system displays a message indicating that the name already exists, use another name. If you find any infringement or piracy, file an appeal through the interaction center. For more requirements on atomic service names, please refer to [Atomic Service Information](https://developer.huawei.com/consumer/en/doc/app/50129-01). |
  | Level-1 app category | NOTE: This category cannot be changed once set. For an atomic service, only **App** can be selected, as atomic services do not support games currently. |
4. On the Integrate open capabilities page, select a project for the atomic service and click OK. Then the app ID will be successfully created.
  - To add your atomic service to an existing project, select a project from the drop-down list box.
  - To add your atomic service to a new project, enter a project name in the Project text box.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260109145234.16267500450393418256277926533663:50001231000000:2800:62BEE3613859D65A37C11697F08CF8AF97684486CBDEDF83965AC9F5BC4B5EDA.png)

#### (Optional) Enabling Huawei Open Capabilities for Your Atomic Service

Huawei provides many open capabilities for atomic services. If your atomic service needs to use any open capability, you must enable the corresponding capability in AppGallery Connect. If no open capability is needed, click **OK** at the bottom to return to the **App IDs** page.

In the **Open capability** area, select the open capabilities you need and click **Save** in the upper right corner. You can select multiple capabilities. The number of open capabilities with a status change (selected or deselected) cannot exceed 10 at a time.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260109145234.75395891935678750250863684681649:50001231000000:2800:3EF7E7C41AE886E808355400B7023125BDAEEE22D38977F9149ADFC2BE5D7509.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260109145234.59867221135729248175774240595744:50001231000000:2800:7A534CB564F7DA3AC2B7C6454CE68275869DD53D1ED459F8B9C4077C234429EE.png)

- Open capabilities can be enabled or disabled at the app level or project level. The app-level switch takes effect only for the current atomic service, while the project-level switch takes effect for the entire project.
- The open capability configuration will be written into the profile. Therefore, you are advised to configure the required open capabilities before requesting a profile. If you have changed the open capability configuration after requesting a profile, download a new profile.
- After an atomic service is created, if you need to enable or disable open capabilities, go to App IDs and click the atomic service name to go to the App details page.

#### Creating an Atomic Service to Be Associated with the App ID

After an app ID is generated, you need to associate an atomic service to be released with the app ID. Then the atomic service can be displayed in the **Apps and atomic services** list.

1. On the App IDs page, find the created app ID and click Release in the Operation column.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260109145234.84041869294111783485424602748195:50001231000000:2800:C75316448DF77AC3D693F32A5262DA1CE7820B29E9AA03330C42035A191399EA.png)
  You can also go to **Apps and atomic services** > **HarmonyOS**, click **Release** in the upper right corner of the app list, and create an atomic service to be associated with the app ID.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260109145234.69815582270335713369783373057414:50001231000000:2800:7E81C34A9E45875F363ADC8210124EC46C1A34FCEA051276E9B8729EB9FD54BD.png)
2. In the Release HarmonyOS NEXT app or atomic service window, set the atomic service information.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260109145234.96857584875900621567666299820421:50001231000000:2800:2FAE4E7EA87590F46CA86688EAC934AF9BC6E4D253B1B6158F5EAE2D5555D52C.png)
  | Parameter | Description |
  | --- | --- |
  | App package name | Package name of the atomic service you created. The value is automatically displayed. |
  | App name | Name of the atomic service you created. The value is automatically displayed and can be modified, but it must meet the following requirements: The name must not be identical to any atomic service (API version 10 or later) that meets the following conditions: it is under the same account, uses the same language, targets the same device type, and is in one of the following states: publicly available, under release review (submitted within the past month), or removed (with approval completed within the past 180 days).The name must not be identical to any HarmonyOS NEXT app or atomic service under other developers' accounts that meets the following conditions: it uses the same language and is in one of the following states: publicly available, under release review (submitted within the past month), or removed (with approval completed within the past 180 days). If the system displays a message indicating that the name already exists, use another name. If you find any infringement or piracy, file an appeal through the interaction center. |
  | Supported devices | Select types of devices where your atomic service can run. The default value is **Mobile phone**. NOTE: The device type **Watch** refers to sports watches and/or smart watches. If you select **Watch**, then **Smart watch** will be selected by default in **Devices supported** on the **App information** page after the atomic service is created, and you can select or switch to **Sports watch** on the **App information** page. For details, please refer to [Configuring Supported Devices](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-devicetype-0000002293811138).Select the supported device types based on the device types declared in your package (that is, the enumerated values of [deviceTypes](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#devicetypes) in the **module.json5** configuration file). Ensure that the device types declared in your package cover all the supported device types selected in AppGallery Connect. Before submitting an atomic service for release, you can still [change the supported device types on the App information page](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-devicetype-0000002293811138), including adding and deleting device types. However, once the atomic service is released, you can only add but cannot delete device types during the update of the atomic service. |
  | Default language | Default language of the atomic service description on the details page on AppGallery. Select one as needed. This is how your atomic service information will be displayed on AppGallery unless there is a localized version. |
3. Click OK. On the App information page displayed, you can view basic information such as the package name and app ID of the atomic service.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260109145234.61866102338634907673629524777971:50001231000000:2800:312FDFAD13EC25EBE9B134AA4C820A2D32D80DAE1F1ACCCBC73BD5191BE16F41.png)
  After an atomic service is created, AppGallery Connect will automatically generate a package name in the format of **com.atomicservice.*[App ID]**. The package name cannot be manually changed.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260109145234.52040994549867247108180945104459:50001231000000:2800:7AC6166A527FB6C105902FA1ABB1C9585D2FA10EFA7B1CF9BE09C24214E44AF5.png)
4. According to laws and regulations, the content of your atomic service determines whether you need to submit qualification files. You are advised to submit the qualification files to Huawei operations personnel for review as soon as possible after the atomic service is created. Non-standard qualification files will affect the release progress. For details, please refer to Configuring an Atomic Service Category, Tags, and Qualifications.
