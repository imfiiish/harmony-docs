---
title: "Visualizing Call Stacks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-native-parallel-stacks
fileName: ide-debug-native-parallel-stacks
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging > Native Code Debugging"
updated: "2026-12-03 06:51:48"
---
# Visualizing Call Stacks

In the native code debugging window, click **Layout Settings** ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/NVsew4d_QBSn5Ywb_uwiuQ/en-us_image_0000002821823051.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=048A6B0F86B5B8D1C473329FAF08DA6EB3A2C5E9196E13C553DBECDDEA8D3F62) and select **Parallel Stacks** to open the **Parallel Stacks** pane.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/f52ljOaJTT-5UhcF1-m-XQ/en-us_image_0000002821743049.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B451B28CFC9111B1D543E77F4C3D300496D162472460261A62C186AE16A34B1)

When an app is paused, the **Parallel Stacks** pane can display the call stack information of multiple threads and merge duplicate call stacks, which helps you better understand the concurrent execution of the app and identify potential multi-thread issues.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/V7_riVFdRXCuz2gob-e3Hw/en-us_image_0000002821823047.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A79C16ED115DE00C8755A2D208C4C2DC61EE47B5880969E5A7BE678EB46FAD8)

#### Switching Call Stacks

You can double-click a call stack in **Parallel Stack** to go to the stack, and view the stack information such as variables.

#### Viewing Thread Information

You can move the cursor to the position where multiple threads are merged to view the detailed information about these threads.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/bQ7TxkVFQryWAtWRlbB93Q/en-us_image_0000002793023100.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=C64FDCD0846611D44CC8D96AEB3B96B5D686CD8757233158C8384242FE412389)
