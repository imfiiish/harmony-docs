---
title: "可视化工具"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-visualization-tool-usage
fileName: cannkit-visualization-tool-usage
lang: cn
section: "指南与API参考 > 指南 > AI > CANN Kit（CANN异构计算框架服务） > 附录"
updated: "2026-11-30 07:04:05"
---
# 可视化工具

#### 概述

[Netron](https://github.com/lutzroeder/netron/tags)是一个神经网络模型可视化工具，支持许多主流AI框架模型的可视化。[Netron](https://github.com/lutzroeder/netron/tags) 5.1.6版本开始支持.om模型可视化。如下图所示，使用Netron工具加载.om模型后，可以展示模型的拓扑结构、图、节点的信息等。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/6SO7EAWES0eCdx4WyFdRUA/zh-cn_image_0000002826513071.png?HW-CC-KV=V1&HW-CC-Date=20261205T121216Z&HW-CC-Expire=31536000000&HW-CC-Sign=44EE51154838059C950C613688A8DAB79E7281B4565F1F4962B78137CAB43945)

#### 功能描述

- 支持加载.om模型。
- 支持展示拓扑结构和数据流shape。
- 支持查看模型的format、input和output等参数。
- 支持查看编译后模型的子图和算子设备信息。
- 支持查看节点的NODE PROPERTIES、ATTRIBUTES、INPUTS和OUTPUTS等信息。
- 支持保存可视化结果导出为图片。

#### 使用可视化工具

#### 安装工具

1. 下载最新的[Netron](https://github.com/lutzroeder/netron/tags)。
2. 安装Netron。
  - macOS: 下载.dmg文件或者执行brew cask install netron。
  - Linux: 下载.AppImage文件或者执行snap install netron。
  - Windows: 下载.exe文件或者执行winget install netron。
  - Python服务器：执行pip install netron安装Netron，然后通过netron [FILE]或netron.start('[FILE]')加载模型。
  - 浏览器：无需安装，直接打开网页端Netron可使用。
3. 安装完成后，将模型拖入窗口即可打开。

#### 查看子图

对于编译后有子图的模型，可按照如下操作查看。

1. 将编译后的模型拖入[Netron](https://netron.app/)工具，即可打开。
2. 点击子图节点，在右侧查找"ATTRIBUTES->subgraph"，点击"subgraph"的属性值。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/T2mlQlv1QCe1QxRAf9U7lQ/zh-cn_image_0000002798153072.png?HW-CC-KV=V1&HW-CC-Date=20261205T121216Z&HW-CC-Expire=31536000000&HW-CC-Sign=D28B81C5BCE6986416DFB52A79DE6BE85DD081B7903763C4697447FB694F9F9A)
3. 查看子图节点的NODE PROPERTIES、ATTRIBUTES、INPUTS和OUTPUTS等信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/7g0_R6W4QCqTOXNBDgfaaA/zh-cn_image_0000002797993144.png?HW-CC-KV=V1&HW-CC-Date=20261205T121216Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC4828B2D7F914F5A975C376EF9F9A5ACF22E9D3716A38640962DE02C74FE773)
4. 点击左上角箭头，返回主图。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/A46aZUtrQYqXqLsSq223wA/zh-cn_image_0000002826633013.png?HW-CC-KV=V1&HW-CC-Date=20261205T121216Z&HW-CC-Expire=31536000000&HW-CC-Sign=4515FC7C6BE65BAFEF4CB5E4430FA4003B18FFC60EE16D5ED6AFB4DA39A4A2D6)
