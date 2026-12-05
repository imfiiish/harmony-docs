---
title: "如何设置bindPopup的箭头颜色"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-984
fileName: faqs-arkui-984
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:28"
---
# 如何设置bindPopup的箭头颜色

#### 问题现象

使用bindPopup时，如何设置弹出气泡的箭头颜色，以实现定制化气泡样式的诉求？

#### 背景知识

- bindPopup：为组件绑定Popup气泡，并设置气泡内容、交互逻辑和显示状态。
- PopupOptions类型说明中的popupColor属性可用于配置气泡的颜色。如需去除模糊背景填充效果，需将backgroundBlurStyle设置为BlurStyle.NONE。该属性默认值为透明色。

#### 解决方案

bindPopup箭头是容器的一部分，和popupColor一致，popupColor默认是透明色。如果想让bindPopup的箭头和内容颜色不一致，可以在Builder中设置内容颜色，popupColor再单独设置气泡颜色。内容与气泡背景色的差异，就是箭头的颜色。

```
@Entry
@Component
struct PopupDemoForPopArrowColor {
  @State customPopup: boolean = false;

  // popup构造器定义弹框内容
  @Builder
  popupBuilder() {
    Row({ space: 2 }) {
      Image($r("app.media.startIcon")).width(24).height(24).margin({ left: -5 });
      Text('Custom Popup').fontSize(10);
    }.height(50).padding({ left: 15, right: 15 })
    .backgroundColor(Color.White);
  }

  build() {
    Flex({ direction: FlexDirection.Column }) {
      // CustomPopupOptions 类型设置弹框内容
      Button('CustomPopupOptions')
        .onClick(() => {
          this.customPopup = !this.customPopup;
        })
        .bindPopup(this.customPopup, {
          builder: this.popupBuilder,
          backgroundBlurStyle: BlurStyle.NONE,
          popupColor: Color.Blue,
          enableArrow: true,
          showInSubWindow: true,
          onStateChange: (e) => {
            if (!e.isVisible) {
              this.customPopup = false;
            }
          }
        })
        .position({ x: 80, y: 350 });
    }.width('100%').padding({ top: 5 });
  }
}
```
