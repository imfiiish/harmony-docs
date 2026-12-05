---
title: "按钮设置渐变属性后如何设置按压效果"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-924
fileName: faqs-arkui-924
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:09"
---
# 按钮设置渐变属性后如何设置按压效果

#### 问题现象

按钮设置了linearGradient渐变属性后，长按没有按压态显示效果，该如何设置呢？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/1NOPvSXTT-C5rj6RzuvCgw/zh-cn_image_0000002658919519.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121428Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0026E8AE4DBB9BC71F4CF6E5CF66DAECD30A540D7ECF8DFE4B681B60F38EA80)

#### 背景知识

- 组件可通过设置linearGradient属性设置组件的颜色渐变效果。
- hdsEffect：本模块提供组件的拓展视效能力，包括组件点光源效果、按压光效、动画控制。

#### 解决方案

- 方案一：参考按压阴影实现。hdsEffect模块从6.0.0(20)Beta1版本开始，新增支持。
- 方案二：设置颜色渐变后，长按按钮不会让渐变色变暗。需要识别长按事件LongPressGesture，在其中修改linearGradient参数。
  ```
  @Entry
  @Component
  struct GradientDemo {
    normalSet: Array<[ResourceColor, number]> = [[0xEBD7FF, 0.0], [0x0000ff, 0.3], [0x19CEFF, 1.0]];
    // 按压态渐变色，可以根据需求调配颜色
    pressedSet: Array<[ResourceColor, number]> = [[0x92859E, 0.0], [0x0000AA, 0.3], [0x1084A3, 1.0]];
    @State bgColorSet: Array<[ResourceColor, number]> = this.normalSet;
  
    build() {
      Column() {
        Button('test', { type: ButtonType.Capsule})
          .width(200)
          .height(50)
          .backgroundColor(Color.Transparent) // 设置渐变色
          .linearGradient({
            angle: 90,
            colors: this.bgColorSet
          })
          .gesture(GestureGroup(GestureMode.Parallel,
            // 触发长按的最短时间为1ms，duration小于等于0时，按照默认值500ms处理
            LongPressGesture({ duration: 1 })
              .onAction(() => {
                this.bgColorSet = this.pressedSet;
              })
              .onActionEnd(() => {
                this.bgColorSet = this.normalSet;
              })
              .tag('long press')
          ));
        Button('test', { type: ButtonType.Capsule})
          .width(200)
          .height(50)
          .margin({ top: 50})
      }
      .width('100%')
      .height('100%')
      .justifyContent(FlexAlign.Center)
      .alignItems(HorizontalAlign.Center)
    }
  }
  ```

#### 总结

只使用backgroundColor修改按钮背景，支持按压态，将背景变灰。但如果使用linearGradient、backgroundImage等属性修改背景，则渐变色、背景图部分不会自动变灰，需要开发者自行实现。

修改opacity有类似的效果，对于上述按钮，调低会使按钮变白，不能满足要求。
