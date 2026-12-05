---
title: "icon"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/components-icon
fileName: components-icon
lang: cn
section: "开发与测试 > 元服务开发 > 元服务API参考 > ASCF框架API参考 > 组件 > 基础内容"
updated: "2026-11-27 06:56:03"
---
# icon

图标组件。

**起始版本：** 1.0.0

**约束与限制：**

组件属性的长度单位默认为px，支持传入单位（rpx/px）。

**属性：**

| 名称 | 类型 | 默认值 | 必填 | 描述 |
| --- | --- | --- | --- | --- |
| type | string | - | 是 | icon类型，有效值：success，success_no_circle，success_circle，safe_success，safe_warn，info，info_circle，warn，waiting，waiting_circle，circle，cancel，download，search，clear。 |
| size | number\|string | 23 | 否 | icon的大小，支持传入单位（rpx/px），默认单位：px。 |
| color | string | - | 否 | icon颜色，同CSS色值。 |

**示例：**

```
<icon class="icon-box-img" type="warn" color="#C9C9C9" size="{{100}}"/>
```
