---
title: "Signing Your App/Service Automatically"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-auto
fileName: ide-signing-auto
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Configuring a Debug Signature"
updated: "2026-12-03 06:50:30"
---
# Signing Your App/Service Automatically

#### Function Description

Automatic signing for HarmonyOS app debugging is categorized into two types: signing for an app associated with a registered app and signing for an app not associated with a registered app.

- Automatic signing for an app associated with a registered app: This feature is available since DevEco Studio 6.0.0 Beta5. It applies to apps bound to an app registered in AppGallery Connect, allowing you to enable open capabilities and add ACL permissions directly in DevEco Studio. The open capabilities and permissions information can be synchronized between AppGallery Connect and DevEco Studio.
- Automatic signing for an app not associated with a registered app: This applies to apps not bound to any app in AppGallery Connect.

[appIdentifier](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/common-problem-of-application#what-is-appidentifier) is the unique identifier of an app, derived from the app ID generated when the app is created in AppGallery Connect. Signing an app not associated with a registered app generates a new **appIdentifier** each time, as the app is not bound to any app in AppGallery Connect. Use automatic signing for an app associated with a registered app if a unique **appIdentifier** is required.

#### Constraints

- Since DevEco Studio 6.1.1 Beta1, automatic signing for an app associated with a registered app is available in all countries and regions. In versions earlier than DevEco Studio 6.1.1 Beta1, automatic signing for an app associated with a registered app is only available in the Chinese mainland.
- To ensure successful automatic signing, verify that your local system time is synchronized with Beijing Time (UTC/GMT+08:00). Otherwise, signing will fail.

#### Signing for HarmonyOS Projects

#### Automatic Signing for an App Associated with a Registered App

1. Connect to a local real device or an emulator, or register a debug device with AppGallery Connect, and start signing.
  - Since version 26.0.0, signing can start after a device is registered with AppGallery Connect.
  - If multiple devices are connected simultaneously, the information of all these devices will be written to the certificate file during automatic signing.
2. Choose File > Project Structure... > Project > Signing Configs and select Associate with registered application. If you have not signed in, click Sign In first.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/gZErGlTDRU-75Yz-5ILfCg/en-us_image_0000002821822539.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D94A4A4ED1F66F8E23D473FCC78C1B6D874E49171E37324111992AFA913DDFE)
  - You can select a team account from the Team drop-down list to switch accounts.
  - DevEco Studio searches for apps under the current team in AppGallery Connect that match the bundle name. If a matching app is found in AppGallery Connect, automatic signing proceeds. If no app is found or conflicts are detected, follow the on-screen instructions to make modifications and retry automatic signing. For details, see FAQs.
3. Click Enable open capabilities to manage the integrated open capabilities. The access modes for open capabilities include default enablement, direct enablement, and request-based enablement. For details about the supported open capabilities, see Open Capabilities Supported by Automatic Signing.
  - Default enablement: Open capabilities of this type are checked by default, including Account Kit, Location Kit, and Intents Kit.
  - Direct enablement: Click the name of an open capability, view the function description on the right, and check the option to enable it.
  - Request-based enablement: Click the name of an open capability to view the function description on the right. Fill in the request reason and upload attachments. Submitted requests can be viewed on the interaction center page in AppGallery Connect. For details, see Managing Huawei Open Capabilities.
  The Push Kit open capability cannot be revoked after access.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/I-_GT8heQ7CYedrT7HUJNg/en-us_image_0000002821822555.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F7581C9943EB400047D5E9A5762BBCA20D5ED734EE0EB0F193F9FBE7D6F5A9B)
4. (Optional) Add the ACL permission information. For details about ACL permissions, see ACL Permissions Supported by Automatic Signing.
  **Version 26.0.0 and later**
  Currently, Enable ACL Permissions is available only in the Chinese mainland.
  1. Click Enable ACL Permissions to access the ACL permission configuration page, and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/tY8KMTVdSVeEm2hrJZXrCQ/en-us_image_0000002821742553.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA4EA9D3B212E03EFD29D6B208CF429F5B29C3BC7F405387B989231AF2DC9688) to add ACL permissions for the module. The added permissions will be synchronized to the module.json5 file of the module, and the permission information added to the module.json5 file will also be synchronized to the ACL permission configuration page.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/KabG5OyyTHyY0H8BU_1wsw/en-us_image_0000002792862644.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=E29B7DFE054DF987A8CB666A631E5C3EA29115031400A8980F8FFCE7A26E8E94)
  2. Select an ACL permission name, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/WjSRk62sT76Jl7RY5Y87iQ/en-us_image_0000002793022620.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDDACA6F62048D54FD9C3C8B4BAC6D0E30D1D19E518E973D167B636A61B21122), select the applicable module (Module), enter the request reason (Reason), select the invoking time (When) and abilities, and click OK. In addition, you can click the edit or delete button to modify or remove existing ACL permission configurations.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/drgLtxBQR16NqXo-qWxQ4A/en-us_image_0000002821822559.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=205D3934986687ECC9F7C9C717C4B097FA98CFF59B7BC1CE474223129262C205)
  3. Enter the request reason for all ACL permissions (Request reason) and upload attachments (Attachment), and click OK to submit the request.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/MYnH8xtBRxqzLWRI6e47BA/en-us_image_0000002792862634.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=62E1C038A1948BAFA01907EFB6A0E314E42110A1F5CFE2264BC8AB0EBF9FA667)
  4. After submission, you can view the ACL permission request progress on the interaction center page in AppGallery Connect. Alternatively, click Enable ACL Permissions to go to the permission request page and filter to view the request status.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/IXU73mkYQya_GYoV_BrXJQ/en-us_image_0000002793022602.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD8770E537EC0DE4DAB1DADB80470988717F079F6F8B9A5BF5A64D3B4A3743DB)
  **Versions earlier than 26.0.0**
  To declare required permissions, add the
  requestPermissions
  field in your module's
  module.json5
  file. Here is an example for adding the
  ohos.permission.ACCESS_DDK_USB
  permission to a stage model project:
  ```
  {
    "module": {
      "requestPermissions": [{
        "name": "ohos.permission.ACCESS_DDK_USB",
      }],
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/hjkhl5nTRcG4iG1H3YUSXA/en-us_image_0000002821822543.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=F760D92E5AA94444E211AAE2375F9D56120C44B0FCCA3C224B37ECDB5EB5F09B)
  - Precautions:
    - Restricted permissions are granted only in special scenarios. Make sure that your use case is among those scenarios before requesting the restricted permissions. For details about how to request these permissions, see Requesting Restricted Permissions.
    - When submitted for release, apps involving restricted permissions will be reviewed by AppGallery Connect based on the app's use case to determine whether they can use the corresponding restricted permissions. If the requirements are not met, the app will be rejected. For details about the review process, see Releasing a HarmonyOS App.
  - Profile certificate description:
    - A temporary profile certificate with a short validity period can be obtained after an ACL permission request is submitted, but before it is approved. This allows the app to be signed. If the request is still not approved when the temporary certificate expires, a new temporary certificate must be requested and acquired again for signing.
    - Once the ACL permission request is approved, an official profile certificate with a longer validity period can be acquired.
5. View the signing configuration.
  Method 1: After configuration, hover over ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/sxgbaNzaS-GgW7isRjpCZg/en-us_image_0000002821742551.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C038C0A642A1CB61808D70B01268EA5CE6F34FB04A2AFA475C40A2F845021D2) next to **Provisioning Profile: DevEco Manage Profile** to view details such as the certificate validity period, bundle name, common name (enterprise name), ACL permissions, and open capabilities.
  Method 2: For versions earlier than 26.0.1, open the project-level **build-profile.json5** file and check the signing configuration under **signingConfigs**. For 26.0.1 and later versions, check the configuration in the signing file (**build-profile.json5** or **sign-config.json5**) containing the signing scheme **${default}**.

#### Automatic Signing for an App Not Associated with a Registered App

1. Connect to a [local real device](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-device) or an [emulator](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-emulator), or [register a debug device with AppGallery Connect](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-add-device-0000002283189937), and start signing.
  - Since version 26.0.0, signing can start after a device is registered with AppGallery Connect.
  - If multiple devices are connected simultaneously, the information of all these devices will be written to the certificate file during automatic signing.
2. (Optional) Add the ACL permission information to the configuration file. For details about ACL permissions, see [ACL Permissions Supported by Automatic Signing](#section5301916183411).
  To declare required permissions, add the
  requestPermissions
  or
  reqPermissions
  field in your module's
  module.json5
  (stage model) or
  config.json
  (FA model) file. Here is an example for adding the
  ohos.permission.ACCESS_DDK_USB
  permission to a stage model project:
  ```
  {
    "module": {
      "requestPermissions": [{
        "name": "ohos.permission.ACCESS_DDK_USB",
      }],
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/buLiBT0NR86bSyCy2W5_Gg/en-us_image_0000002792862638.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A3A88B8D24031CAF620C2402615F0008E797D54D43813CC3FC23670DACA03CA)
  - Validation is not forcibly applied to the ACL permissions added in the configuration file during debug signing.
  - When submitted for release, apps involving restricted permissions will be reviewed by AppGallery Connect based on their use cases to determine whether they can use the corresponding restricted permissions. If an app fails to meet the requirements, its release request will be rejected. Before configuring ACL permissions, ensure that your app's use case aligns with the scenarios for which restricted permissions are granted. Currently, only a limited number of apps qualifying for specific scenarios may use restricted permissions after approval. For details on how to request, see Requesting Restricted Permissions.
3. Choose **File** > **Project Structure...** > **Project** > **Signing Configs**, select **Automatically generate signature**, and then click **OK**. When prompted, click **Sign In** to log in. Then the system will automatically sign your app/service.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/k10R7fkFSuKSWuc3AFs8Bg/en-us_image_0000002792862640.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=E947334B4C8F0E6AA19B3665ED592791C72F2E60235978B79BE369FC82D2E518)
4. After the signing is complete, the keystore file (.p12), CSR (.csr), digital certificate (.cer), and profile (.p7b) are generated locally.
5. View the signing configuration.
  Method 1: After configuration, hover over ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/_9mZIweDTf-t0ZRgTt49Nw/en-us_image_0000002821742547.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=94F4625CE7F07D967D16374F36FC5921D5F3C7103498BB7B8C8B5A1DA113AC21) next to **Provisioning Profile: DevEco Manage Profile** to view details such as the certificate validity period, bundle name, common name (enterprise name), ACL permissions, and open capabilities.
  Method 2: For versions earlier than 26.0.1, open the project-level **build-profile.json5** file and check the signing configuration under **signingConfigs**. For 26.0.1 and later versions, check the configuration in the signing file (**build-profile.json5** or **sign-config.json5**) containing the signing scheme **${default}**.

#### (Optional) Signing an OpenHarmony Project

- You are advised to use the HarmonyOS signature when signing an OpenHarmony project. This is because the OpenHarmony signature is a release signature, and apps signed with a release signature do not support debugging features such as debug log printing. Additionally, using the OpenHarmony signature may affect app running.
- If multiple devices are connected simultaneously, the information of all these devices will be written to the certificate file during automatic signing.

1. Connect to a [local real device](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-device) or an [emulator](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-emulator), or [register a debug device with AppGallery Connect](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-add-device-0000002283189937), and start signing. Since version 26.0.0, signing can start after a device is registered with AppGallery Connect.
2. Choose **File** > **Project Structure...** > **Project** > **Signing Configs**. If only **Automatically generate signature** is selected, an OpenHarmony signature is generated. If both **Support HarmonyOS** and **Automatically generate signature** are selected, a HarmonyOS signature is generated. (If you have not signed in, click **Sign In** first.)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/zbDHZdpbTYq3YpLH_QKoDw/en-us_image_0000002821822547.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB655CC48783FD0CFF21050CA408618BA9248CA2DBBDE7FCAFFCF91D9479DCEC)
  After the signing is complete, the page shown below is displayed. The keystore file (.p12), CSR (.csr), digital certificate (.cer), and profile (.p7b) are generated locally. You can view the digital certificate on the **Certificates, App IDs, and Profiles** tab of AppGallery Connect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/X13wzlJARM6g7WCbj_xBjQ/en-us_image_0000002821742557.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=0628A6D6D1969C5C85DCA7DB444876994160ACF8075C04AABB3B216D78AA2CA7)

#### Appendix

#### ACL Permissions Supported by Automatic Signing

The following lists the ACL permissions supported by automatic signing. Once automatic signing is enabled, DevEco Studio verifies that all declared ACL permissions are included in the following list. If validated, it automatically requests the corresponding profile from AppGallery Connect for signing and packaging, eliminating cumbersome manual steps.

In DevEco Studio 6.1.0 Beta2 and later versions, automatic signing supports the ACL permissions listed in [Restricted Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions).

**6.0.2 Beta****1**

New permissions

- ohos.permission.SUBSCRIBE_NOTIFICATION
- ohos.permission.ACCESS_USER_FULL_DISK
- ohos.permission.CUSTOM_SCREEN_RECORDING
- ohos.permission.GET_IP_MAC_INFO

**6.0.1 Release (6.0.1.260)**

New permissions

- ohos.permission.SET_SYSTEMSHARE_APPLAUNCHTRUSTLIST
- ohos.permission.HOOK_KEY_EVENT
- ohos.permission.WEB_NATIVE_MESSAGING

**6.0.0 Beta3**

New permissions

- ohos.permission.CUSTOMIZE_SAVE_BUTTON
- ohos.permission.GET_ABILITY_INFO
- ohos.permission.LINKTURBO
- ohos.permission.GET_WIFI_LOCAL_MAC
- ohos.permission.GET_ETHERNET_LOCAL_MAC
- ohos.permission.USE_FLOAT_BALL
- ohos.permission.READ_LOCAL_DEVICE_NAME
- ohos.permission.ACCESS_NET_TRACE_INFO
- ohos.permission.KEEP_BACKGROUND_RUNNING_SYSTEM
- ohos.permission.atomicService.MANAGE_STORAGE
- ohos.permission.MANAGE_SCREEN_TIME_GUARD

**5.1.0 Release**

New permissions

- ohos.permission.ACCESS_DDK_USB_SERIAL
- ohos.permission.ACCESS_DDK_SCSI_PERIPHERAL
- ohos.permission.USE_FRAUD_APP_PICKER

**5.0.5 Release**

New permissions

- ohos.permission.kernel.DISABLE_GOTPLT_RO_PROTECTION
- ohos.permission.MANAGE_APN_SETTING

**5.0.4 Release**

New permissions

- ohos.permission.PERSISTENT_BLUETOOTH_PEERS_MAC
- ohos.permission.ACCESS_VIRTUAL_SCREEN

**5.0.3 Release**

New permissions

- ohos.permission.READ_WRITE_USB_DEV
- ohos.permission.USE_FRAUD_CALL_LOG_PICKER
- ohos.permission.USE_FRAUD_MESSAGES_PICKER
- ohos.permission.ACCESS_DISK_PHY_INFO
- ohos.permission.SET_PAC_URL
- ohos.permission.PERSONAL_MANAGE_RESTRICTIONS
- ohos.permission.START_PROVISIONING_MESSAGE
- ohos.permission.PRELOAD_FILE
- ohos.permission.kernel.ALLOW_WRITABLE_CODE_MEMORY
- ohos.permission.kernel.DISABLE_CODE_MEMORY_PROTECTION
- ohos.permission.kernel.ALLOW_EXECUTABLE_FORT_MEMORY
- ohos.permission.GET_WIFI_PEERS_MAC
- ohos.permission.READ_WRITE_DESKTOP_DIRECTORY
- ohos.permission.MANAGE_PASTEBOARD_APP_SHARE_OPTION
- ohos.permission.MANAGE_UDMF_APP_SHARE_OPTION
- ohos.permission.READ_WRITE_USER_FILE

**5.0.0 Release**

Supported permissions

- ohos.permission.READ_CONTACTS
- ohos.permission.WRITE_CONTACTS
- ohos.permission.READ_AUDIO
- ohos.permission.WRITE_AUDIO
- ohos.permission.READ_IMAGEVIDEO
- ohos.permission.READ_PASTEBOARD
- ohos.permission.WRITE_IMAGEVIDEO
- ohos.permission.ACCESS_DDK_USB
- ohos.permission.ACCESS_DDK_HID
- ohos.permission.SYSTEM_FLOAT_WINDOW
- ohos.permission.FILE_ACCESS_PERSIST
- ohos.permission.INPUT_MONITORING
- ohos.permission.INTERCEPT_INPUT_EVENT
- ohos.permission.SHORT_TERM_WRITE_IMAGEVIDEO

#### Open Capabilities Supported by Automatic Signing

**Version 26.0.0**

- Intents Kit
- Location Kit
- Indoor high-precision positioning
- Semantic location
- Background wake-up triggered by Beacon geofence
- Bluetooth scan information retrieval
- Account Kit
- HUAWEI ID instant login
- Obtain user's mobile number
- Obtain shipping address
- Push Kit
- the In-App Call Message
- Push text-to-speech messages
- Device status detection
- Map Kit
- Safety Detect
- Standby form
- Back transparent card
- Second-Level Game Launch
- Live View Kit
- Agent-powered reminder
- SmartFill
- Digital Shield Service
- Lock screen widget

**6.0.0 Beta5**

- Push Kit
- Device status detection
- Map Kit
- Safety Detect
