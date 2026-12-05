---
title: "DrawingRenderingContext绘制图像图形如何填充"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkgraphics-2d-21
fileName: faqs-arkgraphics-2d-21
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 图形开发 > 2D图形（ArkGraphics 2D）"
updated: "2026-10-27 03:02:17"
---
# DrawingRenderingContext绘制图像图形如何填充

#### 问题现象

使用DrawingRenderingContext绘制图像时，图像默认为实心黑色，如何改变绘制图像的填充颜色或边框颜色。

#### 背景知识

使用[DrawingRenderingContext](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-drawingrenderingcontext)实现在[Canvas](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-components-canvas-canvas)组件上进行图案图形绘制。

大部分的几何形状与文本均可以选择使用画笔或者使用画刷来实现绘制。使用画笔可以绘制图形框，使用画刷可以绘制实心图形，也可以结合两者绘制带描边的实心图形。

#### 解决方案

如果想要使用DrawingRenderingContext绘制非默认的实心图案，并实现自己想要的填充效果，可以通过设置Canvas的画笔（Pen）和画刷（Brush）进行图形绘制来实现填充效果。

- 绘制图形框：
  设置画笔样式，使用attachpen将画笔应用到画布绘制中，关键代码如下：
  ```
  const canvas = this.context.canvas;
  let pen = new drawing.Pen();
  pen.setColor(255, 0, 0, 0);
  pen.setStrokeWidth(4);
  canvas.attachPen(pen);
  const font = new drawing.Font();
  font.setSize(150);
  const textBlob =
    drawing.TextBlob.makeFromString('Hello World!', font, drawing.TextEncoding.TEXT_ENCODING_UTF8);
  canvas.drawTextBlob(textBlob, 200, 600);
  canvas.detachPen();
  this.context.invalidate();
  ```
  效果预览：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/PffkeVY7RxmVguBtk0m6pw/zh-cn_image_0000002628553238.png?HW-CC-KV=V1&HW-CC-Date=20261205T121445Z&HW-CC-Expire=31536000000&HW-CC-Sign=98B632D6C7A40677565FA7A7102CE86D31C8DD452F037AFAE0668FA349A95B90)
- 绘制实心图形：
  设置画刷样式，使用attachbrush将画刷应用到画布绘制中，关键代码如下：
  ```
  const canvas = this.context.canvas;
  let brush = new drawing.Brush();
  brush.setColor(255, 10, 89, 247);
  canvas.attachBrush(brush);
  canvas.drawCircle(600, 600, Math.min(400, 400) / 2);
  canvas.detachBrush();
  this.context.invalidate();
  ```
  效果预览：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/k0XlAcB6SNaTzjieSW76uA/zh-cn_image_0000002658912553.png?HW-CC-KV=V1&HW-CC-Date=20261205T121445Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C36A9250A0EA2BAFF4D6952D1AAF7443554C6EB04F519B94350229C737950B7)
- 绘制带描边的实心图形：
  绘制图案时若既要描边又要填充，可以将画笔和画刷样式都应用到画布绘制中，以绘制带描边的同心圆为示例，代码如下：
  ```
  const canvas = this.context.canvas;
  const pen = new drawing.Pen();
  pen.setColor(255, 0, 0, 0);
  pen.setStrokeWidth(4);
  canvas.attachPen(pen);
  let outBrush = new drawing.Brush();
  outBrush.setColor(255, 10, 89, 247);
  canvas.attachBrush(outBrush);
  canvas.drawCircle(600, 600, Math.max(400, 200) / 2);
  let innerBrush = new drawing.Brush();
  innerBrush.setColor(255, 241, 243, 245);
  canvas.attachBrush(innerBrush);
  canvas.drawCircle(600, 600, Math.min(400, 200) / 2);
  canvas.detachPen();
  canvas.detachBrush();
  this.context.invalidate();
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/CJQoBC0tRNWHDada28S7sw/zh-cn_image_0000002658792613.png?HW-CC-KV=V1&HW-CC-Date=20261205T121445Z&HW-CC-Expire=31536000000&HW-CC-Sign=67222AE22A027B39E713F0AAF0F53209F942131EC2DDECFD2FBC8DB711849E1A)

完整运行示例代码如下：

```
import { common2D, drawing } from '@kit.ArkGraphics2D';
import { LengthMetrics } from '@kit.ArkUI';

@Entry
@Component
struct Drawing {
  private context: DrawingRenderingContext = new DrawingRenderingContext();

  @Styles
  marginPx(){
    .width('100%')
    .height(40)
    .constraintSize({ maxWidth: '100%' })
    .margin({
      right: 16,
      left: 16
    });
  }

  build() {
    Flex({
      direction: FlexDirection.Column,
      alignItems: ItemAlign.Center,
      justifyContent: FlexAlign.Center,
      space: { main: LengthMetrics.px(16) }
    }) {
      Button('清除绘制')
        .onClick(() => {
          let color: common2D.Color = {
            alpha: 0,
            red: 0,
            green: 0,
            blue: 0
          };
          this.context.canvas.clear(color);
          this.context.invalidate();
        })
        .marginPx();
      Button('绘制图形框')
        .onClick(() => {
          const canvas = this.context.canvas;
          let pen = new drawing.Pen();
          pen.setColor(255, 0, 0, 0);
          pen.setStrokeWidth(4);
          canvas.attachPen(pen);
          const font = new drawing.Font();
          font.setSize(150);
          const textBlob =
            drawing.TextBlob.makeFromString('Hello World!', font, drawing.TextEncoding.TEXT_ENCODING_UTF8);
          canvas.drawTextBlob(textBlob, 200, 600);
          canvas.detachPen();
          this.context.invalidate();
        })
        .marginPx();
      Button('绘制实心图形')
        .onClick(() => {
          const canvas = this.context.canvas;
          let brush = new drawing.Brush();
          brush.setColor(255, 10, 89, 247);
          canvas.attachBrush(brush);
          canvas.drawCircle(600, 600, Math.min(400, 400) / 2);
          canvas.detachBrush();
          this.context.invalidate();
        })
        .marginPx();
      Button('绘制带描边的同心图形')
        .onClick(() => {
          const canvas = this.context.canvas;
          const pen = new drawing.Pen();
          pen.setColor(255, 0, 0, 0);
          pen.setStrokeWidth(4);
          canvas.attachPen(pen);
          let outBrush = new drawing.Brush();
          outBrush.setColor(255, 10, 89, 247);
          canvas.attachBrush(outBrush);
          canvas.drawCircle(600, 600, Math.max(400, 200) / 2);
          let innerBrush = new drawing.Brush();
          innerBrush.setColor(255, 241, 243, 245);
          canvas.attachBrush(innerBrush);
          canvas.drawCircle(600, 600, Math.min(400, 200) / 2);
          canvas.detachPen();
          canvas.detachBrush();
          this.context.invalidate();
        })
        .marginPx();

      Canvas(this.context)
        .width('100%')
        .height('100%');
    }
    .width('100%')
    .height('80%');
  }
}
```
