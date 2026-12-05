---
title: "Releasing an Asset Download Task"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-release
fileName: graphics-accelerate-assetdownload-release
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Asset Acceleration Service > Background Download of Assets"
updated: "2026-12-02 11:47:21"
---
# Releasing an Asset Download Task

You can create a game asset download task in AppGallery Connect and choose to use a Huawei CDN or a third-party CDN for this task.

#### Prerequisites

- You have prepared and encrypted game assets. Ensure that these packages are available for use. For details about the supported asset formats, please refer to [What Types of Asset Formats Are Supported for Upload to Huawei CDNs?](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-faq-1).
- Game assets can be hosted on a Huawei CDN or third-party CDN.
  - If you want to use a third-party CDN, upload your assets to third-party CDN servers in advance.
  - If you want to use Huawei CDN, upload your assets in AppGallery Connect. Huawei CDN has the following restrictions on assets:
    - Size:
      - For all games of a developer, the total size of assets that can be uploaded to Huawei CDN in the background download tasks cannot exceed 300 GB.
      - For all assets of a single game, the total size of assets that can be uploaded to Huawei CDN in the background download tasks cannot exceed 200 GB.
    - Storage duration: Assets uploaded to Huawei CDN can be stored for a maximum of six months.

#### Going to the Request Page

Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), click **Apps and Atomic Services**, select a game from the game list, go to **Distribute > Services > Request for Background Asset Download**, and click **Request** on the right of the page.

For details about the status of an asset download task, see [Download Task Status Description](#download-task-status-description).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/e2Xhd2wGQo-K544QWyj5MA/en-us_image_0000002828670049.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E0B578DED461D644F1320A47CF2D36A41786D2644D512236EAE0BE26520D492)

#### Creating a Download Task

#### Asset Download Method 1: Using a Third-Party CDN

Ensure that your assets have been uploaded to a third-party CDN server.

On the asset background download page, configure the asset information and click **Submit** to submit the download task. Alternatively, you can click **Save draft** to save the task as draft and edit it later.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/G2KPit7qRS2dcx83vqzYBg/en-us_image_0000002800270162.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BF80F8076D5D30198010FF6F5BD3C0F34772C5BDBDB16E24E39333C674F3100)

| Configuration Item | Required/Optional | Description |
| --- | --- | --- |
| Download type | Required | Select a downloader based on whether your app has a built-in downloader. - If your app does not have a built-in downloader, you are advised to select **Extension system hosting download**, which means that the system's downloader provided by Huawei will be used to download game assets. - If your app has a built-in downloader, you are advised to select **Extension collaborative download**, which means that the app's built-in downloader will be used to download game assets. |
| CDN | Required | Select **Use third-party CDN**. |
| Specifying the download time period | Optional | Time period for users to request downloading game assets from third-party CDN servers. The setting procedure is as follows: 1. Toggle on the **Specify time period** switch. 2. Click **Add time period** and specify the start time and end time. You can add up to 20 time periods that do not overlap with each other. |
| Package size | Required | Enter the size of assets that have been uploaded to the third-party CDN server. |
| CDN domain name trustlist | Required | You can add up to 20 values separated by commas (,). |
| Minimum device-side version number for download | Optional | To improve CDN utilization, you can restrict the game versions that can download game assets. Enter the value of the **versionCode** field in the **app.json5** configuration file. For details about the **app.json5** configuration file, please refer to [Tags in the Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file#tags-in-the-configuration-file). If the version of the game installed on the device is earlier than the specified minimum device-side version number, the game asset cannot be downloaded. If the minimum device-side version number is not specified, the game asset can be downloaded for all game versions. |

#### Asset Download Method 2: Using a Huawei CDN

In addition to creating a Huawei CDN asset download task on the AppGallery Connect console, you can also create such a task using APIs.

On the asset background download page, configure the asset information. The procedure is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/siPJQQtzTcG7AWRIkVdxGQ/en-us_image_0000002800110228.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A0B29A3D4B817AE854A144266474CDAA6E9EE174444929AA5AA9AE6B024664F)

1. Select a download type. You are advised to select a download type based on whether your app has a built-in downloader.
  - If your app does not have a built-in downloader, you are advised to select **Extension system hosting download**, which means that the system's downloader provided by Huawei will be used to download assets from Huawei CDN.
  - If your app has a built-in downloader, you are advised to select **Extension collaborative download**, which means that the app's built-in downloader will be used to download assets from Huawei CDN.
2. Set **CDN** to **Use Huawei CDN**.
3. Set the start time and end time for asset download. The following table lists detailed requirements.
  | Requirement | Example |
  | --- | --- |
  | Both the start time and end time take effect based on the local time on user devices. | - |
  | Both the start time and end time are accurate to day. | - If the start time is set to April 2, 2024, the default start time is 00:00 on April 2, 2024. - If the end time is set to April 10, 2024, the default end time is 23:59 on April 10, 2024. |
  | The maximum interval between the start time and end time is 14 days. | - |
  | An asset download task can be released only after your request is approved by Huawei operations personnel. Therefore, submit your request one to three days in advance to allow Huawei operations personnel sufficient time for review. | When requesting an asset download task, you set the start time to April 2, 2024 and end time to April 10, 2024. If the asset download task was officially released on April 5, 2024 after being approved by Huawei operations personnel, the actual start time of the task was April 5, 2024. |
  | Game assets can be retained on user devices for a maximum of 14 days. Set the start time properly based on the initial release time or version update time of your game. | When requesting an asset download task, you set the start time to April 2, 2024 and end time to April 10, 2024. The task was approved and officially released on April 2, 2024. Then, user devices that meet specified conditions would download the assets until the task ended on April 10, 2024. If you released the latest game version to HUAWEI AppGallery on April 25, the game assets downloaded to user devices would have been automatically deleted because they could be retained on user devices for a maximum of 14 days. As a result, users with the latest game version would be unable to load these packages. |
  | If the start time is set but later changed, the end time will be automatically cleared. You need to set the start time and end time again. | - |
  | If the approval time is later than the end time of an asset download task, the task status will directly change to **Task finished** after the approval. | - |
4. (Optional) Enter the minimum version number of the client.
  To improve CDN utilization, you can restrict the game versions that can download game assets. Enter the value of the **versionCode** field in the **app.json5** configuration file. For details about the **app.json5** configuration file, please refer to [Tags in the Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file#tags-in-the-configuration-file).
  If the version of the game installed on the device is earlier than the value of **versionCode**, the game asset cannot be downloaded.
  If the minimum device-side version number is not specified, the game asset can be downloaded for all game versions.
5. Enter the asset version number.
  The version number is used to trace download tasks of different assets. The version number must be an integer containing a maximum of nine digits and must be greater than the version numbers of created tasks. When you edit an asset download task in **Draft**, **Ready**, or **Task finished** state, the asset version number cannot be lower than the existing version number.
6. Upload an asset.
  Click **Upload** next to **Asset** and upload prepared game assets.
  - For all assets of a single game, the total size of assets that can be uploaded to Huawei CDN in the background download tasks cannot exceed 200 GB.
  - If a message is displayed indicating that the space is full when you upload an asset, you are advised to delete the asset files in the draft task first.
  The following table lists the asset statuses during the upload process.
  | Asset Status | Handling Description |
  | --- | --- |
  | Uploading... Progress: x% | Wait until the asset upload is complete. To stop the upload, click **Cancel upload**. |
  | Upload failed | Check whether the network is normal and whether the asset is too large. If everything is normal, click **Delete** to delete the asset and upload it again. |
  | Scanning | Wait until the asset scanning is complete. |
  | May contain virus | Click **Delete** to delete the asset, check whether the package contains viruses, repair the asset, and upload it again. |
  | No risks detected | This indicates that the asset is uploaded successfully. |
7. (Optional) Set **hotversion**.
  You can use **hotversion** to specify the subdirectories for asset files.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/I_uzyNUAQ9GMMFj2P-DaTQ/en-us_image_0000002828550125.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA73556393778353F271B96B19665C500091FD9654186DCDAB2D0E3CB310AAE0)
  For example, if the asset version number is 2.1 and **hotversion** is set to **2.1.0**, the storage paths of asset files are as follows:
  ```
  └──appid 10035 // Game app ID
     ├──v2.1/ // Asset version number
     │  ├──v2.1.0/ // hotversion
     │  │  ├──button.png?v=20240223 // Asset file
     │  │  ├──font.ttf?v=20240210 // Asset file
     │  │  └──font.ttf?v=20240213 // Asset file
     │  └──v2.1.1/ // hotversion
     │     └──font.ttf?v=20240214 // Asset file
     └──v2.0/
  ```
8. Submit the asset download task.
  You can click **Submit** to submit the task now. Alternatively, you can click **Save draft** to save the task as draft and edit it later.
  If there is any task in the pre-launch or reviewing state in the list, you cannot click Submit Application on the details page of other tasks.

#### Submitting a Download Task

If you have submitted an application in [Creating a Download Task](#creating-a-download-task), skip this step.

If you saved the task as a draft in [Creating a Download Task](#creating-a-download-task), continue editing it and then submit the application. To do so, perform the following steps:

1. Find a task in **Draft** state from the list and click **Edit** in the **Operation** column. The request details page is displayed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/buuCr6ASS6S8VQsdPpLeOw/en-us_image_0000002828670051.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2ED7DC482E8E1C5689AA69D27F658FF1483673DAB2F97C5DE538F3AB3B7DB29)
2. Configure the asset information. For details, please refer to [Creating a Download Task](#creating-a-download-task). Then, click **Submit** to submit the task. The task status will change to **Ready**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/B4piQp_nRFeWeuSSmKEcoA/en-us_image_0000002800270164.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1806F0855BDF95DC7D707D3634B7E9FEE59A29731B174F1DAB9E3AFD8EE3D88)

#### Testing the Download Functions

Before releasing an asset download task in **Ready** state, test whether its assets can be successfully downloaded.

#### Enabling the Asset Auto Update Function

On a test device running HarmonyOS 5.1.0 or later, open **GameCentre**, go to **Me** > **Settings** > **Manage service** > **Games Services**, and toggle on **Auto-update assets**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/L8gaX8EbRGWoJyrq_Kj0PA/en-us_image_0000002800110230.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE56A61D0AFFD98413A2EA52D500BB9F1E497BD907FBE96FB809D5DF2875D1C4)

#### Configuring Test Device UDIDs

1. Run the following command to obtain the UDID of a test device:
  ```
  hdc shell bm get --udid
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/8KXCtWaASxmYG4xVfdl9uQ/en-us_image_0000002828550127.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B188AA822D400013C6D51686DCE43CB58EB459143BECA2BB0790A07C6E34845)
2. Click **Edit** next to **Test devices** in AppGallery Connect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/Im-8ViYgRvaYeBdV94noCA/en-us_image_0000002828670053.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=82C0737075AD6074E302E512DE3945744C53E160AC85AB741BC2A8BDD314B98D)
3. Enter up to 10 test device UDIDs separated by commas (,) in the text box. Then, click **Save**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/LsN7SGa6QwmOIZ1XQbkTXQ/en-us_image_0000002800270166.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5B13AA4B7AF3593E0C589A4981C71A16B2513B75EBD69B93841FFD6796AD0FC)

#### Testing Procedure

1. If the game has not been installed, install it.
  ```
  // Run the following command to install the game:
  // The package name entry-default-signed.hap is only an example. Replace it with the actual package name of your project.
  hdc install .\entry-default-signed.hap
  ```
2. If the game has been installed, simulate a scenario where the test device is idle.
  ```
  // Run the following command to make the test device meet the idle conditions:
  hdc shell hidumper -s 1904 -a "-s 66272 7800"
  ```
3. Test whether asset download in the system background is triggered in the preceding two scenarios by checking the notification panel of the test device. If the notification panel shows a download task, the system background download function passes the test.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/UzEzQeYxQ2WqPpuUFR8b2g/en-us_image_0000002800110232.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=9BBA858A7FBC447D21C7B00008C7C0338107BA8C806A21C8537A0812A5A8914E)

#### Releasing a Download Task

1. To release a download task in **Ready** state, click **Release** in the **Operation** column.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/82fTKbVlQ2W81iHZJ5tH0w/en-us_image_0000002828550129.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=80D4F3FE451B038B27D6356BE8BE1D8DA4D1F5CB54C81CB0E9635E00D4276689)
  Click **OK** in the displayed dialog box.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/r-FbesPbRO-O26dubRtiUA/en-us_image_0000002828670055.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=308BBC38CFB3F24E9F7393834AC71DA185CB82DDEBC559777D23F235216EE8A3)
  After the task is released, Huawei operations personnel will review the task within one to three working days.
  After the task is approved, the game assets will be pushed to user devices that meet specific requirements within the specified period.
2. To stop a released task, click **Stop** in the task list.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/dXBEzQGbSdG9akICOggCJw/en-us_image_0000002800270168.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=35CE86A64C4BD76F94CA871F85504A789E485C083737637D9FA2CC4BC7076149)
  After a task is stopped, the system will no longer automatically download the assets. Game assets that have been downloaded on user devices will not be deleted immediately. Instead, downloaded game assets that have been retained for more than 7 * 24 hours will be deleted during the next automatic update.

#### Download Task Status Description

| No. | State | Description |
| --- | --- | --- |
| 1 | Draft | After you configure the asset information about a task and save it as draft, the task enters the **Draft** state and can be edited or deleted. |
| 2 | Ready | After you submit a task, it enters the **Ready** state. For such a task, you can test the asset download functions. A task in **Ready** state can be released, edited, or stopped. |
| 3 | Reviewing | After you click **Release** for a task in **Ready** state, the task enters the **Reviewing** state. No operation can be performed on a task in **Reviewing** state. |
| 4 | Rejected | After Huawei operations personnel reject a task submitted for review, the task enters the **Rejected** state. A task in **Rejected** state can be edited. |
| 5 | Released | After Huawei operations personnel approve a task submitted for review, the task enters the **Released** state. A task in **Released** state can only be stopped. |
| 6 | Task finished | After the execution of a task is complete or the task is stopped by Huawei operation personnel, the task enters the **Task finished** state. |
| 7 | Task suspended | After Huawei operations personnel suspend a task, the task enters the **Task suspended** state. |
