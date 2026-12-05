---
title: "Creating an Android App"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-createapk-0000001912873100
fileName: agc-help-createapk-0000001912873100
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Creating Your Project and App > Creating an App"
updated: "2025-11-06 01:46:50"
---
# Creating an Android App

If you want to release your app on AppGallery or use services provided by AppGallery Connect, create an app in AppGallery Connect.

You can directly create an Android app or add an Android app to a project.

- If you simply need to release your app and carry out operations activities for it in AppGallery Connect, you can directly create an app without adding it to any project.
- If you need to use Huawei services, such as Account Kit, IAP, and Auth Service, you need to select a project for your app.

#### Before You Start

[Register as a Huawei developer](https://developer.huawei.com/consumer/en/doc/start/registration-and-verification-0000001053628148) and [pass identity verification](https://developer.huawei.com/consumer/en/doc/start/atpopb-0000001062836624).

#### Creating an App Directly

1. Sign in to AppGallery Connect and click Apps and atomic services.
2. Click the **Android** tab and click Release on the right of the app list.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094649.69533567221086795923848983549310:50001231000000:2800:10DC8AAEDFCD668F303708940C200C06A4E8D2BAD8AD4892AC0352A036B8CCBF.png)
3. Fill in the app information and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094649.64385169630341696489839717866465:50001231000000:2800:D6C73F9856465B8919657851D4CB95F64699F99CCA91E95B9DB99CBADF933D53.png)
  If the system displays the message "The number of apps created by your team has reached the upper limit. Please remove some and try again.", you can [delete some unwanted apps](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-deleteapp-0000001146716617) and try again. If you have any questions, please email our customer service via **agconnect@huawei.com**.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094649.02368722275312185535115233446146:50001231000000:2800:1F8383CBB5D73445A11050DADE79536E36EF039EA2D9E1FF0CC0B2C070F49517.png)
  | Parameter | Description |
  | --- | --- |
  | Package type | Select **APK (Android app)**. |
  | Device | Select a device type as needed. Currently, only **Mobile phone**, **Watch**, **Vision**, and **Telematics** are supported. NOTE: **Mobile phone** includes both mobile phones and tablets.If you need to test your app that runs on HUAWEI Vision, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/), and then you will be provided with a remote test environment. |
  | App name | App name displayed on the app details page on AppGallery. After an app is created, the app name can be changed in the app information. NOTE: The app name cannot contain vulgar or sensitive words related to pornography, gambling, and drugs. In addition, it must be the same as that in the app package. For details, please refer to [App Information](https://developer.huawei.com/consumer/en/doc/app/50104-01).If you have created an app on HUAWEI Developers and want to transfer it to AppGallery Connect, enter the app name and select it from the drop-down list box. Other parameters will also be automatically displayed. An app created in this way has the same app ID as that of the original, which means you have transferred the app. |
  | App category | Select **App** or **Game**. NOTE: This app category cannot be changed once set. |
  | Default language | Default language of the app description on the app details page on AppGallery. By default, **Simplified Chinese** is used for apps of developers in the Chinese mainland. Select one as needed. |
  | Add to project | If this parameter is selected, the **Project** drop-down list box will be displayed.If you want to add your app to an existing project, select the required project from the drop-down list box.If you want to add your app to a project not listed in the drop-down list box, enter a project name to create it. By default, the project has a name same as that of the app. If this parameter is not selected, the created app does not belong to any project and cannot use specific Huawei services including Account Kit, IAP, and Auth Service. For details about the concepts "project" and "app", please refer to [About Projects and Apps](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-projectintro-0000001146614683). |
4. Go back to the app list, click the Android tab, and check the app that you have created. Click the app name to go to the details page. If you have multiple apps with the same name, you can filter them by device type.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094649.10681379993061114511470442648024:50001231000000:2800:40B52D358DA82FDB69F9026AB14464D3EE239AED2323C125CDEB4D6E4E68E02B.png)

#### Adding an App to a Project

1. Sign in to AppGallery Connect and click Development and services.
2. Find and click your project.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094649.37997792931377597554051501721664:50001231000000:2800:25A68794DF22064808D3EDD3B3CC4F08ABC7E0251C9E98DEB8D5EC243B1604D3.png)
3. If there is no app in the project, click Add app under Project settings > General information.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094649.28920155042769019745081025866871:50001231000000:2800:10BC4F82E3DD56DEFC15470B3A98A8592A442F587736EF7A26D41A71A2A0EE5A.png)
  If an app exists in the project, expand the app list on the top and click **Add app**.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094649.32830901346544072565918383860592:50001231000000:2800:0383B5754F005666A9041F6581E70845AC6F72A0C311124D223718534B110AF8.png)
4. Set parameters on the displayed page and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094649.11968919727856644983505544194630:50001231000000:2800:D7975F0A03C1360CEA55D421C8764B4C156E7ACAA9ECBBA95A1157F7C2B07B3C.png)
  If a message is displayed indicating that the package name already exists, check whether you have created an app with the same package name. If so, enter another package name. If not, contact [Huawei technical support](https://developer.huawei.com/consumer/en/support/feedback/#/add/89?level2=101594901521145579) if necessary.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251106094650.81019886524544602863065273518796:50001231000000:2800:9B1BA973EFFD8EAB34CC3479BE5B1F75FE9BDB50A79A4149ECDFEC79F1EA92E5.png)
  | Parameter | Description |
  | --- | --- |
  | Platform | Select **Android**. |
  | Device | Select a device type as needed. Currently, only **Mobile phone**, **Watch**, **Vision**, and **Telematics** are supported. NOTE: **Mobile phone** includes both mobile phones and tablets.If you need to test your app that runs on HUAWEI Vision, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/), and then you will be provided with a remote test environment. |
  | App name | App name displayed on the app details page on AppGallery. To create an app, enter an app name. After the app is created, an app ID is generated for the app. You can change the app name on the **App information** page. To add an app that has been created under **Apps and atomic services**, select that app from the **App name** drop-down list box. Then, other parameters of the app will be automatically associated. NOTE: The app name cannot contain vulgar or sensitive words related to pornography, gambling, and drugs. In addition, it must be the same as that in the app package. For details, please refer to [App Information](https://developer.huawei.com/consumer/en/doc/app/50104-01). |
  | Package name | Package name, which uniquely identifies your app in AppGallery Connect. The value must contain 4 to 64 characters. CAUTION: Ensure that the package name is the same as that set in your project. |
  | App category | Select **App** or **Game**. NOTE: This app category cannot be changed once set. |
  | Default language | Default language of the app description on the app details page on AppGallery. By default, **Simplified Chinese** is used for apps of developers in the Chinese mainland. Select one as needed. |
