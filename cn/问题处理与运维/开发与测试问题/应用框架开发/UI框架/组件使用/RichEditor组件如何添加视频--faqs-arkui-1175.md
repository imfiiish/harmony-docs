---
title: "RichEditor组件如何添加视频"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1175
fileName: faqs-arkui-1175
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:02:51"
---
# RichEditor组件如何添加视频

#### 问题现象

RichEditor组件是否可以添加视频，如何添加？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/LM846iK1RX-kf_xmpezvFg/zh-cn_image_0000002628569784.png?HW-CC-KV=V1&HW-CC-Date=20261205T121421Z&HW-CC-Expire=31536000000&HW-CC-Sign=FAFEAC28E083579E5305D9135549E6B902DB5C516C758AAD6BC75E0899EF5FF8)

#### 背景知识

- RichEditor组件提供了addBuilderSpan接口用于添加用户自定义布局Span。
- Video：用于播放视频文件并控制其播放状态的组件。

#### 解决方案

1. 配置Video组件相关参数。
2. 使用addBuilderSpan接口将Video组件添加至文本框中。
  ```
  @Entry
  @Component
  struct VideoDemo {
    controller: RichEditorController = new RichEditorController();
    option: RichEditorOptions = { controller: this.controller };
    private my_offset: number | undefined = undefined;
    private my_builder: CustomBuilder = undefined;
  
    @Builder
    placeholderBuilder() {
      Row({ space: 2 }) {
        // 配置Video组件各项参数
        Video({
          src: $rawfile('video-v8.mp4'), // 根据场景需要添加视频
          previewUri: $r('app.media.background'), // 视频未播放时的预览图片路径
          currentProgressRate: PlaybackSpeed.Speed_Forward_1_00_X, // 视频播放倍速
          controller: new VideoController() // 设置视频控制器，可以控制视频的播放状态
        }).width('100%');
      }
  
      .width('100%')
      .height(250)
      .borderRadius(10)
    }
  
    build() {
      Column() {
        Column() {
          RichEditor(this.option)
            .width('100%')
            .padding(-16);
  
          Row() {
            Button('builder1')
              .margin({ bottom: 15, top: 15 })
              .onClick(() => {
                this.my_builder = () => {
                  this.placeholderBuilder();
                };
              });
          };
  
          Button('add span')
            .onClick(() => {
              // 使用addBuilderSpan接口将Video组件添加到文本框中
              let num = this.controller.addBuilderSpan(this.my_builder, { offset: this.my_offset });
              console.info('addBuilderSpan return ' + num);
            });
        }
        .width('100%')
        .height('70%');
      }
      .width('100%');
    }
  }
  ```
