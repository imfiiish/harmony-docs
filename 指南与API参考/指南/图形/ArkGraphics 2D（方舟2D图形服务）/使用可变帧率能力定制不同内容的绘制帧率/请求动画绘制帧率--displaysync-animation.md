---
title: "请求动画绘制帧率"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/displaysync-animation
fileName: displaysync-animation
lang: cn
section: "指南与API参考 > 指南 > 图形 > ArkGraphics 2D（方舟2D图形服务） > 使用可变帧率能力定制不同内容的绘制帧率"
updated: "2026-11-30 07:04:55"
---
# 请求动画绘制帧率

在应用开发中，[属性动画](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-animatorproperty)和[显式动画](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-explicit-animation)能够使用可选参数[ExpectedFrameRateRange](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-explicit-animation#expectedframeraterange11)，为不同的动画配置不同的期望绘制帧率。

#### 请求属性动画的绘制帧率

定义文本组件的属性动画，请求绘制帧率为60，范例如下：

```
Text('60')
  // ...
  .animation({
    duration: 1200,
    iterations: 10,
    // ...
    expectedFrameRateRange: {
      expected: 60,
      min: 0,
      max: 120,
    },
  })
```

#### 请求显式动画的绘制帧率

定义按钮组件的显式动画，请求绘制帧率为30，范例如下：

```
Button('Start')
  // ...
  .onClick(() => {
    // ...

    this.uiContext?.animateTo({
      duration: 1200,
      iterations: 10,
      // ...
      expectedFrameRateRange: {
        expected: 30,
        min: 0,
        max: 120,
      },
    }, () => {
      // ...
    })

    // ...
  })
```
