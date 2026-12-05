---
title: "如何让半透明颜色绘制时不进行叠加"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1003
fileName: faqs-arkui-1003
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:29"
---
# 如何让半透明颜色绘制时不进行叠加

#### 问题现象

使用CanvasRenderingContext2D.stroke绘制path时，重合的半透明笔迹会叠加。如何实现颜色不叠加效果？颜色叠加代码如下：

```
@Entry
@Component
struct Page {
  private settings: RenderingContextSettings = new RenderingContextSettings(true);
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);

  build() {
    Column() {
      Canvas(this.context)
        .onReady(() => {
          this.context.lineWidth = 40;
          this.context.strokeStyle = '#5164fff0';
          this.context.moveTo(80, 20);
          this.context.lineTo(80, 220);
          this.context.stroke();
          this.context.beginPath();
          this.context.moveTo(20, 80);
          this.context.lineTo(220, 80);
          this.context.stroke();
          this.context.beginPath();
          this.context.moveTo(160, 20);
          this.context.lineTo(160, 220);
          this.context.stroke();
          this.context.beginPath();
          this.context.moveTo(20, 160);
          this.context.lineTo(220, 160);
          this.context.stroke();
        });
    }
    .height('100%')
    .width('100%');
  }
}
```

问题效果预览：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/mSD8dTwWRzGcPQATPvD6-w/zh-cn_image_0000002628404770.png?HW-CC-KV=V1&HW-CC-Date=20261205T121430Z&HW-CC-Expire=31536000000&HW-CC-Sign=40CA5D45DDC82DA47C6EC241BD8C95FBAC723710B4357C1B396B88351AC77746)

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/0p9L9sCgR_qRnj0UT9L-5w/zh-cn_image_0000002628564676.png?HW-CC-KV=V1&HW-CC-Date=20261205T121430Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C4D77C6179B3CACE7D66AA275E0D1209E946CF92960AF0A557E4E721EC9B953)

#### 背景知识

- CanvasRenderingContext2D对象实例可在Canvas画布组件上进行绘制，绘制对象可以是图形、文本、线段、图片等。
- CanvasRenderingContext2D对象中有stroke方法，可以根据当前的路径，进行边框绘制操作。

#### 解决方案

在绘制过程中如果让多个路径分别绘制，会让绘制出的图案颜色多次覆盖。如果是绘制用的颜色为半透明，颜色会进行叠加直到不透明。如果想让绘制的颜色不叠加有以下两种方式。

- 方案一：在同一个路径中绘制，颜色不叠加。
  ```
  @Entry
  @Component
  struct Page {
    private settings: RenderingContextSettings = new RenderingContextSettings(true);
    private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  
    build() {
      Column() {
        Canvas(this.context)
          .onReady(() => {
            this.context.lineWidth = 40;
            this.context.strokeStyle = '#5164fff0';
            this.context.moveTo(80, 20);
            this.context.lineTo(80, 220);
            this.context.moveTo(20, 80);
            this.context.lineTo(220, 80);
            this.context.moveTo(160, 20);
            this.context.lineTo(160, 220);
            this.context.moveTo(20, 160);
            this.context.lineTo(220, 160);
            this.context.stroke();
          });
      }
      .height('100%')
      .width('100%');
    }
  }
  ```
- 方案二：在绘制第二段路径时，先设置globalCompositeOperation属性为destination-out进行绘制，去除新路径上原有的颜色。再改回source-over绘制。
  ```
  @Entry
  @Component
  struct Page2 {
    private settings: RenderingContextSettings = new RenderingContextSettings(true);
    private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
  
    build() {
      Column() {
        Canvas(this.context)
          .onReady(() => {
            // 第一段，左边的垂直向下路径
            this.context.lineWidth = 40;
            this.context.strokeStyle = '#5164fff0';
            this.context.moveTo(80, 20);
            this.context.lineTo(80, 220);
            this.context.stroke();
            // 第二段，上面的水平向右路径
            this.context.beginPath();
            this.context.moveTo(20, 80);
            this.context.lineTo(220, 80);
            this.context.globalCompositeOperation = 'destination-out';
            this.context.strokeStyle = '#ff000000';
            this.context.stroke(); // 去除路径上原有的颜色
            this.context.globalCompositeOperation = 'source-over';
            this.context.strokeStyle = '#5164fff0';
            this.context.stroke(); // 绘制路径
            // 第三段，左边的垂直向下路径
            this.context.beginPath();
            this.context.moveTo(160, 20);
            this.context.lineTo(160, 220);
            this.context.globalCompositeOperation = 'destination-out';
            this.context.strokeStyle = '#ff000000';
            this.context.stroke(); // 去除路径上原有的颜色
            this.context.globalCompositeOperation = 'source-over';
            this.context.strokeStyle = '#5164fff0';
            this.context.stroke(); // 绘制路径
            // 第四段，下面的水平向右路径
            this.context.beginPath();
            this.context.moveTo(20, 160);
            this.context.lineTo(220, 160);
            this.context.globalCompositeOperation = 'destination-out';
            this.context.strokeStyle = '#ff000000';
            this.context.stroke(); // 去除路径上原有的颜色
            this.context.globalCompositeOperation = 'source-over';
            this.context.strokeStyle = '#5164fff0';
            this.context.stroke(); // 绘制路径
          });
      }
      .height('100%')
      .width('100%');
    }
  }
  ```
