---
title: "Running an Atomic Service on a Real Device"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/run-atomic-service
fileName: run-atomic-service
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Developing Your First Atomic Service"
updated: "2026-11-19 02:50:11"
---
# Running an Atomic Service on a Real Device

1. Connect a real device to a computer. For details, see [Running Your App/Service](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-device).
2. Choose **File** > **Project Structure...**. On the **SigningConfigs** tab of **Project**, select **Support HarmonyOS** and **Automatically generate signature**, click **Sign In**, and sign in with your HUAWEI ID. Wait until the automatic signing is complete, and click **OK**
  During automatic signing, the validity of the app ID and bundle name is verified. If an error is reported, rectify the fault in time. The automatic signing function is unavailable in guest mode.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/Jcd6LCPSS26X4OSoxcnlGQ/en-us_image_0000002714524592.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=D16E62FE47B8438456A6B6249EB8A058E36D37C33C20089D7CE8B025BA608D17)
3. On the toolbar in the upper right corner of the editing window, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/xboSoGg0TbarrJ0dLKv-tQ/en-us_image_0000002743963531.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8C160798FE07BD4E5441ECE8A9CEB09BCB8A17474D472E8EEC05E94797A808D) to run the project. The figure below shows the effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/grgKEjvpRfuMvLxKVLzxAA/en-us_image_0000002714364632.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=E04487E47C432AA9609A54F06489197A6FD40F6F64EECCE0E152BAB62828838C)
4. Add the atomic service widget to the home screen for the quick access.
  - Pinch together two fingers on the home screen to access the Home screen editor.
  - Touch Service Widget at the bottom.
  - On the widget adding page, select the widget to be added to the home screen and touch Add to Desktop.
  After the widget is added, you can test the animation of the atomic service widget on the real device or touch a blank area on the widget to test the function of starting the atomic service page.
5. Start the atomic service page for testing.
  You can use the [Ability Assistant](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/aa-tool) to launch the atomic service page.
  ```
  hdc shell aa start -a EntryAbility -b bundle name of the atomic service
  ```

Congratulations! You have successfully run your first atomic service.
