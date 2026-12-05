---
title: "使用本地真机运行应用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-run-device
fileName: ide-hmos-run-device
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用"
updated: "2026-11-28 01:35:15"
---
# 使用本地真机运行应用

鸿蒙电脑DevEco Studio允许开发者连接本地真机运行HarmonyOS应用/元服务，可以采用USB连接方式或者无线连接方式。

Wearable设备仅支持无线连接方式（Lite Wearable设备不支持）。

#### 前提条件

- 在真机设备上查看设置 > 系统中开发者选项是否存在，如果不存在，可在设置 > *具体的设备名称*中，连续七次单击软件版本，直到提示“开启开发者选项”，点击确认开启后输入PIN码（如果已设置），设备将自动重启，请等待设备完成重启。
- 2in1设备需要确保关闭反向超级快充模式，在该模式下不支持通过USB调试设备。在2in1设备的通知中心查看提示并关闭。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/r9gYVecoQz2PusW93Q7g_w/zh-cn_image_0000002820681163.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=2247C3348E696569CECEEBCA8480C91DADB730B8158BA362066676B2D39BF496)
- 在设备运行应用/元服务需要根据配置调试签名章节，提前对应用/元服务进行签名。

#### 使用USB连接方式

1. 使用USB方式，将真机设备与2in1设备进行连接。
2. 在设置 > 系统 > 开发者选项中，打开USB调试开关（确保设备已连接USB）。
3. 在真机设备中会弹出“允许USB调试”的弹框，单击允许。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/2mYIpJD1TcOROIZqRxehTQ/zh-cn_image_0000002820681161.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=21CFEB9DD3881BD6FF176F3CB0291CF530F79C2BB8FBE0080F59822AE160449B)
4. 在界面上方选择模块后，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/9gZmUktsSi20Ve5dyLrh3Q/zh-cn_image_0000002791841226.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CB4C65B6B8B8BA691C078055CFF56BA97D1435252EA176BFBE9DF61C015F11C)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/P5U3pIGESQGs9P-OPPmkqg/zh-cn_image_0000002820721161.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=4476B0FAF72C845656570F1D9CDB0A3012462931ECA0B401E6D125E2A8C81297)
5. DevEco Studio启动HAP的编译构建和安装。安装成功后，设备会自动运行安装的HarmonyOS应用/元服务。

如果DevEco Studio无法识别到已连接的设备，可参考[真机设备识别常见问题](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/app-debugging-faq-0012)。

#### 使用无线连接方式

1. 将真机设备和PC连接到同一WLAN网络。
2. 在**设置 > 系统 >****开发者选项**中，打开**无线调试**或**通过WLAN调试**（Wearable设备）开关，并获取设备端的IP地址和端口号。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/D42cG1UbTVKIGCTrS687Gg/zh-cn_image_0000002791841228.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DAFBDA6AC3D631044B71AD9DE57561002663DFC4764A368EB3DA22C870F2546)
3. 连接设备，有两种方式。
  - 通过DevEco Studio连接。
    在设备下拉列表单击**无线连接**，按照IP:port格式输入设备的IP地址和端口号，单击**连接**按钮连接设备，连接成功后会显示在列表中，默认开启屏幕常亮。
    开启屏幕常亮后，DevEco Studio会持续向设备发送亮屏指令，使设备屏幕常亮。即使手动将设备锁屏，屏幕也会自动亮起，这是DevEco Studio为保持屏幕常亮而发送亮屏指令的正常行为。
    如需退出屏幕常亮，有以下方式：
    - 方式一：在无线连接面板中单击停止屏幕常亮。
    - 方式二：断开设备连接。
    退出后，DevEco Studio将停止发送亮屏指令，设备可正常进入休眠。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/w1dv21RbSjOTwDapzuKIxQ/zh-cn_image_0000002792001202.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C3E2C1112FC148B59B3E3854D27A32586532C69753BA77852185FCBC264506A)
  - 通过hdc连接，关于hdc工具的使用指导请参考hdc。
    ```
    hdc tconn 设备IP地址:端口号
    ```
4. 在界面上方选择模块后，单击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/6806FmnTSUC0qZyjGsgNoQ/zh-cn_image_0000002791841224.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=6940738925BDEE93D16290F8D522CE20A4CE7A9A7B95528E987D1C9029146449)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/FNvtciZ3TgO8ry1ujSQb_A/zh-cn_image_0000002820681159.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=6CBB3196585B16BD006E6EA81D3B84369060A4845304502295FEAC8B9F2D0922)
5. DevEco Studio启动HAP的编译构建和安装。安装成功后，设备会自动运行安装的HarmonyOS应用/元服务。
