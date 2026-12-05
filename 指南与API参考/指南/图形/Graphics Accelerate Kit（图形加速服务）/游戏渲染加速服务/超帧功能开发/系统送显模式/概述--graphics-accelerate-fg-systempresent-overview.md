---
title: "概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/graphics-accelerate-fg-systempresent-overview
fileName: graphics-accelerate-fg-systempresent-overview
lang: cn
section: "指南与API参考 > 指南 > 图形 > Graphics Accelerate Kit（图形加速服务） > 游戏渲染加速服务 > 超帧功能开发 > 系统送显模式"
updated: "2026-11-30 07:05:21"
---
# 概述

从5.1.0(18)版本开始，新增支持系统送显模式。

系统送显模式是相较于游戏送显模式，能减少开发者集成复杂度的方案。在游戏送显模式下，系统完成预测后需要游戏应用主动调用图形API来完成预测帧的送显。 系统送显模式下游戏虽仍需要触发插帧任务，但不再需要负责预测帧送显，系统会完成送显。当前系统送显模式仅支持内插模式。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/CPG4fTVlQB6r_WXN0ZsM-Q/zh-cn_image_0000002797992516.png?HW-CC-KV=V1&HW-CC-Date=20261205T121204Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4CABF6A4E97B0D03600FE6B9CE52B6A9A159A3C19E3AAF09DFDE9DF9D76EA98)
