---
title: "Dynamically Managing App Icons Through AppGallery Connect"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appgallery-appinfo-manage
fileName: appgallery-appinfo-manage
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > Icon Management Service"
updated: "2026-12-02 11:48:27"
---
# Dynamically Managing App Icons Through AppGallery Connect

With the icon management service, you can use AppGallery Connect to dynamically manage personalized app icons and implement icon switching on the app side without requiring an app version update.

#### Requesting the Service

Before using the icon management service, send an email to Huawei operations personnel in the following format to request the service permission. The review takes 1 to 3 working days. You will receive the result via email and in the [interaction center](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-interaction-center-0000002276985946).

- Ensure that the app for which you want to enable the icon management service has been officially released. Otherwise, the service will fail to be enabled.
- For details about how to query the app information and developer account information, please refer to [Viewing App Information](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-view-app-info-0000002282674569).

**Email address**: agconnect@huawei.com

**Email title**: Request to enable HarmonyOS app icon management for app name

**Email content**:

Developer account ID: ********

App name: *******

App ID: *******

App package name: ********

App status: ********

#### Configuring App Icons Through AppGallery Connect

Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/), click **Apps and atomic services**, select your HarmonyOS app that has enabled the icon management service, and go to **Distribution** > **Services** > **Icons**. On the displayed page, you can manage personalized icons of the HarmonyOS app.

- Only officially released HarmonyOS apps support management of personalized icons.
- Before creating a personalized icon, prepare the icon file to be uploaded. The icon file must meet the [AppGallery Review Guidelines](https://developer.huawei.com/consumer/en/doc/app/50104).

#### Creating an Icon

1. On the **Icons** page, click **New icon**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/XT_FBx1FQZmXzESDLbWDQw/en-us_image_0000002828550199.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7C3702F6FF5E9AC4367523C2B750CE1FE9F2481C7D3C18165616B813DB81F16)
2. On the displayed page, enter an icon ID and icon name, select a device type, upload an icon file, and click **Save** or **Submit** to save the icon as a draft or submit the icon for review.

- Newly created icons can be used by your app only after being approved by AppGallery.
- The icon review takes 1 to 3 working days. The review status and comments will be displayed on the icon information page, without other notifications.

#### Editing and Updating an Icon

1. On the **Icons** page, select a draft or rejected icon and click **Edit**. Alternatively, select an approved icon and click **Update**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/Cxd_GuvJTtGGFZSCD87sAQ/en-us_image_0000002828670129.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=080462875285F30CB77F1F8E4405E964278D3E619538C24D673B767456561F9F)
2. On the displayed page, enter an icon ID and icon name, select a device type, upload an icon file, and click **Save** or **Submit** to save the icon as a draft or submit the icon for review.

- Draft and rejected icons can be edited, but icons under review cannot. However, you can click **Cancel** to withdraw an icon from review, changing its status to draft.
- Approved icons can be updated; however, only the icon name and file can be modified. The icon ID and device type remain fixed. Updates to icons must also be approved before they take effect.

#### Deleting an Icon

1. On the **Icons** page, select an icon, click **Delete**, and click **OK** in the displayed dialog box.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/w22LDci4TTSucEEPwZPJDg/en-us_image_0000002800270238.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=89E740B82D0C5EFB3B9F292692BF2AF43F1AFA5AEC1515F9558D641BF595E66E)

- Deleting an icon does not need to be approved. Deleted icons cannot be restored. Exercise caution when performing this operation.
- If an icon is currently shown on the user's device home screen, deleting it will not automatically revert to the previous icon. The client must trigger an icon switch.
