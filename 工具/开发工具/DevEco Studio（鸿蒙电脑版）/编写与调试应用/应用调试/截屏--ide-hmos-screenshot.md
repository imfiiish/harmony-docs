---
title: "截屏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-screenshot
fileName: ide-hmos-screenshot
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 应用调试"
updated: "2026-11-28 01:35:57"
---
# 截屏

在调试过程中，可以通过多种方式截取屏幕截图。

#### 通过DevEco Studio截屏

1. 连接真机设备。
2. 点击鸿蒙电脑DevEco Studio底部![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/Dk9SeMVOQyu46xMiZwnmaA/zh-cn_image_0000002792000896.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=D537190F2841AEBFF85187248B028E62D71472D601908320F18F911F361CB038)图标打开日志面板，选择HiLog。
3. 点击左侧工具栏中![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/IZ_aaIckSR2BpDnbMXq5yQ/zh-cn_image_0000002791840930.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=EEB4F1CEE78ED0B90EE33D329B4B2145E43B7CCA1B6C97B69B10052F907322A7)，选择保存路径后即可截取屏幕截图。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/KLNbu97QSIiVrKW_dGeGIg/zh-cn_image_0000002820720865.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDF96EC9C4B485C1C5F6F0CA3F59501BF00C1B0ABE7280CAA0DC2DC4BD818EB2)

#### 通过命令行方式截屏

hdc是可以用于调试的命令行工具，通过该工具可以实现截屏功能。更多关于命令行工具hdc的说明请参见[hdc工具使用指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hdc)。

```
hdc shell snapshot_display -f /data/local/tmp/0.jpeg  // -f参数指定图片在设备上的存储路径，如不指定，会在命令执行完成后显示图片默认存储路径。
hdc file recv /data/local/tmp/0.jpeg  // 将图片从设备发送到本地目录，本示例将图片发送到当前执行hdc命令的目录。
```
