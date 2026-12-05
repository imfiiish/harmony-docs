---
title: "Component窗口"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/pgd-tool-window-component-0000002494360504
fileName: pgd-tool-window-component-0000002494360504
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 花瓣游戏数据驱动（PGD） > PGD辅助工具操作指导 > Relationship Window（底层结构可视化工具） > 功能详解"
updated: "2026-10-26 08:59:29"
---
# Component窗口

#### 功能介绍

Component窗口支持展示工程中所定义组件在被选World下的实时信息。

组件范围包含Component/Tag，当前版本暂不支持SharedComponent的展示。

#### 界面布局

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/SlCMpmGuS-O77w80lLdHvQ/zh-cn_image_0000002494381806.png?HW-CC-KV=V1&HW-CC-Date=20261205T121337Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E8FFCECD4250012B8A7A77B18FB8FE87407185CC5E82AC17C8620CFA77357D6)

| 界面 | 说明 |
| --- | --- |
| 组件类型 | 组件类名。 点击组件类名右侧的“跳转代码”按钮，跳转至代码定义的脚本，一键快速查看逻辑实现。 |
| 相关实体数量 | 当前挂载了该组件的Entity数量。 |
| 处理系统数量 | 当前在读写该组件的System数量。 |

#### 交互操作

- 点击列表行：展开详情面板。
- 处理该组件的系统：展示所有依赖此组件的系统。
- 相关实体：展示所有持有该组件的Entity实例。
