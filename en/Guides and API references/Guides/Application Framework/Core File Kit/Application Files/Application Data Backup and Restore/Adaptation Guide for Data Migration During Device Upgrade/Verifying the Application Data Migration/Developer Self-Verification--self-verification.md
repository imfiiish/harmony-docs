---
title: "Developer Self-Verification"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/self-verification
fileName: self-verification
lang: en
section: "Guides and API references > Guides > Application Framework > Core File Kit > Application Files > Application Data Backup and Restore > Adaptation Guide for Data Migration During Device Upgrade > Verifying the Application Data Migration"
updated: "2026-12-02 11:52:17"
---
# Developer Self-Verification

#### Introduction

During development, after completing the required [adaptation process](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/adaptation-process), you can import the prepared APK application sandbox data and verify the HarmonyOS application data migration and adaptation.

After the HarmonyOS application adaptation is complete and the application is released to HUAWEI AppGallery, you still need to upgrade the device from HarmonyOS to HarmonyOS NEXT to perform [E2E verification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/e2e-verification) of the application data migration.

#### Process of Developer Verification

#### Preparing Application Sandbox Data

Construct the APK application sandbox data and pack the constructed APK application sandbox data into {APK package name}.zip in the specified format.

NOTE

When you compress the {APK package name}.zip file, use the UTF-8 encoding format. Otherwise, garbled characters will be displayed in the file name.

| APK Sandbox Directory | {APK package name}.zip Directory |
| --- | --- |
| /data/user_de/{userId}/{APK package name}/ | {APK package name}/de |
| /data/user/{userId}/{APK package name}/ | {APK package name}/ce |
| /data/media/{userId}/Android/data/{APK package name}/ | {APK package name}/A/data |
| /data/media/{userId}/Android/obb/{APK package name}/ | {APK package name}/A/obb |

After the {APK package name}.zip package is decompressed, a root directory that contains the APK package name must exist, and the root directory must contain the corresponding sandbox directory folder. The file structure is as follows:

```
─com.demo.demo
    ├─A
    │  ├─data
    │  └─obb
    ├─ce
    └─de
```

1. Push the {APK package name}.zip package to an external storage device (USB flash drive or removable disk) and connect the device to the external storage device.
  NOTE
  The current device can identify external storage devices in NTFS format. Choose an external storage device in NTFS format to connect to the device.
2. On the device, open the Files app, touch and hold {APK package name}.zip on the external storage device.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/eXVSjD1ATzeShTPV9URxQg/en-us_image_0000002800109664.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=5ED3076D688305526F6F8626D10E2ECFBE78F521DC35E772CCD31997BF090043)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/Fkau8CL-TI65J-LxclF3kw/en-us_image_0000002828549557.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=FDE3FC3252A76087B25B8F0C012FEA106313CF5ED133C43432FC02FCE0E9FFD3)
3. Touch Copy to copy the data to the Downloads directory of the file manager as the test data source for subsequent self-verification.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/83MU_YLCSwKQAYL6FZxImQ/en-us_image_0000002828669485.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=87FAE3C2F75B06D5B52F336DCF8F319604F1C9E22B572B8EDB163AB94F51375C) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/Egm0CgdsTFiLD18ZUD6PbA/en-us_image_0000002800269602.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=9EEBF0013B288B38F0C25A059A496ADD8694542518F5DD82A6312501604D03E7)

#### Simulating and Verifying Application Data Migration on HarmonyOS NEXT

After the application sandbox data is prepared, you need to complete the required adaptation process and then simulate and verify the application data migration.

1. Install the target HarmonyOS application on the device.
  NOTE
  For the migration debugging tool with the version earlier than 205.0.0.110, only applications with release signatures can be debugged.
  For the migration debugging tool of 205.0.0.110 or a later version, only applications with debug signatures can be debugged. Upgrade the tool to the latest version and use the package with the debug signature for verification.
  To view the version of the migration debugging tool, choose Settings > Apps & services > MigrateTool > Version.
2. Open the migration debugging tool. The following figure shows the icon of the migration debugging tool.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/cKmEiLZxQP2a2G-zFgNKfw/en-us_image_0000002800109666.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=915A93C8132D5501C943E0A322B105A593FB53B4E920B70D1C9DA4F850E0D720)
3. On the home page of MigrateTool, touch select to go to the device file management page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/oEoTGsoIS9aaodF-UZRlcQ/en-us_image_0000002828549559.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=3FD78D442E4ACDF294D16A49ADBCAED8E6B8FB0160C373799DDD1ACB9A85C4A4)
4. On the device file management page, touch Browse to check the internal storage of the mobile phone. Touch Phone, go to the corresponding path of the mobile phone storage based on the path of the imported data, and select the .zip package of the APK application data to be imported.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/jOZlAe4_TCikL-zO2GYFdA/en-us_image_0000002828669487.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=42DAB3E5E3FEEC9CDFC1C27531510F107946703CF64667A540B1561CE94E841B) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/PosUQh4vRIqKT_FWTb6WzA/en-us_image_0000002800269604.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=8AD5A1C32E2335BA688B98E1409B60058EE81277903ECDD7CBDA8B1BD0B66202)
5. After the target .zip package is selected, the home page of MigrateTool is displayed and the selected APK application data to be imported is displayed in the first column. Touch Enter an app bundle name.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/cLsg8d6MTyyal9x89UUv6Q/en-us_image_0000002800109668.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=4880A68514FB39EC71201C0A87F3ADF859BB081F230A3114439B6649648D510D)
6. Enter the name of the target HarmonyOS application package to be verified. The target application is displayed in the second column on the home page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/c7Id06UHStGMhWNNWJVDTg/en-us_image_0000002828549561.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0456B289DDEED6E23DA233E23CA3445829E6C2E99D6A656826D0E05D14936D8)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/1H1lqBKfS2O15Z5oLc8zMg/en-us_image_0000002828669489.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A1339CD4480AFDD5096408D8E9307A8A85C60E573248429D6E5DF3D9FF99EF5)
7. Touch Start Migrate to simulate data migration. The data optimization page is displayed, on which there is a data migration progress bar for users to view the application data migration progress.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/kVaKruM3QPSKmCJ335d3kw/en-us_image_0000002828549561.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=1FD6A555F7A0E51CC5A85A4302A043657E880823AF3718A1BEDD290B9EF4F664) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/wVKZJKjeSUqCB6AgVzaiVg/en-us_image_0000002800269606.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD7A5300F0C0A6B7598CEECF638E39464256119213AC47F59B3CB20D8DF62DB0)
8. After the application data migration is complete, Optimization complete is displayed above the data migration progress bar, and the progress reaches 100%. If the data migration is successful, no error message is displayed. Touch Complete to switch back to the home page of MigrateTool. The detailed migration information is displayed in the Migration log area. The result field indicates the data migration result, and the costTime field indicates the data migration duration (unit: ms).
  NOTE
  1. If the data migration is successful, the backup and restore framework is successfully connected and the APK application data is successfully migrated to the specified directory required by the backup and restore framework. Developers need to obtain data from the sandbox of the app and parse the data to determine whether the app adapts to the backup and restore framework.
  2. The maximum data migration duration of a single application is set to 15 minutes. The data migration task fails if it takes more than 15 minutes. Developers need to optimize the code implementation of BackupExtensionAbility to complete app data migration within 15 minutes.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/St1K516oTGW8W4aBEUfhYg/en-us_image_0000002800109670.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=1AC309357E55D0BAF1E0BFE0F1F5BADA7797A1E14D754F0D5A4BDB99F0B8979F) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/xYSqyQqDSDSzWxrT8sizyQ/en-us_image_0000002828549563.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D068038B36296BCCF7459F1E45E41BA88D8814BA869F3F9EB74AA8FD9BF9C2C)
9. If the data migration fails, Failed (Reinstallation required) is displayed above the application icon. Touch Complete to switch back to the home page of MigrateTool. The detailed migration information is displayed in the Migration log area. The result field indicates the data migration result, and the costTime field indicates the data migration duration (unit: ms).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/DMeDV9mkRkWZh1JetDL3lw/en-us_image_0000002828669491.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=93A6B30D1E11727E395CE6F64BE0254BE9AEFFE522405DF03F75B29F654CD2BD) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/VhBBDHtJSvmKYe27eg24qQ/en-us_image_0000002800269608.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=07BA30C411BA1210F9432CE41002CCCE18A39DA322E5077BF26DA131CBF012D8)
