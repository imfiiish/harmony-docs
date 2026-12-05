---
title: "Applying for Integrating Wear Engine Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/wearengine_apply
fileName: wearengine_apply
lang: en
section: "Guides and API references > Guides > System > Hardware > Wear Engine Kit > Phone-Side App Development > Getting Started"
updated: "2026-12-02 11:53:24"
---
# Applying for Integrating Wear Engine Kit

Before applying for Wear Engine Kit, [complete basic preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview), such as setting up the development environment, creating a project, and creating a HarmonyOS app.

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/) and click **Development and services**.
2. Select your target project from the project list. In the app list, select the app for which you want to apply for Wear Engine Kit.
3. Go to **Project settings** > **Manage open capabilities**, and click **Manage** next to **Wear Engine**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/61U2hvbvRcKxvvn7V-PgJA/en-us_image_0000002828669751.png?HW-CC-KV=V1&HW-CC-Date=20261205T130442Z&HW-CC-Expire=31536000000&HW-CC-Sign=57069457F75142B972B3F9C053614A902E1626F32C2651318EA524DB653924B8)
4. Visit HUAWEI Developers, go to **Console**, click **Application service**, and click the **Wear Engine** card.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/vt892zEjSGWotT9n-66ooQ/en-us_image_0000002800269866.png?HW-CC-KV=V1&HW-CC-Date=20261205T130442Z&HW-CC-Expire=31536000000&HW-CC-Sign=2448C8377BBD75962554D58C45F9EA4EEC80F93FCAB4F43849429BE81444787B)
  If the **Wear Engine** card is not displayed, click **Customize console** in the upper right corner to add it.
5. Click **Applying for the Wear Engine Service** and accept the agreement. Then the permission request page is displayed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/rbLkT7ltSCaP-viDgZrhKw/en-us_image_0000002800109930.png?HW-CC-KV=V1&HW-CC-Date=20261205T130442Z&HW-CC-Expire=31536000000&HW-CC-Sign=709BF58A14DE47239D851E56DC8F6B3CC20B729EB2C97953A1CBEB6946CFEC8A)
6. Select **HarmonyOS App**, select a product, and select the required permissions. (Individual developers can request only the basic device information and message notification permissions.)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/2nEjDaIPRC2iy2hFXk8KiA/en-us_image_0000002828549825.png?HW-CC-KV=V1&HW-CC-Date=20261205T130442Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F535BC764733F2C68236EE0F896BC0EEBD4CA9D457719406829B0CB5DE18B2F)
  - If you select **compatible** next to **Compatible with mobile apps that communicate with older versions of wearable apps**, the local package name and fingerprint will be converted into the package name and fingerprint stored on the cloud for the compatible app.
  - If you select **compatible** next to **Compatible with mobile apps that communicate with older versions of wearable apps**, provide the **compatible app name** and **compatible app package name**. The compatible app must belong to the same developer account as the current app.
  - Permissions related to human body sensors are restricted and available only to qualified research institutions. Do not request these permissions unless you have confirmed with Huawei in advance.
  - The device identifier permission is restricted and available only to qualified partner enterprises. Do not request these permissions unless you have confirmed with Huawei in advance.
  **Permissions and device capabilities**:
  **Basic device information** (permission)
  - Wearable status management
    - Basic wearable information query: obtains the list of paired wearables, from which a user can select a target device, and supports querying the available storage space on the selected device.
    - Basic wearable status query: supports querying the battery level, subscribing to low-battery alerts, and querying or subscribing to the wearable's connection status, device mode, and charging status.
  - Communications management
    - Sending point-to-point messages/files: A phone app XXX (app name) sends messages or files to a wearable app XXX (app name).
    - Receiving point-to-point messages/files: A phone app XXX (app name) receives messages or files from a wearable app XXX (app name).
  **Message notification** (permission)
  - Message notification management
    - Sending notifications to a wearable: A phone app sends notifications to a wearable, where they are displayed using predefined templates. The notification title, content, and buttons can be customized.
  **Wearable user status [USER_STATUS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#permission)** (permission)
  - Wearable user status management
    - Queries and subscribes to the user's wearing status, and subscribes to heart rate alerts.
  **Human body sensor [HEALTH_SENSOR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#permission)** (permission)
  - Human body sensor
    - Obtains the list of sensors on the wearable.
    - Reads ECG, PPG, and HR sensor data from the wearable.
    - Stops reading human body sensor data from the wearable.
  **Motion sensor [MOTION_SENSOR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#permission)** (permission)
  - Motion sensor
    - Obtains the list of sensors on the wearable.
    - Reads ACC, GYRO, and MAG sensor data from the wearable.
    - Stops reading motion sensor data from the wearable.
  **Device identifier [DEVICE_IDENTIFIER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#permission)** (permission)
  - Device identifier
    - Obtains the serial number of a connected wearable.
7. Upload the data permission and usage description, as well as the user authorization path description. Select whether to show the HUAWEI logo on the authorization screen, and then submit the request.
  **Data permission and usage description**
  - Permission: Provide each requested data permission on a separate line.
  - Data usage: Provide the requirements, scenarios, purposes, and methods of using the data permission.
  - Data display path: Provide screenshots of the scenarios where you are going to use the permissions. This is optional.
  **User authorization path description**
  - Provide screenshots of the user authorization screen and describe how users can access the screen.
  - If your app allows users to modify the granted permissions, provide screenshots of the permission modification screen and describe how users can access the screen. This is optional.
  - Data usage description: [Data Permission and Usage Description for Individual Developers.xlsx](https://hihealthbase-drcn.things.hicloud.com/healthkit/fileServer/getFile/plain/usageDescForIndividual/000/001/062/1000000000000001062.20251215012511.22251586960885594693277341479531:20751203012536:100005355:3D856F62A72D551B60B2A2F43546BDBAA99F3D5B8473FD7E18BEC9AFE07BE52A.xlsx) and [Data Permission and Usage Description for Enterprise Developers.xlsx](https://hihealthbase-drcn.things.hicloud.com/healthkit/fileServer/getFile/plain/usageDescForEnterprise/000/001/062/1000000000000001062.20251215012630.44575375146870557509418085467598:20751203012646:100005355:1AD9975308702F4796276EBDE57B6B36B88487F0906F4FBBE01164EA48F37772.xlsx)
  - User authorization path description: [User Authorization Path Description.xlsx](https://hihealthbase-drcn.things.hicloud.com/healthkit/fileServer/getFile/plain/authDisplayDesc/000/001/062/1000000000000001062.20260228015757.97733284206990746680751047476961:20760216015811:100005355:FDD269B48DC93515B24F00E9228B99A51E2B890ADF51A042D892833779C1C394.xlsx)
8. Wait for approval.
  The approval process usually takes one to two weeks, depending on the type of permission requested and the app's release region. We will evaluate the permission availability based on the regulatory requirements of the app's release region.
  A request will not be approved if the submitted materials do not meet the requirements. After the request is approved, you can proceed to the development, testing, and release phases.
  If your business scope changes and you need to modify the corresponding data permissions, click **Modify** and submit the request again.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/PRvrQL4iTYuFYa0UZJmbRA/en-us_image_0000002828669753.png?HW-CC-KV=V1&HW-CC-Date=20261205T130442Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA70F48BC40CBC761FFA9B79EEEEDF85506A02E6742C45CEF7A3C5B7650F4E40)
