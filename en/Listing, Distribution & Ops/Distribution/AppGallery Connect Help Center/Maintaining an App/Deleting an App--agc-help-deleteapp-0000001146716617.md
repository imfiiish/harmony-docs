---
title: "Deleting an App"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-deleteapp-0000001146716617
fileName: agc-help-deleteapp-0000001146716617
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Maintaining an App"
updated: "2026-05-29 08:10:12"
---
# Deleting an App

If you selected an incorrect app type or device type, or your app has been removed and will never be used, you can delete your app. The operation can be performed under **Development and services** > **Project settings** or under **Distribute** > **Release app**/**Atomic service release** > **App information**. Both entries share the same processing logic. The following uses the latter entry as an example.

#### Before You Start

If your app is under review or to be removed, or has been released, it cannot be deleted.

To delete an app that is under review or to be removed, or has been released, do as follows:

- For an app that has been released, you can submit a removal request and send a review reminder based on the review progress. The app can be deleted after it is removed.
- For an app that is under review, you can request to cancel the review. The app can be deleted after the release request is canceled.
- For an app that is to be removed, you can send a review reminder. The app can be deleted after it is removed.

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
  Apps that are under review or pending removal, or have been released cannot be deleted. Therefore, the **Delete app** button is not displayed for such apps.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/U4sSCDWhT2-aQm7xn7kWPQ/en-us_image_0000002352770694.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=3CA741B19E767BB5D9A1E35B0F4DDC182C08A65F344C074FBD1348D8F18907B3)
4. Carefully read the message displayed in the dialog box and perform the next step as needed. If you want to delete the app, click **OK** and proceed with subsequent steps.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/46l9-OxpQXuO4oZ0gavQNg/en-us_image_0000002386745069.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=00AED796FA31125CF6A42C6CF0374E9EDFBE3CECD47C3ED67CDB5C4354A44221)
5. Delete the app based on its release status.
  - The app has been officially released before you delete it.
    1. On the New complaint page displayed after you click OK, select the app to be deleted and provide a reason for deleting it. Then click Submit.
      - Type: Retain the default value Delete released HarmonyOS app. (Click Delete app on the App information page to file an appeal, instead of submitting an appeal request directly through the interaction center.)
      - App: Select the app to be deleted from the drop-down list box or enter an app name as the keyword for app filtering.
      - Short description: Briefly describe the scenario where your app needs to be deleted.
      - Detailed description: Give a detailed reason for deleting your app based on the example format.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/9PB60ensTfCbrX5lAHSnQw/en-us_image_0000002237474077.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=9687DD3A98CB4DD8D34B105369FA3CC8052826D00E36604F867D18D23BB4678A)
    2. After you submit a ticket, you can go to the interaction center to view the ticket handling progress. Huawei operations personnel will reply to you after reviewing the ticket.
      - If the ticket is rejected, handle it based on the conclusion in the reply.
      - If the ticket is approved, you can perform step 3 again to delete the app.
  - The app has not been released network-wide before you delete it, and it has no version under testing.
    After you click **OK**, the message "This app has been deleted" will be displayed, indicating that your app has been successfully deleted. Click **OK**. On the app list page displayed, the app is no longer displayed.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/uTdS1RbuRKiQeaYs3fThWw/en-us_image_0000002352783256.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=65F9DA7983F9ED974E1FDF78516C5932878596BA6EAB977B0F0B188A9BA55759)

#### Atomic Services

1. Sign in to AppGallery Connect and click the One-stop platform for atomic services card below Getting started.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/JZ79mgYWSKuIvNVZrWIplg/en-us_image_0000002502358502.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAEB32153EDEE9C3D3F45D76099A0679D5D7C8651FB1E1D8EEF7D04BEC0922D8)
2. Select the atomic service to be deleted from the drop-down list in the upper left corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/OL-9Jh-nRbmEwdAjt_fa2w/en-us_image_0000002567790778.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=67F2EC752A6F27EBC602D9D099ABA9F275D108084BE3551D8A597C9FECD51689)
3. Go to Atomic service release > App information, and click Delete app at the bottom of the page.
  Atomic services that are under review or pending removal, or have been released cannot be deleted. Therefore, the **Delete app** button is not displayed for such atomic services.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/RdUDreKmTIm9AvGPuDtCKg/en-us_image_0000002352984486.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C3AE02CA3264A7D4529152588C0314D7574ED2833AAEBBF0DCBF46BBD809311)
4. Carefully read the message displayed in the dialog box and perform the next step as needed. If you want to delete the app, click **OK**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/X0mgXoU9Rb6LOFNltoAfHQ/en-us_image_0000002386624761.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=B90AF1CC9700F268F8B532B8A57546C0897E79547C73EF9AEA4647CA2EC898D8)
5. After you click OK, the message "This app has been deleted" will be displayed, indicating that your app has been successfully deleted. Click OK. On the app list page displayed, the atomic service is no longer displayed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/a7QNBZH3So-u3nyhsrlGFw/en-us_image_0000002352984494.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF222CEAEE954C1629F6C10DD47D9977A3F35EC42D922BF8929EFB4E86CEF414)

#### Android Apps/Quick Apps

1. Sign in to AppGallery Connect and click Apps and atomic services.
2. Click the Android tab and click the name of the app to be deleted.
3. Go to Release app > App information and click Delete app at the bottom of the page.
  Apps that are under review or pending removal, or have been released cannot be deleted. Therefore, the **Delete app** button is not displayed for such apps.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/t_Sfb1LLQIu3oXb3xzff1w/en-us_image_0000002386761457.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=5641FCAB786E7675712872A33AA0E976708F27EB7D1BB4BEAF4E1A012494A463)
4. Delete the app based on the type of service enabled for it.
  - No service is enabled for your app.
    1. If a dialog box is displayed, asking you whether to delete the app, click OK.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/A5_I_V8SS-uHFrpx5W8tew/en-us_image_0000002352844822.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB4605CEF4F680A424BD1C8A04293060D31104A3F8B3D62CD3D23CB5087902A6)
    2. If the message shown in the following figure is displayed, the app has been successfully deleted. Click OK. On the app list page displayed, click the Android tab, and you will find that the app is no longer displayed.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/3dfYbYicTu-fE5dh8W9yVw/en-us_image_0000002386864173.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CAC75E2E16DB1131FB3B25E42DAFA66B42488DF4C4CC5E561F7728E8EA9531A)
  - All enabled services will be automatically disabled when you delete your app.
    1. Carefully read the information in the displayed dialog box and click OK.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/aysMknM8SzqeZYqa0cOvLg/en-us_image_0000002353106296.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=53B9469C511C45ADFAB825C4DDD3D1407034DFC1F848D08CB6F84DB2089D210A)
    2. If the message shown in the following figure is displayed, the app has been successfully deleted. Click OK. On the app list page displayed, click the Android tab, and you will find that the app is no longer displayed.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/cvvYWjo1TgOaO2zV-EE0zA/en-us_image_0000002353106720.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0C8D364DB0B51467CF6C136084CC02CA395834E6FFA0E745E0C86F06F0F28FE)
  - Some enabled services will not be automatically disabled when you delete your app.
    1. Carefully read the information in the displayed dialog box and click OK.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/9UBhJm8yQbOqBslngO7LWg/en-us_image_0000002353268724.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=A79B6860322AA384F133B4DDD2A94EFC70AFCB6EDED9B4D613B191ABA7248824)
    2. Click OK if the message shown in the following figure is displayed, indicating that your app cannot be deleted because some services are enabled and cannot be disabled.
      Both the service name and service ID are provided for services that cannot be disabled.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/2_urV_rBRmed8eGNb2eIBg/en-us_image_0000002353111608.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8A09B000516BB991E328A8BBDE3577CAE8385261F3A0AEF113B6022FB19864E)
    3. If your app fails to be deleted, contact us through the interaction center or submit a ticket online. You can delete your app again after relevant services are disabled.
