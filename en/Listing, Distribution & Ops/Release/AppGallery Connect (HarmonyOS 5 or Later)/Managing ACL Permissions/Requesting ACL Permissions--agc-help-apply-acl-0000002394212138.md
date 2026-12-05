---
title: "Requesting ACL Permissions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-apply-acl-0000002394212138
fileName: agc-help-apply-acl-0000002394212138
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing ACL Permissions"
updated: "2026-07-27 03:14:13"
---
# Requesting ACL Permissions

If your app or atomic service needs to use ACL permissions, request in AppGallery Connect, which will review whether the permissions can be used based on the use cases of your app or atomic service.

#### Before You Start

- Note that ACL permissions can be used only in special scenarios and to implement specific functions. Before requesting ACL permissions, refer to Restricted Permissions to ensure that your app or atomic service meets the scenario and function requirements for ACL permissions.
- Currently, for regions outside the Chinese mainland, ACL permissions can be requested only in Asia Pacific and Europe.

#### Requesting ACL Permissions

1. Sign in to AppGallery Connect and click Development and services.
2. Find your project in the project list and click the desired app or atomic service.
3. On the Project settings page, click the ACL permissions tab and request ACL permissions for the app or atomic service.
  - If the ACL permissions tab is not displayed, create a new HarmonyOS app or atomic service.
  - Before requesting ACL permissions, ensure that the selected project and app or atomic service are correct. If incorrect, switch to the correct one using the project/app drop-down list in the upper left corner of the page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/nn2lCKRxQuCZ5giK4DB0iA/en-us_image_0000002598596423.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=558985FD254D8C3613DD41E79E36804C64F56C7CEF2738261F4AFA3E35FE3B18)
4. In the **Permissions not obtained** window, read the information, select I have read the above notes, select the desired permissions, and click Request.
  You can select up to 30 permissions at a time. If you request multiple permissions at a time, the review results will be returned only after all permissions have been reviewed. A new request can only be submitted after the previous one has been reviewed.
  - The ACL permissions available for selection vary depending on the app type and developer type. The actual UI prevails.
  - When selecting permissions, check the prerequisites for each permission to ensure that the app or atomic service meets the use case and functional requirements for requesting the permission.
  - When selecting permissions, pay attention to the device types supported by each permission. Ensure that the device types declared in the package do not exceed the device types supported by the requested permissions. Otherwise, the app or atomic service installation will fail.
  - If the restricted permissions used in your app or atomic service exceed the scope you requested, or the functions and scenarios that use the permissions are beyond the scope specified when you requested the permissions, debugging and release of your app or atomic service will be affected.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/MsGwfY7eQyqDyOxF5tRX1g/en-us_image_0000002504158469.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=182399679108C5929B12BE809A713ADE5BFC80A2409ABA74849973C4D3F73F1B)

1. In the New request window, enter the request information and click Submit. The UI for submitting a request varies depending on the ACL permission.
  - Some ACL permissions require a request reason and an attachment. The following uses ohos.permission.HOOK_KEY_EVENT as an example:
    - Request reason: Mandatory. The value contains a maximum of 256 characters. Some permissions require request reasons to be entered according to the template or meet specific requirements. Enter the reasons according to the instructions.
    - Attachment: Optional. Only one attachment can be uploaded. The size cannot exceed 500 MB. An attachment can be a Word file, Excel file, image, video, or compressed package.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/rqFM_-CXQ0KdB19paAd4RQ/en-us_image_0000002641521162.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=A310271410EA6A949BB3FC3B462286B9F164B979695C1D470D3D8844BDD2E1F4)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/O95gqnCSTfuYKI7GEOgDUw/en-us_image_0000002641681254.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=09D1F08CC1441654F91E798C273BCF772251A09ECA148CF48A4C58938D3D9B1C)
  - Some ACL permissions require a scenario description and an attachment. The following uses ohos.permission.WRITE_CONTACTS as an example:
    - Usage scenario: Mandatory. Select a permission usage scenario.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/ZmZ--oE6SSK_dXKEouPJLg/en-us_image_0000002671723753.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=8AB66DDC11E01E4BFC1A910F2F1F81EA7721159DAEE6FB02E4CAE412A1BE43E1)
      If no usage scenario is appropriate, select **Other scenario** and provide a description in the **Request reason** field.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/ec8NtGf-SP6o-Z_LdW8QSw/en-us_image_0000002671844245.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=D77EBC346A9CCF2612D826831AE2B7373A9C186FF57CC9AAC1D960BEFFF3CA15)
    - Attachment: Optional. Only one attachment can be uploaded. The size cannot exceed 500 MB. An attachment can be a Word file, Excel file, image, video, or compressed package.
2. After the preceding operations, a dialog box is displayed, asking you whether to create a trial debug profile to use these permissions in advance.
  If this dialog box is not displayed, check whether the account role has the [permission to access debug certificates](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-manageaccount-0000002306610129#EN-US_TOPIC_0000002306610129__li626645853313).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/UTkEzSNTR9OtWUDxAJ0XOQ/en-us_image_0000002471319256.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC258C2EB64ECC1C0B691B2421241C14617B01348A5C6ACB890AE7DE6D95773A)
  - If you need to create a trial debug profile, click the Profiles link to open the profile creation window. For details, please refer to (Optional) Creating a Trial Debug Profile.
  - If you do not need to create a trial debug profile, click Close. Then the interaction center page will be displayed, where you can view a message indicating that your request has been submitted.
    This is the only entrance for you to create a trial debug profile. Once you close the dialog box, you can use the ACL permission only after the permission request is approved. Therefore, exercise caution when closing this dialog box.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/jVGN96shRXOJi-fqot6q5A/en-us_image_0000002506138909.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=763BB59CE90E72285167DB2B671E7AD0781AD6DEABF4A97662617B5E2CBB8055)
3. The ACL permission request will be processed within the specified review period. For details about the review period of each permission, please refer to Restricted Permissions. The review result will be sent to you via the interaction center and email. Please wait patiently.
  After the request is approved, you can go to the **ACL permissions** tab page and view the obtained permissions in the **Obtained permissions** area. **When you [create a profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-profile-0000002270709473) for your app or atomic service, all obtained permissions will be written into the profile to prevent the app or atomic service from being rejected due to missing configurations during packaging and release. Writing all permissions into the profile does not affect the subsequent package upload and release process.**
  - If only some of the requested permissions are approved, the approved permissions are also displayed in the Obtained permissions area.
  - ACL permissions need to be added to the profile. Therefore, you are advised to request ACL permissions before creating a profile. If the ACL permissions change after the profile is created, create a profile again.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/Wgp1mK8jTdGS19NuEBfCfQ/en-us_image_0000002598850621.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD3F4CDBE5BB67DBEE5013FD9AC30893D3FF03AC426901BDBBAECD99555F784C)

#### (Optional) Creating a Trial Debug Profile

During the ACL permission request review, you can create a trial debug profile to try these permissions in advance. A trial debug profile is effective for five days. You can create a maximum of five trial debug profiles for an app or atomic service.

You must submit an ACL permission request before creating a trial debug profile.

The procedure is as follows:

1. In the dialog box displayed after you submit an ACL permission request, click the Profiles link.
  If this dialog box is not displayed, check whether the account role has the [permission to access debug certificates](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-manageaccount-0000002306610129#EN-US_TOPIC_0000002306610129__li626645853313).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/plX6HKj1SsGBDyr3UdrEhA/en-us_image_0000002471179492.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD72905BFD74602F12B1CA72D14509E1BE69826FC64110F761A403208E999C23)
  After you submit an ACL permission request, if the number of trial debug profiles for the current app or atomic service has reached the upper limit, you can go to the **Certificates, app IDs, and profiles** > **Profiles** page to delete some. Then you can create a new trial debug profile when submitting an ACL permission request next time.
2. In the Add trial debug profile window, configure the profile information.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/6AcA4YWnS0yxAoGfkMegLw/en-us_image_0000002598841299.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CEC395E37D0A1950609AAD45C4B56C423E4F6D45C770A9CC092AFB448166A94)
  | Parameter | Description |
  | --- | --- |
  | App name | The name of the app or atomic service for which you have requested ACL permissions is automatically filled in and cannot be changed. |
  | Package | The value is automatically filled in and cannot be changed. |
  | Profile name | Enter no more than 100 characters. |
  | Type | Select **Trial debug**. |
  | Certificate | Click **Select** and select a [debug certificate](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-cert-0000002283256797). CAUTION: Only a debug certificate can be selected. |
  | Device | Click **Select** and select one or more [debugging devices](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-add-device-0000002283189937). You can select up to 100 devices. Deleted devices cannot be selected. |
  | Permissions to request | All ACL permissions that are being requested and have been obtained will be written into the trial debug profile. Click **View** to view the permission details. |
3. After confirming that the profile information is correct, click Add in the upper right corner. The trial debug profile is successfully created. Click Download to save the generated profile to the local device for subsequent signing.
  A profile becomes effective once it is successfully created. If the profile becomes ineffective, it will no longer be available. In this case, you need to create a new profile.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/3-38f-LuQkiSjeZWsa1sZA/en-us_image_0000002506266973.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=2AFB15C9886A1CF9DBEFDE7371D2B7E3B265EBDEBE465204E6D01F395C2CE259)
4. (Optional) Change the debugging devices bound to a trial debug profile in Effective state. To do so, click Edit device and select the desired debugging devices.
  - After the debugging devices are changed, a new trial debug profile will be generated. Download the new profile after its status changes to Effective.
  - If you want to add a new debugging device, follow the instructions in Registering a Device to add the device to the device list in AppGallery Connect. Then click Edit device, select the new device, and download the trial debug profile again.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/P_bnCJ7aTluBUCpJq_yaTQ/en-us_image_0000002512570464.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=280F4D005E6C91A6EE0C0E260FA6AE3FA9BF4ECCA05E52C9389A90A0670685D9)
