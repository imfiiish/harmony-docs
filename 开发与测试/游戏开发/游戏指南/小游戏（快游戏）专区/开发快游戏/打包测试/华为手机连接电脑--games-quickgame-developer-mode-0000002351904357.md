---
title: "华为手机连接电脑"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-developer-mode-0000002351904357
fileName: games-quickgame-developer-mode-0000002351904357
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > 开发快游戏 > 打包测试"
updated: "2026-10-29 02:18:13"
---
# 华为手机连接电脑

1. 打开手机的“设置”应用，进入“关于手机”页面。
2. 快速、连续、多次点击“软件版本”，直到提示“您正处于开发者模式！”或“您已处于开发者模式，无需进行此操作”，表示您已进入当前手机的开发者模式。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/YPRl195lRmqfnzvf9U5cVA/zh-cn_image_0000002399698997.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=363A9055176FB061E1A1DAE0D01FA7923230FB3222FC07697528713E7873C6FB)
3. 进入“设置”应用的“开发人员选项”页面后，打开“USB调试”、“连接USB时总是弹出提示”2个开关。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/MDIyKYWNTmSBXFfsnQvnuw/zh-cn_image_0000002366179214.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=D140CAF99ACDA7DF4EF89F0647BCC27FD822AAF01143D64FAFDC3B5461483A8C)
4. 在底部弹出的“是否允许USB调试？”窗口上点击“确定”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/giu1HoteTt-3RzGoHBEqrg/zh-cn_image_0000002399818929.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAB8720D19EA52B41F0D229955797BC33E878CEC90E8ED48B8A794EE24AF0D39)
5. 使用USB数据线连接手机与电脑，并在弹出的“USB连接方式”窗口上选择“传输文件”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/kY4xKPJQRCu6RNGPyahUNQ/zh-cn_image_0000002366339158.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB35CEF9170B6A887CBE0263198BB8D98B2339E5020E16E27D658BA4D4D7213F)
6. 继续在“是否允许USB调试？”窗口上点击“确定”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/JUgZ0T-CRs-hYUDs-SF3xg/zh-cn_image_0000002399699081.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=AEBC13BA366B906EF9E28B6D428242C2F94F3D13500245C2A31AB6E49D1F8C23)
7. 在Windows命令行窗口输入命令，查看设备序列号。
  若设备的系统版本为HarmonyOS 5.0及以上，请使用以下命令：
  ```
  hdc list targets
  ```
  其他系统版本请使用以下命令：
  ```
  adb devices
  ```
  若打印出设备序列号，表示手机已成功连接电脑。
  ```
  List of devices attached
  MDX***58        device
  ```
