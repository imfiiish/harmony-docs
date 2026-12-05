---
title: "Viewing Memory Information"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-native-memory-view
fileName: ide-debug-native-memory-view
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging > Native Code Debugging"
updated: "2026-12-03 06:51:47"
---
# Viewing Memory Information

To open the **Memory View** pane, click **Layout Settings** and select **Memory View** in the native code debugging window.

#### Viewing Address Memory

To view the memory of an address, enter the address in the text box after **Go to** in **Memory View**, and click **View**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/QI6WXeJeRXGek7-oAvymMg/en-us_image_0000002821743437.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=77D7E69EB9AF84AA72E7BFC8710EE8B5FEED0F2A2E57F90C2B9393259553B62C)

Click **Settings** to set the number base (**Byte Format**), offset (**Offset**), and the number of memory bytes (**Size**) to display.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/CrNYImK_Rj2MPUDMYHT16A/en-us_image_0000002793023500.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6AC3804B101505509A8E6BF1A612E8FC75EEA0E2112223BFE255E504AA22542)

#### Converting Memory

To convert the value of a memory cell, click the memory cell. The value will be automatically converted into different types of values on the right. You can also press and drag to select multiple memory cells to display the ASCII code conversion result of the selected memory cells.

#### Viewing Variable Memory

In the **Variables** pane, right-click a variable and choose **Inspect Memory** from the shortcut menu. The **Memory View** is displayed, showing the memory information about the variable address.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/zzUqoMgESRm9RPEDhc3fiA/en-us_image_0000002792863528.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A93113839C4A2CF8C71E4617FC9EE71B59848E07CCE79F6828B6D8FD0456B4B)

#### Modifying Memory Content

Double-click a memory cell and enter a new value to modify the memory content at the corresponding address. Alternatively, enter a value in the data conversion result box on the right to modify the memory content for the length of the corresponding data type.
