---
title: "运行工程到本地模拟器，提示“Failed to get the device apiVersion”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-running-5
fileName: faqs-app-running-5
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用运行"
updated: "2026-10-27 03:14:38"
---
# 运行工程到本地模拟器，提示“Failed to get the device apiVersion”

**问题现象**

本地模拟器启动后，运行工程到模拟器，提示“Failed to get the device apiVersion”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/BwR9O1NtT32WIrTO4GL7iQ/zh-cn_image_0000002654798111.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2D87B4CAFD10EA8522253CF0DB0E011F119B3B4F1632A37690271CB1CFC687B)

**解决措施**

可以通过以下方法重新运行工程：

- 在Local Emulator的设备列表窗口，点击“Wipe User Data”清除模拟器数据，然后重新启动模拟器并运行工程。
- 打开命令行工具，进入HarmonyOS SDK安装目录下的 `default/base/toolchains` 路径，执行以下命令重启 hdc server：
  ```
  ./hdc kill -r
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/BLdV_VsDQ7exSsHT_e2pDA/zh-cn_image_0000002624638658.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=4DC232D6CDBDE718465A9BA37B162578081B5232241F5A002C85FEFFF6A1A859)
