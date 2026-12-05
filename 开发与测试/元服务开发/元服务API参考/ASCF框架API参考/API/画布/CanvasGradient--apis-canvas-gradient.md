---
title: "CanvasGradient"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/apis-canvas-gradient
fileName: apis-canvas-gradient
lang: cn
section: "开发与测试 > 元服务开发 > 元服务API参考 > ASCF框架API参考 > API > 画布"
updated: "2026-11-27 06:56:06"
---
# CanvasGradient

渐变对象。

#### CanvasGradient.addColorStop

CanvasGradient.addColorStop(number stop, string color)

添加颜色的渐变点。小于最小stop的部分会按最小stop的color来渲染，大于最大stop的部分会按最大stop的color来渲染。

- 使用addColorStop方法在渐变对象中添加颜色的渐变点。
- 使用setFillStyle方法将渐变对象设置为填充色。
- 使用draw方法绘制结果。

**起始版本：** 1.0.0

**参数：**

| 参数 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| stop | number | 是 | 表示渐变中开始与结束之间的位置，范围0 ~ 1。 |
| color | string | 是 | 渐变点的颜色。 |

**示例：**

```
const ctx = has.createCanvasContext('myCanvas');
// Create linear gradient
const grd = ctx.createLinearGradient(30, 10, 120, 10);
grd.addColorStop(0, 'red');
grd.addColorStop(0.2, 'white');
grd.addColorStop(0.4, 'blue');
grd.addColorStop(0.6, 'gray');
grd.addColorStop(0.8, 'green');
grd.addColorStop(1, 'black');
// Fill with gradient
ctx.setFillStyle(grd);
ctx.fillRect(10, 10, 150, 80);
ctx.draw();
```
