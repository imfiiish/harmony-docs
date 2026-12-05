---
title: "Creating a HarmonyOS App"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-app-0000002247955506
fileName: agc-help-create-app-0000002247955506
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Apps"
updated: "2026-06-01 04:04:29"
---
# Creating a HarmonyOS App

An app ID is a key element for app development and release as it uniquely identifies an app. To release an app on AppGallery or use services provided by AppGallery Connect, you need to create a HarmonyOS app for your package in AppGallery Connect to generate a unique app ID.

You need to create a HarmonyOS app for each package. To distribute a package to multiple device types, you can select multiple device types when configuring supported devices, without needing to create multiple apps.

#### Before You Start

[Register as a Huawei developer](https://developer.huawei.com/consumer/en/doc/start/registration-and-verification-0000001053628148) and [complete identity verification](https://developer.huawei.com/consumer/en/doc/start/atpopb-0000001062836624).

#### Procedure

**Step 1:** [Create an app ID for your HarmonyOS app.](#section16423184171915)

Before creating an app, generate a unique app ID for it.

**Step 2**: [(Optional) Enable Huawei open capabilities for your HarmonyOS app.](#section1817619495251)

If your HarmonyOS app needs to use open capabilities, enable them in AppGallery Connect.

**Step 3**: [Create a HarmonyOS app to be associated with the app ID.](#section1502161513011)

After the app ID is generated, you need to create an app to be released for the app ID. After this step is complete, the created app will be displayed in the **Apps and atomic services** list.

#### Creating an App ID for a HarmonyOS App

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose App IDs. On the page displayed, click New in the upper right corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/nYuHucpNS4iQ0-tteXdvzg/en-us_image_0000002530111635.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=40B05FF7A95F1871075E8BE0D9D287E5B0C3761BF3EC73B8CDF9C572916C3E95)
3. On the Set basic app information page, set basic app information and click Next.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/7J9oPrI7T7aowy0Dli5q4Q/en-us_image_0000002530115451.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B4F2DCD3E85ECFED58F50640A956963C7E2AF9B48A2540A519425A378D50F17)
  | Parameter | Description |
  | --- | --- |
  | App type | Select **HarmonyOS app**. |
  | App name | App name displayed on the app details page on AppGallery. The app name cannot contain vulgar or sensitive words related to pornography, gambling, and drugs, and cannot be the same as that of any HarmonyOS NEXT app or atomic service released by other developers. If the system displays a message indicating that the name already exists, use another name. If you find any infringement or piracy, file an appeal through the interaction center. For more requirements on app names, please refer to [App Information](https://developer.huawei.com/consumer/en/doc/app/50104-01). |
  | App package name | NOTE: Ensure that the package name is the same as the bundle name set in your DevEco Studio project. A HarmonyOS app package name must comply with the following rules: A package name must be unique.A package name must contain at least three segments, separated by periods (.). Each segment can contain only letters, digits, and underscores (_). Example: **harmony_11.huawei.com**The first segment must start with a letter, and other segments must start with a digit or letter. Each segment must end with a digit or letter. Example: **harmony99.huawei.11_com** Consecutive periods (.) are not allowed, for example, **harmony..huawei.com**. A package name must contain 7 to 128 characters and cannot contain sensitive words. Reserved characters cannot be used as an independent segment. Take **harmony** as an example. The package name cannot be **harmony.huawei.com**, **com.harmony.huawei**, or **com.huawei.harmony**.The reserved characters are as follows: ohohosharmonyharmonyosopenharmonysystem |
  | Level-1 app category | NOTE: This category cannot be changed once set. Select **App** or **Game**. |
4. On the Integrate open capabilities page, select a project for the app and click OK. Then the app ID will be successfully created.
  - To add your app to an existing project, select a project from the drop-down list box.
  - To add your app to a new project, enter a project name in the Project text box.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/ukF9pbGwQOOnZAmXTIW1DQ/en-us_image_0000002532148875.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=DBA9F8D2D53D2586EB573198E3901A201714709299513C658E283CF7B7CD028D)

#### (Optional) Enabling Huawei Open Capabilities for Your HarmonyOS App

Huawei provides many open capabilities for HarmonyOS apps. If your HarmonyOS app needs to use any open capability, you must enable the corresponding capability in AppGallery Connect. If no open capability is needed, click **OK** at the bottom to return to the **App IDs** page.

In the **Open capability** area, select the open capabilities you need and click **Save** in the upper right corner. You can select multiple capabilities. The number of open capabilities with a status change (selected or deselected) cannot exceed 10 at a time.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/4sKDXh5rSsWFUh2lWGCgyg/en-us_image_0000002433201244.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF67B82F35EB4C6A6F2DDB8DD87B64B396D354DB21EDFF868E755C176E386830)

- Open capabilities can be enabled or disabled at the app level or project level. The app-level switch takes effect only for the current app, while the project-level switch takes effect for the entire project.
- The open capability configuration will be written into the profile. Therefore, you are advised to configure the required open capabilities before requesting a profile. If you have changed the open capability configuration after requesting a profile, download the profile again.
- To enable or disable open capabilities after an app is created, go to App IDs and click the app name to go to the App details page.

#### Creating a HarmonyOS App to Be Associated with the App ID

After an app ID is generated, you need to associate an app to be released with the app ID. Then the app can be displayed in the **Apps and atomic services** list.

1. On the App IDs page, find the created app ID and click Release in the Operation column.
  You can also go to **Apps and atomic services** > **HarmonyOS**, click **Release** in the upper right corner of the app list, and create an app to be associated with the app ID.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/b_ojs1i4TrGiPUHQeJZDtg/en-us_image_0000002498515318.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=980302A058EF5030500C062ADEC0CA943FFCDE9DE910F1FAAA3370EBDC3610BD)
2. In the Release HarmonyOS NEXT app or atomic service window, set the app information. Then click OK to access the App information page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/wnEbip6HTXOcMysTXmx_5A/en-us_image_0000002318927813.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA52B094021DAFEA0C6DCE82AF371AE63C09315C4F9FC6DA65CD00A770C6FC57)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/p5cb1aDbQWyVwgSt9idi1w/en-us_image_0000002360621812.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FF133513936740516F1D1DFB7114FC4C0A1F7674AFC8DD9F00C1FD88E87E09C)
  | Parameter | Description |
  | --- | --- |
  | App package name | Package name of the app you created. The value is automatically displayed. |
  | App name | Name of the app you created. The value is automatically displayed and can be modified, but it must meet the following requirements: The app name must not be identical to any HarmonyOS NEXT app that meets the following conditions: it is under the same account, uses the same language, targets the same device type, its release regions include the Chinese mainland, and it is in one of the following states: publicly available, under release review (submitted within the past month), or removed (with approval completed within the past 180 days).The app name must not be identical to any HarmonyOS NEXT app or atomic service under other developers' accounts that meets the following conditions: it uses the same language, its release regions include the Chinese mainland, and it is in one of the following states: publicly available, under release review (submitted within the past month), or removed (with approval completed within the past 180 days). If the system displays a message indicating that the name already exists, use another name. If you find any infringement or piracy, file an appeal through the interaction center. |
  | Supported devices | Select types of devices on which your app will run after being released. When distributing your app to the Chinese mainland:You can select **Mobile phone**, **Tablet**, **PC/2in1**, **Vision**, and **Watch**. The device type **Watch** refers to sports watches and/or smart watches. If you select **Watch**, then **Smart watch** will be selected by default in **Devices supported** on the **App information** page after the app is created, and you can select or switch to **Sports watch** on the **App information** page. For details, please refer to [Configuring Supported Devices](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-devicetype-0000002271592112).Before submitting an app for release, you can still [change the supported device types on the App information page](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-devicetype-0000002271592112), including adding and deleting device types. However, once the app is released, you can only add but cannot delete device types during the update of the app. When distributing your app to countries/regions outside the Chinese mainland:Currently, only apps running on smart watches and sports watches can be distributed to countries/regions outside the Chinese mainland. Therefore, select **Watch**. In this case, **Smart watch** will be selected by default in **Devices supported** on the **App information** page after the app is created, and you can select or switch to **Sports watch** on the **App information** page. For details, please refer to [Configuring Supported Devices](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-devicetype-0000002271592112).Before submitting an app for release, you can still [change the supported device types on the App information page](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-devicetype-0000002271592112), including adding and deleting device types. However, once the app is released, you can only add but cannot delete device types during the update of the app. |
  | Default language | Default language of the app description on the app details page on AppGallery. Select one as needed. This is how your app information will be displayed on AppGallery unless there is a localized version. |
3. Click OK. On the App information page displayed, you can click the Apps and atomic services tab on the top to return to the app list.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/OsXMZuLpSDuEwE15tC7Wrw/en-us_image_0000002596819201.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=109DACC59282B5EDC5C3A9B047C9181E88DF0035081BBC0C9BCCED478F17B5BF)
4. On the app list page, click the HarmonyOS tab and check the app that you have created.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/ssoh_i5pQNiomZrzhZsz_Q/en-us_image_0000002567447564.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8055C3086FE83310EB3BD78A3DB00644EF5DB09ACB95C4F5A7CE500FCB9B64D)
