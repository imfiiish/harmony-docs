---
title: "Toast是否支持设置字体大小和弹窗宽高等属性"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1436
fileName: faqs-arkui-1436
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:13"
---
# Toast是否支持设置字体大小和弹窗宽高等属性

#### 问题现象

Toast是否支持自定义设置字体大小和弹窗背板的宽高等属性？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/hxA4PeCDTwW7NNgOc6nknw/zh-cn_image_0000002628763654.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121428Z&HW-CC-Expire=31536000000&HW-CC-Sign=191496486733CD775DC906F2909A764ABC60674ECDB32A111A766B98335BCA22)

#### 背景知识

- 即时反馈（Toast）是一种临时性的消息提示框，用于向用户显示简短的操作反馈或状态信息。
- 不依赖UI组件的全局自定义弹出框：在相对较复杂的应用场景中推荐使用UIContext中获取到的PromptAction对象提供的openCustomDialog接口来实现自定义弹出框。

#### 解决方案

[this.getUIContext().getPromptAction().openToast](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-promptaction#promptactionopentoast18)接口未提供设置字体大小和弹窗宽高等方法，可以使用this.getUIContext().getPromptAction().openCustomDialog打开自定义弹窗来实现定制化样式。方案如下：

- 使用this.getUIContext().getPromptAction().openCustomDialog自定义弹窗，在相对较复杂的应用场景中推荐使用全局自定义弹出框的方式。
  ```
  let customDialogId: number = 0;
  
  @Builder
  function customDialogBuilder() {
    Column() {
      // 可自定义文字大小及颜色
      Text('自定义Toast').fontSize(20).fontColor('#fff');
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center)
    .alignItems(HorizontalAlign.Center);
  }
  
  @Entry
  @Component
  struct Index99 {
    @Builder
    customDialogComponent() {
      customDialogBuilder();
    }
  
    build() {
      Row() {
        Column() {
          Text('点击弹出Toast')
            .fontSize(30)
            .fontWeight(FontWeight.Bold)
            .onClick(() => {
              this.getUIContext().getPromptAction().openCustomDialog({
                builder: () => {
                  this.customDialogComponent();
                },
                // 弹窗背景色
                backgroundColor: 'rgba(0,0,0,0.8)',
                backgroundBlurStyle: BlurStyle.NONE,
                cornerRadius: 5,
                width: '50%', // 弹窗宽度
                height: 50, // 弹窗高度
                isModal: false,
                alignment: DialogAlignment.Center,
                offset: { dx: 0, dy: 100 }
              }).then((dialogId: number) => {
                customDialogId = dialogId;
                setTimeout(() => {
                  this.getUIContext().getPromptAction().closeCustomDialog(customDialogId);
                }, 1500);
              });
            });
        }
        .width('100%');
      }
      .height('100%');
    }
  }
  ```
