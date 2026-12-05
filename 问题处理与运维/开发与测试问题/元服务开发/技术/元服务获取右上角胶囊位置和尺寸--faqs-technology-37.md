---
title: "元服务获取右上角胶囊位置和尺寸"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-technology-37
fileName: faqs-technology-37
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 元服务开发 > 技术"
updated: "2026-10-27 03:14:26"
---
# 元服务获取右上角胶囊位置和尺寸

#### 问题现象

开发者需要获取元服务右上角胶囊尺寸和位置，用于页面UI设计，比如保证标题与胶囊对齐，增加引导浮层等。

#### 背景知识

[元服务UX体验标准](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/ux-standard-overview-0000002019655177)对元服务胶囊（Menubar）要求：除全屏模态弹窗场景，其他静态或第一屏界面显示时，元服务胶囊需保证显示清晰且可操作，胶囊区域无文本信息或功能控件遮挡，无热区冲突。

#### 解决方案

- 基于ArkUI开发元服务可以通过getBarRect接口获取元服务Menubar相对窗口的布局信息。
- 基于ASCF框架开发元服务可以通过has.getMenuButtonBoundingClientRect接口获取元服务Menubar相对窗口的布局信息。

#### 常见FAQ

Q：应用审核被驳回，提示：UI组件被元服务的胶囊覆盖。

A：首先需要确定UI组件是否真的被胶囊所遮挡，可以通过开发者工具观察UI组件与胶囊位置是否重叠。若遮挡，则需调整组件位置，尝试将该页面放置在[Navigation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation)容器组件中，Navigation一般情况下会自动避让系统UI。
