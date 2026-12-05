---
title: "Uploading Your Package"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-game-upload-pkg-0000002399249081
fileName: agc-help-release-game-upload-pkg-0000002399249081
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Releasing an App > Releasing a HarmonyOS Game"
updated: "2026-05-27 02:46:27"
---
# Uploading Your Package

You need to upload a package in advance so that you can select it for release. AppGallery Connect will verify the validity of your package when it is uploaded.

#### Before You Start

Ensure that your game package meets the release requirements. For details about the package requirements, please refer to [Preparing the Game Package](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-game-prepare-0000002406557837#section24731651195720).

#### Submitting Your Package

1. Sign in to AppGallery Connect, click Apps and atomic services, and select the game to be released.
2. In the navigation pane on the left, choose Release app > Package management. On the right of the page, click Upload.
3. In the displayed Upload package window, set the values for Usage scenario and Available in the Chinese mainland, and click + to upload the game package.
  - If the package needs to be released officially on the entire network, select Testing and official release.
  - If the package needs to be released only for testing, you can select Only testing.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/pLKvq-5SS5G19A_OnJPLdA/en-us_image_0000002469885422.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C6AF401BEAC9A009F23AFC9A37F25B1AB7C394164B481686A6B0D0A7098471B)

#### Checking the Package Validity

AppGallery Connect will verify the validity of each uploaded package. If a package fails the verification, it cannot be released.

After the package is uploaded successfully, a record will be generated on the **Release app** > **Package management** page. You can view the validity check result in the **Status** column.

There are three types of check results.

#### Passed

The game package meets the requirements and can be officially released.

You can click **View report** to check the detailed indicators.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/d3NeHjgbQy2zxEM5c32ybw/en-us_image_0000002470013180.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=873B99F2278293A641E71E5E092A60D20036BDAF27224249934C0BD5DFC52A20)

As shown in the following figure, check items that meet the requirements are displayed as **Passed**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/uEUteL2fRwSx51-5cv7tWA/en-us_image_0000002470173178.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=F58F0981429F5B1CD1731791B41803ADDD1D12A0FF710E75C209C1983827FBB3)

#### To Be Optimized

The game package can be officially released, but there are still some issues that may cause the subsequent review to be rejected or affect the game experience.

You are advised to click **View report** to view the details.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/Apgf4SSyRfS7RQcJa1XRdA/en-us_image_0000002470013198.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=373DC9E19EC6A4AC2A44DF5C7E279052EF682FBF08F24524A6C64F0C8E2879CD)

As shown in the following figure, check items that are displayed as **Warning** in the **Result** column require optimization. The **Comment** column provides the solution.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/iG5RZWdKRga81F3-e0EWcA/en-us_image_0000002470173182.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2FF898DE241EADD87F4DAA70A2A89C04D1C038C064EC338237AF8A4FADA7DE5)

Using the HarmonyOS ecosystem rule check items as an example, follow the suggestions in the **Comment** column, click the **View details** link to access the error report page, and make modifications accordingly.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/Xaxndh4NT9KCZ17_A2Jszg/en-us_image_0000002511748791.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=A16726BF3DA16BE30245BBD75AAD6DA84C4C608172F83F11B872A85E9B171998)

#### Failed

The game package does not meet the release requirements and cannot be officially released.

- Scenario 1: If an error code is displayed next to Failed, click the error code to view the corresponding FAQ and make modifications based on the causes and suggestions provided in the FAQ.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/uO5AcXBST9mgf_htUaweFQ/en-us_image_0000002470013204.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=26D3FEC53BABA42860395F730C603DA94C5079F822F61728528FD6E9458C2D4C)
- Scenario 2: If View report is displayed next to Failed, click it to view the detailed check report.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/5BL2zq-dSAqqyr8i4Y3inQ/en-us_image_0000002470173188.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=43C927D4249B6E95C40D18EE83E19EE6B09D540E4EB8A885FD8E39372141F3E2)
  As shown in the following figure, modify the game package based on the check report and upload the modified package again.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/BB0zVy3XQ_WsRwR5-Lpynw/en-us_image_0000002470013208.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=761C35CC062992227A07129E194012AFC1C066DAF714A5AE976A2C1D790D21E9)
