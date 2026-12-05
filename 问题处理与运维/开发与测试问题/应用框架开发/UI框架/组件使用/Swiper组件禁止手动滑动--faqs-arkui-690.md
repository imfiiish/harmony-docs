---
title: "Swiper组件禁止手动滑动"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-690
fileName: faqs-arkui-690
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:02:02"
---
# Swiper组件禁止手动滑动

#### 问题现象

如何能禁止如下图Swiper组件的手动滑动？

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/e3Ao84H-QySPa_z9K2mv2w/zh-cn_image_0000002628394854.png?HW-CC-KV=V1&HW-CC-Date=20261205T121418Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB0608DE8AF4CD7A5E033C4773F02EFA20516C2266666DB4E75E43979E60B15B)

#### 背景知识

- disableSwipe：设置禁用组件滑动切换功能。
- enabled：设置组件是否可交互。当未设置enabled时，组件默认可交互。
- showNext：翻至下一页。
- showPrevious：翻至上一页。

#### 解决方案

- 方案一：禁止手动滑动，但保留导航点功能。
  通过设置Swiper组件的disableSwipe属性为true实现禁止手动滑动功能。
  代码示例如下：
  ```
  @Entry
  @Component
  struct DisableSwiperOne {
    private swiperController: SwiperController = new SwiperController();
  
    build() {
      Swiper(this.swiperController) {
        ForEach(['1', '2', '3'], (item: string) => {
          Text(`Item${item}`)
            .width('100%')
            .height(250)
            .backgroundColor('#F1F3F5')
            .textAlign(TextAlign.Center)
            .fontSize(30)
        })
      }
      .indicator(true)
      .disableSwipe(true) // 设置禁止手势滑动，点击导航点依旧可以滑动
      .displayCount(1)
      .padding(16)
    }
  }
  ```
  效果图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/9cqqKPEuRP2i8K527DhblA/zh-cn_image_0000002658914073.png?HW-CC-KV=V1&HW-CC-Date=20261205T121418Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF5230865C2D69E8FCC3C5D4DB59625A51E6767BD1BDDAE9A6D4B4BCA2D61E45)
- 方案二：禁止手动滑动和导航点切换。
  通过设置enabled属性为false，使Swiper组件不可交互，不响应事件。此时Swiper组件可以通过[SwiperController](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#swipercontroller)的showNext和showPrevious方法进行翻页。
  代码示例如下：
  ```
  @Entry
  @Component
  struct DisableSwiperTwo {
    private swiperController: SwiperController = new SwiperController();
    @State canSwiper: boolean = true; // 设置组件是否可交互
  
    build() {
      Column() {
        Swiper(this.swiperController) {
          ForEach(['1', '2', '3'], (item: string) => {
            Text(`Item${item}`)
              .width('100%')
              .height(250)
              .backgroundColor('#F1F3F5')
              .textAlign(TextAlign.Center)
              .fontSize(30)
          })
        }
        .indicator(true)
        .enabled(this.canSwiper)
        .displayCount(1)
        .padding(16)
  
        Column({ space: 12 }) {
          Button('showNext')
            .onClick(() => {
              this.swiperController.showNext();
            })
          Button('showPrevious')
            .onClick(() => {
              this.swiperController.showPrevious();
            })
          Button('canSwiper')
            .onClick(() => {
              this.canSwiper = !this.canSwiper;
            })
        }.margin(5)
      }
    }
  }
  ```
  效果图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/v9sCqEhoRT2V71zz82oHxg/zh-cn_image_0000002658794121.png?HW-CC-KV=V1&HW-CC-Date=20261205T121418Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE1CACB97392E73B943686089234F59E1153BFF1868AFB226A44D00137784C89)
