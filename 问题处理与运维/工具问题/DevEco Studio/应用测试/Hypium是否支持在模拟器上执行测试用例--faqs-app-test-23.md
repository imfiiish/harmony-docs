---
title: "Hypium是否支持在模拟器上执行测试用例"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-test-23
fileName: faqs-app-test-23
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用测试"
updated: "2026-10-27 03:14:53"
---
# Hypium是否支持在模拟器上执行测试用例

#### 问题现象

Hypium自动化的测试用例是否支持在模拟器上运行以及如何操作。

#### 背景知识

- DevEco Studio提供使用模拟器（Emulator），为开发者提供了运行和调试HarmonyOS应用/元服务的便捷方式。模拟器还原了真实设备的基本功能，如屏幕旋转、音量调节、模拟的硬件传感器和指定设备的位置等。这使得您无需拥有不同类型的物理设备，就可以在各种虚拟环境中轻松测试您的应用程序。
- DevEco Testing Hypium以下简称（Hypium）是HarmonyOS平台的UI自动化测试框架，支持开发者使用python语言为应用编写UI自动化测试脚本。

#### 解决方案

Hypium自动化测试用例支持在模拟器中运行。步骤如下：

1. 步骤一：DevEco Studio启动模拟器。
  点击菜单栏的Tools > Device Manager > Run如图：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/zCEy2FAPS12KOAs-eY-sjw/zh-cn_image_0000002658808819.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8AA98B32874E0FFD9E7CD544703D9F57D7FD4AFE7F26945B9FEC0E679C0D153)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/KVzivaURR26NhSl71C7yPA/zh-cn_image_0000002628409552.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7135AB84950E5EBF64657E909AE9F0EC65F2B9C63C05FB73FD987E6D59AEB3D)
2. 步骤二：PyCharm运行用例。
  模拟器启动后PyCharm可以查看本地模拟器已连接。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/flS6nxRLQlOsWL0l9wft1w/zh-cn_image_0000002628569450.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB226B5EC5DCC0C7712E62C82635BE47A4E3C73C01642014F423D7EA9FE91B97)
  单台设备直接执行用例正常运行成功，同时模拟器正常展示用例运行过程。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/FK5yh0ICR4uP7SUHhAN8pA/zh-cn_image_0000002658928767.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=14EB8EA58793936E10D4A33430821CB85C6565A3AD80E0364E28665D8ABA0DE2)
  多台设备需在user_config.xml指定运行设备的sn，若指定运行设备是模拟器配置如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/8yTC9h5eRhudJm-w5T7cAQ/zh-cn_image_0000002658808821.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=9BCF45683717E2B16ECF23B86BC0B01E778430D3CF0D5E0DA7F8B49FD218B462)
