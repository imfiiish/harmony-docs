---
title: "如何使用一个进度条同时显示两个进度"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-748
fileName: faqs-arkui-748
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:02:13"
---
# 如何使用一个进度条同时显示两个进度

#### 问题现象

视频进度条包含当前播放进度和视频缓冲进度，目前Slider组件只能设置一级进度，如何设置二级进度值用来显示播放缓冲进度？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/ZtU7H0e6SvOsTWk266ouXg/zh-cn_image_0000002658914685.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121418Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E014647FD1128059E8621D24CE57E0CBCFD5E44643F39AFB83B3BD52A0422AB)

#### 背景知识

[Slider](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-slider)组件用于快速调节设置值，如音量调节、亮度调节等应用场景，该组件仅支持接收一个进度值变化，而[Stack](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-layout-development-stack-layout)层叠布局提供了页面层叠能力，可以实现广告、卡片层叠等效果。

#### 解决方案

使用Stack布局将两个Slider组件叠加在一起，实现一个进度条同时显示两个进度的效果。

```
@Entry
@Component
struct SliderExample {
  @State outSetValueOne: number = 0;
  @State outSetValueTwo: number = 0;
  @State intervalTimerOne: number = 1;
  @State intervalTimerTwo: number = 2;
  uiContext: UIContext | undefined = undefined;

  aboutToAppear(): void {
    this.uiContext = this.getUIContext();
    //  动画控制进度丝滑更新
    this.intervalTimerOne = setInterval(() => {
      this.uiContext?.animateTo({
        duration: 500,
        curve: Curve.Linear,
        playMode: PlayMode.Normal,
        onFinish: () => {
          console.info('play end');
        }
      }, () => {
        this.outSetValueOne += 5;
      });
    }, 500);
    this.intervalTimerTwo = setInterval(() => {
      this.uiContext?.animateTo({
        duration: 500,
        curve: Curve.Linear,
        playMode: PlayMode.Normal,
        onFinish: () => {
          console.info('play end');
        }
      }, () => {
        this.outSetValueTwo += 10;
      });
    }, 350);
  }

  build() {
    Column() {
      //  将Slider组件层叠一起
      Stack() {
        Row() {
          Slider({
            value: this.outSetValueTwo,
            min: 0,
            max: 100,
            style: SliderStyle.NONE
          })
            .showTips(true)
            .selectedColor('#bfbfbf')
            .trackColor(Color.Transparent)
            .trackThickness(12)
            .onChange((value: number) => {
              this.outSetValueTwo = value;
              if (this.outSetValueTwo === 100) {
                clearInterval(this.intervalTimerTwo);
              }
            })
        }
        .width('92%')

        Row() {
          Slider({
            value: this.outSetValueOne,
            min: 0,
            max: 100,
            style: SliderStyle.NONE
          })
            .showTips(true)
            .trackThickness(12)
            .onChange((value: number) => {
              this.outSetValueOne = value;
              if (this.outSetValueOne === 100) {
                clearInterval(this.intervalTimerOne);
              }
            })
        }
        .width('92%')
      }
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center)
  }
}
```
