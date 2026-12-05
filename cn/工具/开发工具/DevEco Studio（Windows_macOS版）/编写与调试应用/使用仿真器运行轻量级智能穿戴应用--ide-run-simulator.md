---
title: "使用仿真器运行轻量级智能穿戴应用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-run-simulator
fileName: ide-run-simulator
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用"
updated: "2026-11-28 01:32:30"
---
# 使用仿真器运行轻量级智能穿戴应用

DevEco Studio提供的**Simulator**可以运行和调试Lite Wearable设备上的HarmonyOS应用，兼容签名与不签名两种类型的HAP。

#### 操作步骤

1. 在DevEco Studio右上角的设备框中选择Huawei Lite Wearable Simulator。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/jMCbs4cLQU-J9Oq8M2Hb8A/zh-cn_image_0000002821822589.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B9908AE728DA0B5E800FB7B7D9068E77B180998194F0BE9F03AAE10C78AD1DA)
2. 点击Run ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/934oxaQDTdGK-tb8bIIPOg/zh-cn_image_0000002792862698.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2E26CA2BF4EBB62A63E26B55D960D6858BB0BF943E11FDB114710FCED881D8E)或Debug ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/6WUM2sq1QKa97OmiHpfhJA/zh-cn_image_0000002792862688.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F21DDEBFE6B4801C9E7509E409FDC2C5D416B572A6C4285B05A521843143741)按钮，在弹框中选择设备形状和分辨率，点击OK按钮，开始运行或调试应用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/RH29jBaIRwSelO3G2I5wuQ/zh-cn_image_0000002793022652.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CC1530E857FDD00968369C97E045A3EB2B0BDE3DD2F5A1BD878287D1F033932)
3. DevEco Studio会启动编译构建和安装，完成后应用即可运行在Simulator上。

#### 功能介绍

在Simulator界面中，点击设备上方的**More**可展开更多功能。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/FuZdKdkYSG-JCM5AIsbdCQ/zh-cn_image_0000002793022658.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=90E61D2078C54DC3A2A389C1868D5191A0450573BAEFAB67830B865273F9414E)

#### 屏幕

- Turn screen on：控制屏幕开关。
- Keep screen on：控制屏幕是否保持常亮状态。关闭开关时，息屏计时结束后，屏幕自动关闭，同时Turn screen on开关自动关闭。开启屏幕后，打开Keep screen on开关才能使屏幕常亮。
- Brightness adjustment mode：调节屏幕亮度。
  - Manual：手动调节，可拖动滑动条，或直接输入亮度。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/Nt_EpHArRhGzJd6wHxroJg/zh-cn_image_0000002821742603.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=2998EF1E1BA9017942CF5322ABB110248F1D4332D01C5AC5198F860BDE4AFCD5)
  - Automatic：自动调节。
- Resolution：运行/调试模式下暂不支持调整分辨率，如需调整，请停止运行后，按照操作步骤选择分辨率。

#### 传感器

仿真器提供了虚拟传感器来模拟硬件传感器的能力。在该界面，您可以调节不同的传感器来测试您的应用，使用[@system.sensor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-system-sensor)模块监听传感器值的变化，使用[@system.geolocation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-system-location)模块监听地理位置的变化。仿真器提供以下虚拟传感器：

- On-body status：传感器所在设备穿戴状态，包括已穿戴和未穿戴。
- Barometer：气压传感器用于测量环境气压，单位为Pa。
- Heart rate：心率传感器用于测量心率数值，拖动滑动条，或直接输入心率大小。
- Step count：计步传感器用于统计行走步数，拖动滑动条，或直接输入步数。
- Geographic location：输入经度、纬度，模拟设备所处的地理位置。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/gXrhbVpGSzSX4LBsxTSh3Q/zh-cn_image_0000002792862692.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F0990F849F7E56F5FE78EC815998DE392274A42B2092F1188E58CF5F4844B0F)

#### 电池

您可以通过仿真器模拟不同的电池状态，包括以下三种充电状态，也可以手动输入或拖动滑动条来改变电量大小。在应用中，您可以通过

@system.battery

模块查询仿真器的剩余电量以及充电状态。

- Not charging：未充电。
- Charging：正在充电。
- Wireless charging：无线充电。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/lXv5Vi01TxONFQsTjmmGNw/zh-cn_image_0000002821822591.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=118517DE574C7849234BDAD74AC7128CD450A495A71C713090F58EFF91599683)

#### 设备设置

您可以更改设备的语言和地区，当前仅运行模式可以更改，调试模式暂不支持。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/ADkfWtA6TGK5-SGyB6kyWQ/zh-cn_image_0000002792862686.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=35161FAE0059A1D08080CBDE5898A39D005E27BCA0CE38B22F0E0B68FD2326F7)

#### 调试

- Screen coordinate system：开启屏幕坐标系后，将光标移动到表盘上时，会显示屏幕坐标。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/8QzrF1rPQZuxqqAxvMHDjg/zh-cn_image_0000002821822601.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=0385D6D65B1FCA471B36F9311C2BEFFF6A37989EDB3AAB1ACE0611188549FC3F)
- Show device mask：关闭开关后，表盘周围的表冠颜色淡化。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/xvAgYYvlT0mWtuhr5HS_bg/zh-cn_image_0000002821822597.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D81B0F22D8879E90A2F7C28BA7D695EECAFA5D2AA5A7488F55ACD2514FC1F90)
