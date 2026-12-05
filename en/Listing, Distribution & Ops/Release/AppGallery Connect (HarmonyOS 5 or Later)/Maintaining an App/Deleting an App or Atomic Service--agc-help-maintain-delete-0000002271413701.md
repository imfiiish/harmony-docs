---
title: "Deleting an App or Atomic Service"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-maintain-delete-0000002271413701
fileName: agc-help-maintain-delete-0000002271413701
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Maintaining an App"
updated: "2026-05-29 08:06:13"
---
# Deleting an App or Atomic Service

If you selected an incorrect app type or device type, or your app has been removed and will never be used, you can delete your app. The operation can be performed under **Development and services** > **Project settings** or under **Distribute** > **Release app**/**Atomic service release** > **App information**. Both entries share the same processing logic. The following uses the latter entry as an example.

#### Before You Start

If your app is under review or pending removal, or has been released, it cannot be deleted.

To delete an app that is under review or to be removed, or has been released, do as follows:

- For an app that has been released, you can submit a removal request and send a review reminder based on the review progress. The app can be deleted after it is removed.
- For an app that is under review, you can request to cancel the review. The app can be deleted after the release request is canceled.
- For an app that is pending removal, you can send a review reminder. The app can be deleted after it is removed.

#### Procedure

- You are advised to back up important data such as the materials, branding schemes, and packages of the app to be deleted. After this app is deleted, such files cannot be restored.
- Ensure that you will not need to use any development, distribution, and operations services related to the app. After this app is deleted, all these services will be disabled.
- The Delete app button is not displayed by default for HarmonyOS apps or atomic services that support smart watches. If you need to delete an app, contact Huawei operations personnel. After receiving your request, we will arrange a support specialist for you within 1 to 3 working days. Send a request email according the following requirements:
  - Email address: agconnect@huawei.com
  - Email subject: [Deleting smart watch app]-[App ID]-[Developer ID]. For details about how to query information such as the app ID, please refer to Viewing App Basic Information.
  - Email body: Provide the reason for deleting the app.
  After your request is approved, you can go to **Distribute** > **Release app**/**Atomic service release** > **App information** and delete your app.
- After the app is deleted, users will no longer be able to access or download it from AppGallery. To prevent issues such as data loss, limited feedback and communication channels, and decreased trust, you are advised to notify users in advance before deleting the app. Additionally, provide necessary guidance for data backup and migration.

#### HarmonyOS Apps

1. Sign in to AppGallery Connect and click Apps and atomic services.
2. Click the HarmonyOS tab and click the name of the app to be deleted.
3. Go to Release app > App information and click Delete app at the bottom of the page.
  - Apps that are under review or pending removal, or have been released cannot be deleted. Therefore, the Delete app button is not displayed for such apps.
  - Go to App testing > Versions. If a version is under testing, then the app cannot be deleted and can be deleted only after testing is stopped.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/Ba-FIWO3QiK3trXxU5pACA/en-us_image_0000002534056059.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=F47FE545B0E87EB34C5B6C07E7BE7CC5FFDDEC44D70AF9B4AB8D3048970EAA7D)
4. Carefully read the message displayed in the dialog box and perform the next step as needed. If you want to delete the app, click **OK** and proceed with subsequent steps.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/ws5ki9WSS62mmBFW9RPxNw/en-us_image_0000002333440445.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=968CA085052B6FFF7937D5388602E4E2DE415E7097E21117BFF397B6B3523789)
5. Delete the app based on its release status.
  - The app has been officially released before you delete it.
    1. On the New complaint page displayed after you click OK, select the app to be deleted and provide a reason for deleting it. Then click Submit.
      - Type: Retain the default value Delete released HarmonyOS app. (Click Delete app on the App information page to file an appeal, instead of submitting an appeal request directly through the interaction center.)
      - App: Select the app to be deleted from the drop-down list box or enter an app name as the keyword for app filtering.
      - Short description: Briefly describe the scenario where your app needs to be deleted.
      - Detailed description: Give a detailed reason for deleting your app based on the example format.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/O6h8bNZBSRO3y-Xedh3Cag/en-us_image_0000002403066097.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=93AC745CC94A2BB21E373A3D3FD54816211391F0AFE692CE666683B969A179F7)
    2. After you submit a ticket, you can go to the interaction center to view the ticket handling progress. Huawei operations personnel will reply to you after reviewing the ticket.
      - If the ticket is rejected, handle it based on the conclusion in the reply.
      - If the ticket is approved, you can perform step 3 again to delete the app.
  - The app has not been released network-wide before you delete it, and it has no version under testing.
    After you click **OK**, the message "This app has been deleted" will be displayed, indicating that your app has been successfully deleted. Click **OK**. On the app list page displayed, the app is no longer displayed.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/FGOFepy3RUiymwa57ewQZg/en-us_image_0000002386583581.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B197185D5B6E995B1CE6F8E865A7D9C34436C9CC30A9E6DF8C0526666CDD764)

#### Atomic Services

1. Sign in to AppGallery Connect and click the One-stop platform for atomic services card below Getting started.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/LDwdb2v5SR6hqG5t85XD5A/en-us_image_0000002502376020.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=16D3FA04C261CA98CB91DC00B96C8E7169ED2455D527EB84906C11C09D693175)
2. Select the atomic service to be deleted from the drop-down list in the upper left corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/7q7WlVQVRLybc7LBnOVauw/en-us_image_0000002598549411.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B7FCB6469FF4726DC4F13438AAC458F2B60DDB210C3FF514C13D635A50411F9)
3. Go to Atomic service release > App information, and click Delete app at the bottom of the page.
  - Atomic services that are under review or pending removal, or have been released cannot be deleted. Therefore, the Delete app button is not displayed for such atomic services.
  - Go to Atomic service release > Atomic service testing > Versions. If a version is under testing, then the atomic service cannot be deleted and can be deleted only after testing is stopped.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/OOTMt_SvRLOdX6YR_Hj-MA/en-us_image_0000002502376024.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=848AA8CD327794EEF0CC5E8AEDC090032BC1DD1C8E5FF643807E2FF778BD1DA7)
4. Carefully read the message displayed in the dialog box and perform the next step as needed. If you want to delete the app, click **OK**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/-DJs0T8DQWq74OrmHB-IGw/en-us_image_0000002502216180.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C7409C88CCB21C021DA6F096739B032D1F05194776B009FCF689832AC307496)
5. After you click OK, the message "This app has been deleted" will be displayed, indicating that your app has been successfully deleted. Click OK. On the app list page displayed, the atomic service is no longer displayed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/Ef52wXVWQ5GPMTJuE_9uyg/en-us_image_0000002534056063.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=9EC033F53407D72CAF1FFCED205FFB959BE20398E3E3CCAA41C55D69DA087703)
