---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-introduction
fileName: graphics-accelerate-assetdownload-introduction
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Asset Acceleration Service > Background Download of Assets"
updated: "2026-12-02 11:47:11"
---
# Overview

The asset background download function silently downloads asset files, such as level packages, 3D character models, and textures, to user devices, minimizing the time users have to wait for asset download after launching a game. This addresses the problem of slow game launch, providing users with an instant play experience.

#### Constraints

- Since version 5.1.0 (18), the game asset acceleration service supports the following functions: hosted download of the Extension system, asset download in the foreground, and asset download from the background to the foreground. Since version 5.1.1 (19), the collaborative download function of the Extension system is added.
- Since version 5.1.0(18), the game asset acceleration service supports phones and tablets. Since API version 26.0.0, the game asset acceleration service also supports PCs/2-in-1 devices.

#### Main Functions

#### Asset Download in the System Background

- Scenario 1
  After a user installs or updates a game on AppGallery and when the game is not started, the system automatically triggers asset download if it detects asset updates. The user can swipe down the notification panel to view the asset download progress in real time.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/t4JIOwl3Qnu82wJt07B9ZA/en-us_image_0000002828550119.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=40732794344E3287F1061B9A0BFDB23CE2383A5F265BA5717ACF3B46FD0AAB76)
- Scenario 2
  When the user device meets the idle conditions and the game is not started, the system automatically triggers asset download if it detects that the previous update was incomplete or that new assets need to be downloaded for the game. The user can swipe down the notification panel to view the asset download progress in real time.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/QLoqynXnR8GmlPyNs74pzw/en-us_image_0000002828670045.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8E7B7F7F8696B921EE3FFD0EFC2696F637F05BF4C063751450653578FE5F0A2)

#### Asset Download Switching from the System Background to the App Foreground

After a user installs or updates a game on AppGallery and when the game is not started, the system automatically triggers asset download if it detects asset updates. The user can swipe down the notification panel to view the asset download progress in real time. If the user launches the game app during the download, the game takes over the unfinished download task.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/m50aQMvsTLiyZzghtHOMyQ/en-us_image_0000002800270158.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=F74D6E92B66900814B7FBD6B40978AB33CC3408C90D2294863886555A9C03823)

#### Asset Download in the App Foreground

When a user launches the game app, if it detects that the previous asset update was incomplete or that new assets need to be downloaded, the game will resume the unfinished download task or initiate a new download task.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/RRXQWZ2nSSiFj2EnRreXCA/en-us_image_0000002800110224.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EF612407264F24DD3C3F3F284A8314E04CACE14B57405AA434EEA2B1A377A1B)

#### Asset Download Switching from the App Foreground to the App Background

This function must be used together with [continuous tasks of the dataTransfer type](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/continuous-task).

If the game is switched to the background during asset download in the foreground, the download task will continue without interruption. The user can swipe down the notification panel to view the asset download progress in real time.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/3zTEo327SB-3xinGc6oDOQ/en-us_image_0000002828550121.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=779F025115D945E7FD0A6B09B905826D50F567F19C267086181C8914161F590C)

#### Implementation Process

| No. | Step | Description |
| --- | --- | --- |
| 1 | [Development Preparations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-prepare) | Make relevant preparations in advance. |
| 2 | Developing the asset background download functions - [Asset Download in the System Background](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-back-system) - [Asset Download in the App Foreground](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-fore) - [Resuming Asset Download from the System Background to the App Foreground](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-back-fore) | Integrate the following asset download functions into your game project: download in the system background, download in the app foreground, and download switching from the system background to the app foreground. |
| 3 | Releasing an Asset Download Task 1. [Access the application page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-release#going-to-the-request-page) 2. [Create a download task](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-release#creating-a-download-task) 3. [Submit the download task](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-release#submitting-a-download-task) 4. [Test the download function](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-release#testing-the-download-functions) 5. [Release the download task](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-release#releasing-a-download-task) | Create and release an asset download task in AppGallery Connect. Before releasing a download task, you are advised to test whether an asset can be successfully downloaded to your local device. |
| 4 | [Viewing Asset Distribution Data](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-data) | After releasing an asset download task, you can view the asset distribution data in AppGallery Connect. |

#### Basic Concepts

| Concept | Description |
| --- | --- |
| CDN | A Content Delivery Network (CDN) utilizes distributed resource servers to boost the website access speed. You can configure a Huawei CDN or a third-party CDN when creating an asset download task in AppGallery Connect. |
| Asset acceleration ExtensionAbility | The [ExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-extensionability) component is an app component provided based on specific scenarios (such as service widgets and input methods) to meet more application scenarios. The [asset acceleration ExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability) component is the framework for asset background download and provides key lifecycle functions. Corresponding callback functions are called when background download tasks succeed, fail, or end. |
| System background download | When the game app process is not loaded, the system can automatically start asset download in the background. |
