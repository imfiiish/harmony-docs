---
title: "movable-area"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/components-movable-area
fileName: components-movable-area
lang: cn
section: "开发与测试 > 元服务开发 > 元服务API参考 > ASCF框架API参考 > 组件 > 视图容器"
updated: "2026-11-27 06:56:03"
---
# movable-area

[movable-view](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/components-movable-view)的可移动区域。

**起始版本：** 1.0.0

**约束与限制：**

movable-area必须设置width和height属性，不设置默认为10px。

**属性：**

| 名称 | 类型 | 默认值 | 必填 | 描述 |
| --- | --- | --- | --- | --- |
| scale-area | boolean | false | 否 | 当里面的movable-view设置为支持双指缩放时，设置此值可将缩放手势生效区域修改为整个movable-area。 |
