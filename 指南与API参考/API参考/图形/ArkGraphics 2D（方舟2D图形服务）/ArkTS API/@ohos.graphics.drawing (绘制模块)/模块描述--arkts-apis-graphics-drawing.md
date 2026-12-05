---
title: "模块描述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-graphics-drawing
fileName: arkts-apis-graphics-drawing
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > ArkTS API > @ohos.graphics.drawing (绘制模块)"
updated: "2026-11-30 07:15:28"
---
# 模块描述

开发者在绘制界面元素时，若ArkUI组件无法满足自定义图形需求，可使用Drawing模块实现灵活的自定义绘制效果。Drawing模块提供基础的图形绘制能力，包括绘制矩形、圆形、点、直线、自定义Path和字体等。

- 本模块首批接口从API version 11开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。
- 本模块使用屏幕物理像素单位px。
- 本模块为单线程模型策略，需要调用方自行管理线程安全和上下文状态的切换。

#### 导入模块

```
import { drawing } from '@kit.ArkGraphics2D';
```
