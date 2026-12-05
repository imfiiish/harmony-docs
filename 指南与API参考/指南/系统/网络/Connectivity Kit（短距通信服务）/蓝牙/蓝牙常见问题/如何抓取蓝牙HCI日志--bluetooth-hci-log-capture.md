---
title: "如何抓取蓝牙HCI日志"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/bluetooth-hci-log-capture
fileName: bluetooth-hci-log-capture
lang: cn
section: "指南与API参考 > 指南 > 系统 > 网络 > Connectivity Kit（短距通信服务） > 蓝牙 > 蓝牙常见问题"
updated: "2026-11-30 07:15:07"
---
# 如何抓取蓝牙HCI日志

#### 简介

蓝牙/全场景开发者，可以通过开发者模式，一键采集蓝牙连接HCI日志，高效完成APP连接性能调试。该功能具有以下特点：

- 一键采集：操作简单，下拉通知栏点击开发者模式卡片，点击收集按钮即可完成HCI日志采集。
- 本地管理：抓取的HCI日志保存在文件管理可访问路径下，日志文件由手机用户管理。

蓝牙HCI日志抓取功能面向开发者提供便捷高效的蓝牙HCI日志抓取能力。

开发者抓取蓝牙HCI日志功能从API版本26.0.0开始支持，目前支持Phone、Tablet。

Release版本出于数据安全与隐私保护，会屏蔽HCI日志中蓝牙报文的payload数据，仅保留Header信息，因此若HCI日志报文数据解析不完整属正常现象。

#### 操作步骤

#### 步骤一：开启开发者模式

在调测手机上进入开发者模式，开启方法请参考 **[开启开发者选项](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-developer-mode#section530763213432)**。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/cOGOO8W7RvuVGwwgwYDyVQ/zh-cn_image_0000002826631995.png?HW-CC-KV=V1&HW-CC-Date=20261205T121153Z&HW-CC-Expire=31536000000&HW-CC-Sign=F06AFF554552EFA43B7273A41B22605C66963CF2BC6415E98884C7B8BDC7FEDA)

#### 步骤二：连接蓝牙设备进行调试

开启手机蓝牙，连接需要调试的蓝牙外设，进行设备连接调试或问题复现操作。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/Q4ysnebnTl-s6aLKhc5rjw/zh-cn_image_0000002826512055.png?HW-CC-KV=V1&HW-CC-Date=20261205T121153Z&HW-CC-Expire=31536000000&HW-CC-Sign=79CD0DCDD523E81002E25EC3A63C238070F2DA0EF4A19B443864C7DEC7755E7D)

#### 步骤三：一键采集HCI日志

连接调试操作完毕后，下拉通知栏，点击**开发者模式**卡片，卡片下方会显示**收集**按钮，点击即可一键采集HCI日志。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/B-EcytUxSVuDEeiYJ9E-Tg/zh-cn_image_0000002798152056.png?HW-CC-KV=V1&HW-CC-Date=20261205T121153Z&HW-CC-Expire=31536000000&HW-CC-Sign=F602364155E4C68F3701D9639462D063EFB2CC09E487D4D112A51FC15E2AF9B2)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/Dl8K-JwzTIC-8PVjst9doA/zh-cn_image_0000002797992128.png?HW-CC-KV=V1&HW-CC-Date=20261205T121153Z&HW-CC-Expire=31536000000&HW-CC-Sign=A39C84D3CA35DF91A27A9C518B0E74BF3171F0F05C9DE37FBA41F1C89923CC2B)

点击"收集"后，系统开始采集HCI日志，采集过程约30秒，请耐心等待。

下拉通知栏的**开发者模式卡片**可以被移除，移除后将无法抓取HCI日志。若卡片已被移除，需在保证**开发者模式开启**的情况下，**重启手机**，卡片才可重新生效。请勿随意移除开发者模式卡片。

#### 步骤四：查看与导出HCI日志

采集完成后，进入手机文件管理，选择**我的手机**，点击**Documents**目录，即可找到日志压缩包

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/PLv9XsyFSyik-P34kuWHnQ/zh-cn_image_0000002826631997.png?HW-CC-KV=V1&HW-CC-Date=20261205T121153Z&HW-CC-Expire=31536000000&HW-CC-Sign=A39AC019C3EF8BCDDDCB0F26F56575A2A514FD3BF86AF113AA2DC7D6DB269AE6)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/ZZh93zPgTN-D9fPaje-2iw/zh-cn_image_0000002826512057.png?HW-CC-KV=V1&HW-CC-Date=20261205T121153Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0CE62E0324D578CACFDBC4836AAE8164CF42A5CE1240D3E0DD5F2572087CB53)

通过**华为分享**、**三方应用**等方式，将日志压缩包分享到PC侧。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/LvQ3wKBaRs6Wy6oRnGkm0w/zh-cn_image_0000002798152058.png?HW-CC-KV=V1&HW-CC-Date=20261205T121153Z&HW-CC-Expire=31536000000&HW-CC-Sign=59F2EF7A768C0804EA7508CA011BE0115AE4393587EB0EBD5346AB3C4214FA70)

抓取的HCI日志仅保存在手机本地，不自动上传，日志文件完全由手机用户管理。

#### 步骤五：在PC侧分析HCI日志

将日志压缩包从手机导出至PC后，使用蓝牙HCI日志分析工具（如Ellisys Bluetooth Analyzer、Wireshark等）打开日志文件进行分析。
