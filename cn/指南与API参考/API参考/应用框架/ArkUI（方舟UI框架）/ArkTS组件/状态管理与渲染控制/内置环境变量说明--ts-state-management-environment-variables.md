---
title: "内置环境变量说明"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-state-management-environment-variables
fileName: ts-state-management-environment-variables
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > ArkTS组件 > 状态管理与渲染控制"
updated: "2026-11-30 07:19:06"
---
# 内置环境变量说明

本模块首批接口从API version 7开始支持，后续版本的新增接口，采用上角标单独标记接口的起始版本。

内置环境变量用于反映系统环境状态的值，开发者可通过[Environment](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-state-management#environment)查询内置环境变量（如深浅色模式、布局方向等）。

#### ColorMode

系统当前深浅色模式。

**元服务API：** 从API version 11开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

| 名称 | 值 | 说明 |
| --- | --- | --- |
| LIGHT | 0 | 浅色模式。 |
| DARK | 1 | 深色模式。 |

#### LayoutDirection

系统的布局方向类型。

**元服务API：** 从API version 11开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

| 名称 | 值 | 说明 |
| --- | --- | --- |
| LTR | 0 | 从左向右布局。 |
| RTL | 1 | 从右向左布局。 |
| Auto8+ | 2 | 自动布局，跟随系统。 |
