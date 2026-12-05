---
title: "Progress组件实现时钟样式进度条"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-773
fileName: faqs-arkui-773
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:16"
---
# Progress组件实现时钟样式进度条

#### 问题现象

如何实现一个360度圆形刻度盘，并在圆周上添加一根跟随旋转的白色虚线（类似钟表的指针）？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/KyL49RPGQmu74EGZ1DCi5A/zh-cn_image_0000002658915021.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121429Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2BC535FAB8854B10DC99EC76E3062BF39C4BBD10025560459B131C099438CF8)

#### 背景知识

[进度条 (Progress)](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-common-components-progress-indicator)：Progress是进度条显示组件，显示内容通常为目标操作的当前进度。具体用法请参考[Progress](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-progress)。

#### 解决方案

圆环进度条参考官方文档中的[进度条](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-common-components-progress-indicator)，虚线通过Divider()组件设置属性，旋转角度跟随进度条进度。

```
@Entry
@Component
struct Index {
  @State rotateAngle: number = 0;
  uiContext: UIContext | undefined = undefined;

  aboutToAppear() {
    this.uiContext = this.getUIContext();
    if (!this.uiContext) {
      console.warn('no uiContext');
      return;
    }
  }

  build() {
    Column() {
      Column() {
        Progress({ value: 20, total: 150, type: ProgressType.ScaleRing }).width(100).height(100)
          .backgroundColor(Color.Black)
          .style({ scaleCount: 20, scaleWidth: 5 })

        Divider()
          .height(40)
          .width(0)
          .borderWidth(2)
          .margin({ top: -90 }) // 通过centerX、centerY设置旋转中心
          .rotate({
            centerX: '100%',
            centerY: '100%',
            angle: this.rotateAngle
          })
          .onAppear(() => {
            this.uiContext?.animateTo({
              duration: 3000,
              curve: Curve.Linear,
              iterations: -1, // 设置-1表示动画无限循环
            }, () => {
              this.rotateAngle = 360 * 20 / 150;
            });
          })
      }
      .width('100%')
      .height('100%')
      .justifyContent(FlexAlign.Center)
      .alignItems(HorizontalAlign.Center)
    }
  }
}
```
