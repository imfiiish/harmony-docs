---
title: "设备投屏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-screen-mirroring
fileName: ide-screen-mirroring
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试"
updated: "2026-11-28 01:33:33"
---
# 设备投屏

从26.0.0版本开始，新增设备投屏功能，支持对已连接的设备进行投屏操作，方便查看设备屏幕内容并进行设备操控，提升开发调试效率。

#### 使用约束

- 仅支持HarmonyOS设备（穿戴设备除外），并且已通过USB或Wi-Fi连接设备。
- 该功能仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）。

#### 操作步骤

1. 在DevEco Studio下方点击Screen Mirroring，或点击菜单栏View > Tool Windows > Screen Mirroring，打开设备投屏窗口。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/9pXTaOMJQ7658NH02cMmRA/zh-cn_image_0000002793023068.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=821223A733B0ABE7C252DEB0EE7F91EC9C4FFE623F2C64B8D2028CECA54313C0)
2. 从设备下拉列表中选择设备（设备需已连接），点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/r2fMxfcEQDybNkivYQC_qQ/zh-cn_image_0000002793023076.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7A9924045C3F798A0A587DAC5E004075BA4C5B0F3B04F08A2FD93DF9E06AAC4)按钮开始投屏。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/Y6Qdy-_GRw6gBupPjJzCNA/zh-cn_image_0000002792863096.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=2680C286FBD9F696235308104280ABD830343FCCEEAC557308145C01CD14E620)
3. 设备投屏后，支持对设备进行如下操作：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/zhPFeHtXT9-WBot2kH2KIw/zh-cn_image_0000002793023056.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EB9FAB3607ACF18DA3F2E6F4FD177CD3E4DE6E28E0BFA2EE4A8EEE410DC932B)：停止投屏。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/ntLuZZ-5RyyPMmcKNOT1hg/zh-cn_image_0000002821743005.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8005198B564B7AFD009207DDD770AF8314212F01C364592FE3AD7114B59246DF)：刷新重连设备。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/ctbZ9_wsQgCQhidWyCgJKg/zh-cn_image_0000002821823013.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=B400B625D20B5BDCD0E1DD909C4E8D017C811117092ACF6CB017467547495220)：对应设备返回键，返回上一屏幕或退出应用等。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/X280e17HT3KiMnXmwvwukA/zh-cn_image_0000002792863108.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BDF96451241202E98486C5FE75E54B052108DA3EEFE9B7FA6AE86B873D42072)：查看最近使用的应用列表。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/vxdVJSC8RL2G6AAsJlyCCQ/zh-cn_image_0000002792863104.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=D18E3E382D454D278B8FBF6EBC9BFEA5110191300604BCDB06ED4EE754063FFC)：对应Home键，返回主屏幕。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/IAXAeKYHRnm19PgrxIGCRg/zh-cn_image_0000002821743019.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=74244A355844ED0D425AACEE9A2E8333268192AEF85DC55985452F413206F2EC)：对应电源键，可以锁屏和亮屏。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/4XctJqY8QrC0aii1_wnbGw/zh-cn_image_0000002821823017.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC95FC426186A99C6F3BCCA0860B64F650C78D609D67CB536EB4F55AA99A6F14)：屏幕点击模式，默认为鼠标模式，点击按钮后切换为触摸屏模式，同时图标切换为![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/r03DDDjeRzqL8ZjV5T8lyQ/zh-cn_image_0000002793023062.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=80B3773822833A60208051A4F24816DFE0503A63B5BDABFA05A7503B236ACA4C)。
4. 支持使用鼠标操控屏幕、使用键盘输入等，具体参考下文介绍。

#### 操控屏幕

支持使用鼠标来模拟手指/鼠标与设备屏幕界面进行交互的场景。

| 常用操作 | 描述 |
| --- | --- |
| 单击屏幕 | 单击鼠标左键可以模拟点击操作，如点击应用图标等。 |
| 双击屏幕 | 双击鼠标左键可以模拟在2in1设备上的双击操作，如双击应用图标等。 |
| 单击/长按右键 | 单击/长按鼠标右键可以弹出菜单，操作方式和设备上弹出菜单的方式一致，例如设备上是通过长按弹出菜单的，在投屏中也通过长按鼠标右键弹出菜单。 |
| 拖动项目 | 长按鼠标左键可以模拟长按操作，例如长按图标进行拖动。 |
| 滑动屏幕 | 按下鼠标左键并滑动可以模拟滑动操作，鼠标模式下可用于选择文本等，触摸屏模式下可用于滚动列表、翻页等。 |

#### 使用键盘输入

鼠标点击输入框，可以使用计算机键盘输入字符到设备上。

#### 安装应用和上传文件

通过拖拽文件可以安装应用和上传文件到设备上。

- 安装应用：拖拽HAP/HSP包会自动安装到设备上，支持一次性拖拽安装多个HAP/HSP包。
- 上传文件：支持将本地文件上传到设备中，只需将文件拖拽到屏幕即可。支持批量上传，上传的文件存放在设备的/storage/media/100/local/files/Docs/Download/目录下，同名文件会覆盖，如果文件总大小过大（10G以上）可能会上传失败。上传文件后，可以在设备的文件管理 > 我的手机 > 下载中查看。
