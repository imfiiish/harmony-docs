---
title: "System窗口"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/pgd-tool-window-system-0000002526440151
fileName: pgd-tool-window-system-0000002526440151
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 花瓣游戏数据驱动（PGD） > PGD辅助工具操作指导 > Relationship Window（底层结构可视化工具） > 功能详解"
updated: "2026-10-26 08:59:28"
---
# System窗口

#### 功能介绍

System窗口支持实时展示注册在被选World下的System信息，以及其在底层的运行状态。

若仅继承PgdSystem而未设置Query，则默认存在一个查询所有的Entity的Query。

#### 界面布局

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/55bckFWCRk2HoDuHS25v3g/zh-cn_image_0000002526447331.png?HW-CC-KV=V1&HW-CC-Date=20261205T121337Z&HW-CC-Expire=31536000000&HW-CC-Sign=CFB88599CABAEB3A0AC239F6CD17AB177539F053116FDBD48FA3D2F7C6BD520A)

| 界面 | 说明 |
| --- | --- |
| 系统 | 显示系统类名。 点击系统名称右侧的“跳转代码”按钮，跳转至代码定义的脚本，一键快速查看逻辑实现。 |
| 执行状态 | ✓ ：System当前处于启用状态。✗ ：System当前处于停止状态。 注：禁用的系统，其关联的实体列表将变灰且无法交互。 |
| 查询数量 | 该System内部定义的Query数量。 |
| 影响实体数量 | 该系统实际处理的Entity总数。 |

#### 交互操作

- 点击列表行：展开详情面板。
- 查询Query详情：展示被选System包含的所有Query条件。
- Query下的相关组件：展示对应Query依赖的组件（包含Component/Tag，当前版本暂不支持SharedComponent的展示）。
- Query下的相关实体：展示对应Query中所查询到的所有Entity列表。
