---
title: "如何为RichEditor中插入的图片绑定缩放手势"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-646
fileName: faqs-arkui-646
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:58"
---
# 如何为RichEditor中插入的图片绑定缩放手势

#### 问题现象

RichEditor是支持图文混排和文本交互式编辑的组件。在RichEditor中插入图片，如何为插入的图片绑定缩放手势？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/ZvIOLk1ESs6j2p7Ik74IHg/zh-cn_image_0000002658913727.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121418Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BE7CD9BD0DD0996069C8D2E2CE8C8CD1EAD810681AD810D5A00C1B4920C81C0)

#### 背景知识

- RichEditor组件提供了addBuilderSpan接口用于添加用户自定义布局Span，支持绑定手势事件。
- PinchGesture方法用于触发捏合手势，最少需要2指，最多5指，最小识别距离为5vp。
- addBuilderSpan在RichEditor中添加用户自定义布局（BuilderSpan）。

#### 解决方案

通过添加用户自定义布局Span绑定手势实现缩放，具体思路如下：

1. 实现PinchGestureExample子组件，Image添加放大缩放手势。
2. 使用addBuilderSpan自定义布局，将PinchGestureExample添加到addBuilderSpan方法中。
  ```
  @Component
  struct PinchGestureExample {
    @State scaleValue: number = 1;
    @State pinchValue: number = 1;
    @State pinchX: number = 0;
    @State pinchY: number = 0;
  
    build() {
      Stack({ alignContent: Alignment.TopStart }) {
        Image($r('app.media.startIcon'))
          .height('100%')
          .width('100%')
          .objectFit(ImageFit.Contain)
          .scale({ x: this.scaleValue, y: this.scaleValue, z: 1 })
            // 2指捏合触发该手势事件
          .gesture(
            PinchGesture({ fingers: 2 })
              .onActionStart(() => {
                console.info('Pinch start');
              })
              .onActionUpdate((event: GestureEvent) => {
                if (event) {
                  this.scaleValue = this.pinchValue * event.scale;
                  this.pinchX = event.pinchCenterX;
                  this.pinchY = event.pinchCenterY;
                }
              })
              .onActionEnd(() => {
                this.pinchValue = this.scaleValue;
                console.info('Pinch end');
              })
          );
      }.width('100%');
    }
  }
  
  @Entry
  @Component
  struct PinchGestureIndex {
    controller: RichEditorController = new RichEditorController();
    option: RichEditorOptions = { controller: this.controller };
    private myOffset: number | undefined = undefined;
    private myBuilder: CustomBuilder = undefined;
  
    @Builder
    placeholderBuilder() {
      Row({ space: 2 }) {
        PinchGestureExample();
      }.width(200).height(200).padding(5);
    }
  
    build() {
      Column() {
        Column() {
          RichEditor(this.option)
            .onReady(() => {
            })
            .borderWidth(1)
            .borderColor('#0A59F7')
            .width('100%')
            .height('30%');
          Button('add span')
            .onClick(() => {
              this.myBuilder = () => {
                this.placeholderBuilder();
              };
              let num = this.controller.addBuilderSpan(this.myBuilder, { offset: this.myOffset });
              console.info(`addBuilderSpan return ${num}`);
            })
            .margin(16);
        }
        .borderWidth(1)
        .borderColor('#0A59F7')
        .width('100%')
        .height('70%');
      }
      .padding(16);
    }
  }
  ```
