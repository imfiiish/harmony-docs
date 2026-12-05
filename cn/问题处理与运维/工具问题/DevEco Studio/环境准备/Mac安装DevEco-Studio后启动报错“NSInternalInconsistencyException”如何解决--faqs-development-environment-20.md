---
title: "Mac安装DevEco-Studio后启动报错“NSInternalInconsistencyException”如何解决"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-development-environment-20
fileName: faqs-development-environment-20
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 环境准备"
updated: "2026-10-27 03:14:49"
---
# Mac安装DevEco-Studio后启动报错“NSInternalInconsistencyException”如何解决

#### 问题现象

Mac环境下，安装DevEco Studio后启动报错：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/WpSiU82MQTW68uZMaIVbWA/zh-cn_image_0000002658924269.png?HW-CC-KV=V1&HW-CC-Date=20261205T121400Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB4B34C4B604171587F2F82350E9A2078D5E08ABFA45B45A9B9DD088F82131AF)

报错信息如下图：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/XY1P2FWYQpaGUeagPQiTBg/zh-cn_image_0000002658804323.png?HW-CC-KV=V1&HW-CC-Date=20261205T121400Z&HW-CC-Expire=31536000000&HW-CC-Sign=033673A6161DACEEE4167C7021C45AC502872DA497DFB7F2DBF604230907A82C)

#### 背景知识

Mac环境下安装DevEco Studio[操作指导](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-software-install#section102166218352)。

#### 解决方案

对于启动报错可以按照如下步骤处理：

1. 找到DevEco Studio安装目录，用命令行sh bin/inspect.sh启动DevEco Studio，分析终端打印的错误日志。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/tOnlTHQFQqym0wQWMantiQ/zh-cn_image_0000002628564966.png?HW-CC-KV=V1&HW-CC-Date=20261205T121400Z&HW-CC-Expire=31536000000&HW-CC-Sign=C83284990EC25D58FA668832FBA107382CE4EF8021049C5DD4C1517F5EB10DB1)
2. 根据报错内容DEVECOSTUDIO_VM_OPTIONS = /Users/{USER_NAME}/Downloads/jihuo.live/jihuo-tool/vmoptions/devecostudio.vmoptions，可以判断启动脚本被修改了。
3. 删除启动脚本，启动脚本默认路径为“/Users/{USER_NAME}/Library/LaunchAgents/jetbrains.vmoptions.plist”，删除后重启Mac即可。

#### 总结

- 由于DevEco Studio和Jetbrains用的是相同的启动脚本，且脚本会一直沿用，如果脚本被修改，会导致不可知的问题。
- 如果运行过Jetbrains的破解软件，修改了Jetbrains启动脚本中的环境变量，会导致Java虚拟机无法启动，DevEco Studio无法打开。
