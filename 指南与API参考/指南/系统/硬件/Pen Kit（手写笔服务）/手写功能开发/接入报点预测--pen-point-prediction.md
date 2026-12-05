---
title: "接入报点预测"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/pen-point-prediction
fileName: pen-point-prediction
lang: cn
section: "指南与API参考 > 指南 > 系统 > 硬件 > Pen Kit（手写笔服务） > 手写功能开发"
updated: "2026-11-30 07:14:35"
---
# 接入报点预测

接入报点预测功能，可以优化应用中手写效果的绘制跟手性，提升应用中手写笔书写场景的跟手体验。

#### 场景介绍

在应用的自定义界面中，获取到界面的触摸事件，通过调用报点预测的接口，可以得到预测的下一个报点的位置信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/0QUInE_JQ2G3aRWJuaqAIg/zh-cn_image_0000002798152130.png?HW-CC-KV=V1&HW-CC-Date=20261205T121156Z&HW-CC-Expire=31536000000&HW-CC-Sign=A047843886F9AACE2C9E98AEC19C49E8684F73DA22584F8DF80D8BE1F0947FA5)

#### 接口说明

| 类名 | 接口名 | 描述 |
| --- | --- | --- |
| [PointPredictor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-pointpredictor) | [getPredictionPoint](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-pointpredictor#getpredictionpoint)(event: [TouchEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-events-touch#touchevent对象说明)): [TouchPoint](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-types#touchpoint11) | 获取预测点 |

#### 开发步骤

1. 导入相关模块。获取当前界面的触摸事件信息，调用接口计算预测点信息。
  ```
  import { PointPredictor } from '@kit.Penkit';
  
  @Entry
  @Component
  struct PointPredictorDemo {
    @State actualXCoordinate: number = 0;
    @State actualYCoordinate: number = 0;
    @State predictorXCoordinate: Dimension = 0;
    @State predictorYCoordinate: Dimension = 0;
    pointPredictor: PointPredictor = new PointPredictor();
  
    aboutToAppear() {
      console.info('getPredictionPoint aboutToAppear');
    }
  
    aboutToDisappear() {
      console.info('getPredictionPoint aboutToDisappear');
    }
  
    build() {
      Stack({ alignContent: Alignment.TopEnd }) {
        this.canvas(); // 画布
      }.height('100%').width('100%')
    }
  
    // 画布
    @Builder
    canvas() {
      Column() {
        Text('实际点坐标： X: ' + this.actualXCoordinate + ' Y: ' + this.actualYCoordinate).textAlign(TextAlign.Start)
        Text('预测点坐标： X: ' + this.predictorXCoordinate + ' Y: ' + this.predictorYCoordinate)
          .textAlign(TextAlign.Start)
      }.position({ x: 0, y: 0 })
      .alignItems(HorizontalAlign.Start)
  
      Stack()
        .width('100%')
        .height('100%')
        .onTouch((event: TouchEvent) => {
          switch (event.type) {
            case TouchType.Down: // 按下时，新建一条画图路径
              break;
            case TouchType.Move: // 使用预测算法进行预测,获得预测点
              let point = this.pointPredictor?.getPredictionPoint(event);
              this.actualXCoordinate = event.touches[0]?.x;
              this.actualYCoordinate = event.touches[0]?.y;
              this.predictorXCoordinate = point?.x;
              this.predictorYCoordinate = point?.y;
              console.info('pointPredictor 实际点坐标 x:' + event.touches[0]?.x + ' y:' + event.touches[0]?.y);
              console.info('pointPredictor 预测点坐标 x:' + point?.x + '  y:' + point?.y);
              break;
            case TouchType.Up:
              break;
          }
        })
    }
  }
  ```
