---
title: "ArcSwiper如何适配表冠"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-439
fileName: faqs-arkui-439
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:43"
---
# ArcSwiper如何适配表冠

可以滑动的组件需要适配旋转表冠，默认支持的组件在获焦时即可响应表冠事件。

1. 默认支持表冠事件的组件: Slider、DatePicker、TextPicker、 TimePicker、Scroll、List、Grid、WaterFlow、ArcList、Refresh和ArcSwiper。
  默认支持组件只需要添加.focusable(true)、 .focusOnTouch(true)、.defaultFocus(true)属性获焦即可响应。
2. 通过onDigitalCrown监听表冠事件。
  示例代码如下：
  ```
  import {
    ArcSwiper,
    ArcSwiperAttribute,
    ArcDotIndicator,
    ArcDirection,
    ArcSwiperController
  } from '@kit.ArkUI';
  
  @Entry
  @Component
  struct ArcSwiperDemo {
    @State currentIndex: number = 0;
    private swiperController: ArcSwiperController = new ArcSwiperController();
  
    build() {
      ArcSwiper(this.swiperController) {
        Text('page 1')
          .width('100%').height('100%').backgroundColor(Color.Red)
        Text('page 2')
          .width('100%').height('100%').backgroundColor(Color.Green)
        Text('page 3')
          .width('100%').height('100%').backgroundColor(Color.Blue)
      }
      .focusable(true)
      .focusOnTouch(true)
      .defaultFocus(true)
      .onDigitalCrown((event: CrownEvent) => {
        if (event.degree > 0) {
          this.swiperController.showNext();
        } else if (event.degree < 0) {
          this.swiperController.showPrevious();
        }
      })
    }
  }
  ```

**参考链接**

[表冠事件](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-events-crown)

[焦点控制](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-focus)

[ArcSwiper示例](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-arcswiper#示例)
