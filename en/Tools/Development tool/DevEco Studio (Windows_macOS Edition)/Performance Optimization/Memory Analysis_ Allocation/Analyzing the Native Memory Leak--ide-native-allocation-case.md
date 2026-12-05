---
title: "Analyzing the Native Memory Leak"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-native-allocation-case
fileName: ide-native-allocation-case
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization > Memory Analysis: Allocation"
updated: "2026-12-03 06:51:04"
---
# Analyzing the Native Memory Leak

This section describes how to identify native memory leaks in an app.

For versions earlier than [6.1.0(23) Beta1](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/overview-610#section174491130173414), use the Native Allocation lane to locate the cause of native memory leaks.

For [6.1.0(23) Beta1](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/overview-610#section174491130173414) and later versions, use the All Heap lane to locate the cause of native memory leaks.

#### Identifying Memory Issues

1. Use the [real-time monitoring feature](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/realtime-monitor) to monitor the app's memory resources. Operate the app and observe changes in the Memory lane during execution.
  If memory usage remains stable or returns to a normal level after a temporary increase, the app likely does not have a memory leak. Conversely, if memory usage continues to increase without returning to a normal level, or grows significantly beyond expectations, a memory leak is probable.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/6BuuQs0lQNCDVERcIb5ULQ/en-us_image_0000002792862588.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F693FFA3B7079660B7513593A05876447CAC2A7C4F502E16A40760A6F242FAD)
2. Once a potential memory issue is identified, perform [deep recording](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/deep-recording) to capture detailed memory data of the app in the problematic scenario, so as to preliminarily locate the issue. You can use either the Allocation or Snapshot template in the Memory lane for recording.
3. Create an analysis task (taking the Allocation template as an example), and then deselect all lanes except the Memory lane to record only data in the Memory lane.
  Other lanes will capture data such as memory allocation and memory objects. To avoid extra overhead and impact on analysis, you are advised to exclude these lanes from recording.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/fLcF714IT7Cyr75mCU9CyQ/en-us_image_0000002792862580.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=FEB1DCED3AD353A9D86A37270A01FB3383EA12A729315A9AB22000DBBFB88E17)
4. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/CvZ7Q1IBQ7-_qBJkJa_BWg/en-us_image_0000002821822489.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5DD3CF93852A129E7E6CC0455BD8D38CAA998F830307A060067366498164CDE) to start recording.
5. During recording, continuously perform app operations in the suspected scenario to help reproduce the issue.
6. To stop recording, click the stop or pause button, as shown in the figure below.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/cH8bWoovR6u-qZtg5BD8bA/en-us_image_0000002821742497.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B5E800BC648742A5E75235783A8CE3A7216355982E39D48AF28167CE50DCD19)
7. After the recording is complete, expand the Memory lane. **Native Heap** refers to native memory, which mainly includes memory allocated via native APIs and heap memory requested in native code (typically C/C++). This memory must be manually managed by developers.
  A significant rise in **Native Heap** may indicate a native memory leak. In this case, you can use the [Allocation template](#section776643810160) for further analysis.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/AK6nMByvRV68SZZCHWTFIQ/en-us_image_0000002793022552.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=47034CD904F2C5EC63F80F973CE44CAFD1A1D3D87F4F611B5D1D8400738B17FF)

#### Using the Allocation Template for Analysis (for DevEco Studio 6.1.0 Beta1 or Later)

#### Recording Data with the Template

1. Connect the device and click the app selection box to select the target app. Select the **Allocation** template, and click **Create Session** or double-click the **Allocation** icon to create an allocation session.
2. Click the triangle button to start recording.
  To analyze the launch memory, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/KgZJuwRfTqO71mWl64Phfg/en-us_image_0000002821822475.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=81A59AF171756E5B5C607AB2EFEC80C5F98A92C40917A435C3080A7404A0E441) next to the allocation task.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/yVIBQkYIRsm0NXPrnlfFGg/en-us_image_0000002821822471.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9FE5D895B1D9DD986DFE1B8A254D91D65C52E3D23D1061D5D7C8226ADD9E187)
3. Operate the app to reproduce the issue. After the issue is reproduced, click the square button in the following figure or the stop button on the left to stop recording.
  By default, the statistics mode is used for data collection, where the tool delivers better collection performance and lower load.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/Ft9syi3TQouFI3niCIO80w/en-us_image_0000002821742485.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=B93A8866E9B6907E5CC52296C442F621D21F315AC64C902C7239DE9BB9515DA9)

#### Analyzing Native Data

1. Drag to select the Native Heap sub-lane in All Heap.

1. On the **Statistics** tab page in the details area, select **Created & Existing**.
  - All Allocations: indicates all memory allocation information within the selected time range.
  - Created & Existing: indicates the memory that is allocated after the start of the selected range and not released before the end of the selected range. This option is selected by default.
  - Created & Released: indicates the memory that is allocated after the start of the selected range and released before the end of the selected range.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/AlcbXaaJRjKx9dNWPeoVbA/en-us_image_0000002793022542.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=947EB210304374C61A2D8C3BF75B70B4061D4FEF6C023717A19F156EA38C4E7D)
2. Switch to the **Call Trees** tab, which displays detailed information about the memory allocation stack.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/TikBKE8DQq2KmJzCWhWxzA/en-us_image_0000002821742491.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=C76864A19925872CFFA54356F7324E14DC19EE0E5A506926A29DB2544211B6FC)
3. Prioritize searching the memory allocation stack information for symbol names that are strongly related to the service code. These symbol names will appear in a bright color in the **Category** column. As shown in the figure above, the main leak sources lie on the service code. Conduct analysis based on the service code.
  - In the Category column, the bright color indicates the developer call stack, and the gray color indicates the system call stack.
  - Stack frames are predominantly native stacks. To facilitate the analysis of native function hotspots, the tool supports symbol importing. To inspect related stack details, import symbol-bearing .so libraries matching the corresponding version. For details, see Offline Symbol Parsing.

#### Using the Allocation Template for Analysis (for Versions Earlier Than DevEco Studio 6.1.0 Beta1)

#### Recording Data with the Allocation Template

1. Connect the device and click the app selection box to select the target app. Select the **Allocation** template, and click **Create Session** or double-click the **Allocation** icon to create an allocation session.
2. Click the triangle button to start recording.
  To analyze the launch memory, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/tzTYUeK2Qa2WzA7sZWA8bw/en-us_image_0000002792862570.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=7308757EA792023F9B01F383208DCA5739333CE3546BB841D15418D303C7E75A) next to the allocation task.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/-iH_hpKATUK9jHSo2hRggQ/en-us_image_0000002792862568.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=B06FC350949E879DC971FBACFE68551A9B404BEF753CAB2991CC34F2796BD186)
3. Operate the app to reproduce the issue. After the issue is reproduced, click the square button in the following figure or the stop button on the left to stop recording.
  By default, the statistics mode is used for data collection, where the tool delivers better collection performance and lower load.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/byaqTuZCRn6C7RernJtZGA/en-us_image_0000002792862576.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D254FC23D077A096EF4C98CE048A9AC953FC47E3082CCB016689464536C967B)

#### Analyzing Native Data

1. Select the Native Allocation lane or sub-lane. The All Heap and All Anonymous VM sub-lanes indicate the memory allocated by the **malloc** and **mmap** functions, respectively.

1. On the **Statistics** tab page in the details area, select **Created & Existing**.
  - All Allocations: indicates all memory allocation information within the selected time range.
  - Created & Existing: indicates the memory that is allocated after the start of the selected range and not released before the end of the selected range.
  - Created & Released: indicates the memory that is allocated after the start of the selected range and released before the end of the selected range.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/3MOEscWgQxyKxzexIoW9WA/en-us_image_0000002821742489.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4DC0D5916617D4C9B1ADE745E7A43AA9D91D07D51975022DFB6CA827C38BC0A)
2. Switch to the **Call Trees** tab and select **Created & Existing** to view detailed memory allocation stack information.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/lINzylflRlSA26DuW63Bqw/en-us_image_0000002792862582.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D9FAD291475CC797005464EC8ADCB43FFC29A470E1323385B584350259DB7A4)
3. Prioritize searching the memory allocation stack information for symbol names that are strongly related to the service code. These symbol names will appear in a bright color in the **Category** column. As shown in the figure above, the main leak sources lie on the service code. Conduct analysis based on the service code.
  - In the Category column, the bright color indicates the developer call stack, and the gray color indicates the system call stack.
  - Most of the stack frames are native stacks. Except for the .so files compiled by the app and .so files containing the API information, the other system libraries display only the .so library and function offset information. To view this information, import the .so library with symbols of the corresponding version. For details, see Offline Symbol Parsing.

For more common memory leak scenarios and native memory leak analysis cases, see [Fast Locating Native Memory Leaks in the Development State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-native-leak-in-develop).
