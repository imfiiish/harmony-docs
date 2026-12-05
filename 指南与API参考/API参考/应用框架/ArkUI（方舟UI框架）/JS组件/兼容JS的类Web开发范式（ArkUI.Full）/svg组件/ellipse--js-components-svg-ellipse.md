---
title: "ellipse"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-svg-ellipse
fileName: js-components-svg-ellipse
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > JS组件 > 兼容JS的类Web开发范式（ArkUI.Full） > svg组件"
updated: "2026-11-30 07:23:47"
---
# ellipse

该组件从API version 7开始支持。后续版本如有新增内容，则采用上角标单独标记该内容的起始版本。

椭圆形状。

#### 权限列表

无

#### 子组件

支持[animate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-svg-animate)、[animateMotion](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-svg-animatemotion)、[animateTransform](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-svg-animatetransform)。

#### 属性

支持Svg组件[通用属性](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-svg-common-attributes)和以下属性。

| 名称 | 类型 | 默认值 | 必填 | 描述 |
| --- | --- | --- | --- | --- |
| id | string | - | 否 | 组件的唯一标识。 |
| cx | <length>\|<percentage> | 0 | 否 | 设置椭圆中心的x轴坐标。支持属性动画。 |
| cy | <length>\|<percentage> | 0 | 否 | 设置椭圆中心的y轴坐标。支持属性动画。 |
| rx | <length>\|<percentage> | 0 | 否 | 设置椭圆x轴的半径。支持属性动画。 |
| ry | <length>\|<percentage> | 0 | 否 | 设置椭圆y轴的半径。支持属性动画。 |

#### 示例

```
<!-- xxx.hml -->
<div class="container">
  <svg fill="white" width="400" height="400">
    <ellipse cx="60" cy="200" rx="50" ry="100" stroke-width="4" fill="red" stroke="blue"></ellipse>
    <ellipse cx="220" cy="200" rx="100" ry="50" stroke-width="5" stroke="red" stroke-dasharray="10 5" stroke-dashoffset="3"></ellipse>
  </svg>
</div>
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/qHfqvoGmSQGXByCqHPzOrA/zh-cn_image_0000002798154166.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=993A4DCC5064FF5BB64505F0FF2FB4B6A10922F019946E2EC2E11D4FF4EFB4EF)
