---
title: "PGD World组件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/pgd-tool-editor-world-0000002526500915
fileName: pgd-tool-editor-world-0000002526500915
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 花瓣游戏数据驱动（PGD） > PGD辅助工具操作指导 > PGD Editor（构建工具） > 功能详解"
updated: "2026-10-26 08:59:28"
---
# PGD World组件

PGD World组件为World管理模块。

通过创建该组件可以新建IECSWorld，实时显示World中的实体数量，并提供给PGD Entity等组件使用。

#### 界面布局

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/zguMj0mgSOyDRUVc2EkZlw/zh-cn_image_0000002494263456.png?HW-CC-KV=V1&HW-CC-Date=20261205T121337Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F3DE4CDFBF6E379457DB73E155B80526E77F4467B8C642CD047C5E3ECB71B48)

| 界面 | 说明 |
| --- | --- |
| Entity Count | 该World下存在的Entity数量。 新建PGD Entity组件或使用该World在运行时创建Entity时该数值会随之变化。 |

#### 创建PGD World组件

1. 在场景中新建GameObject，或选中已创建好的GameObject，进入Inspector，
2. 选择“Add Component > PGD > PGD World”，添加PGD World组件，可用于挂载至PGD Systems、PGD Spawner组件中。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/XTwUa_q4SdikIlyny4Re4w/zh-cn_image_0000002526578959.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121337Z&HW-CC-Expire=31536000000&HW-CC-Sign=C791C5A7535CE3FA891FADACE066EA18FF958E5EE79CB3B2A4E804199569A5CA)
