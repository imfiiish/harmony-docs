---
title: "如何让组件（如Toggle）在自定义弹窗点击确认之后才改变状态"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1231
fileName: faqs-arkui-1231
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:02:55"
---
# 如何让组件（如Toggle）在自定义弹窗点击确认之后才改变状态

#### 问题现象

使用组件（如Toggle），点击后出现弹窗，如何在弹窗点击确认之后才改变组件（如Toggle）状态，点确认之前组件（Toggle）状态不变。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/bOXCaUVAS6eaKAApqkbHwg/zh-cn_image_0000002628753942.png?HW-CC-KV=V1&HW-CC-Date=20261205T121421Z&HW-CC-Expire=31536000000&HW-CC-Sign=E8D8134832ACAA721FC11905E54D54D62441BB7EF030359C3CC4D4A74D6A3AFC)

#### 背景知识

- 组件可以使用自定义事件拦截，开发者可根据事件在控件上按下时发生的位置，输入源等事件信息决定控件上的HitTestMode属性。
- CustomDialog自定义弹出框，使用@CustomDialog装饰器装饰，可在此装饰器内自定义弹出框内容、属性及回调。通过CustomDialogController类显示弹窗。

#### 解决方案

给组件（如Toggle）绑定自定义拦截事件，在该拦截事件中执行弹窗逻辑，并在弹窗确认和取消事件中变更组件（如Toggle）状态。

```
@Entry
@Component
struct CustomDialogUser1 {
  @State isToggleOn: boolean = false;
  // 创建自定义弹窗控制器对象
  dialogController: CustomDialogController = new CustomDialogController({
    builder: CustomDialogExample1({
      confirm: () => {
        this.onAccept();
      },
      reject: () => {
        this.reject();
      }
    })
  });

  onAccept() {
    // 弹窗中点击确定执行的操作
    this.isToggleOn = !this.isToggleOn;
  }

  reject() {
    // 弹窗中点击取消执行的操作
  }

  build() {
    Column() {
      Toggle({ type: ToggleType.Switch, isOn: this.isToggleOn })
      // 调用onTouchIntercept修改该组件的HitTestMode属性
        .onTouchIntercept(() => {
          this.dialogController.open();
          return HitTestMode.None;
        })
        .onChange((isOn: boolean) => {
          console.info(`isOn:${isOn}`);
          if (isOn) {
            // 需要执行的操作
          }
        })
        .margin({ top: 16 })
    }
    .height('100%')
    .width('100%')
  }
}

// 自定义弹窗
@CustomDialog
struct CustomDialogExample1 {
  controller?: CustomDialogController;
  confirm?: () => void;
  reject?: () => void;

  build() {
    Column({ space: 32 }) {
      Text('确认执行此操作？').fontSize(24)
      Row() {
        Button('取消')
          .onClick(() => {
            this.controller?.close();
            if (this.reject) {
              this.reject();
            }
          })
        Button('确认')
          .onClick(() => {
            this.controller?.close();
            if (this.confirm) {
              this.confirm();
            }
          })
      }
      .padding({ left: 32, right: 32 })
      .width('100%')
      .justifyContent(FlexAlign.SpaceEvenly)
    }
    .padding({ top: 32, bottom: 32 })
  }
}
```
