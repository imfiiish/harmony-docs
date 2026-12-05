---
title: "Swiper组件在删除数据时如何实现切换到前一个元素而非第一个"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-563
fileName: faqs-arkui-563
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:47"
---
# Swiper组件在删除数据时如何实现切换到前一个元素而非第一个

#### 问题现象

如何实现Swiper组件在删除数据时切换到前一个元素而非第一个？切换时的动画怎么实现？

#### 背景知识

- 使用Swiper管理一个可以横滑切换的组件，发现在删除列表数据时Swiper会默认切到第一个元素。
- pop从ArkTS Array中移除并返回最后一个元素。可以支持转场动画。push在ArkTS Array的末尾添加元素，并返回新的Array长度。
- showNext和showPrevious方法分别可以使Swiper在数据源变化时翻至下一页和翻至上一页。翻页带动效切换过程，时长通过Swiper的duration属性设置。

#### 解决方案

- 场景一：实现Swiper组件在删除数据时切换到前一个元素而非第一个，无切换动画。
  通过绑定index属性，该属性支持通过$$双向绑定变量，使用数组管理Swiper的数据，删除操作通过pop()方法来实现。Swiper默认在数据源变化时会重置到第一个元素，需通过控制器强制指定目标位置。
  ```
  @Entry
  @Component
  struct SwiperDeletesDataToPreviousElementOne {
    private swiperController: SwiperController = new SwiperController();
    @State data: number[] = [];
    @State total: number = 2;
    @State index: number = 0;
  
    aboutToAppear(): void {
      for (let i = 0; i <= this.total; i++) {
        this.data.push(i);
      }
    }
  
    build() {
      Column({ space: 5 }) {
        Swiper(this.swiperController) {
          ForEach(this.data, (item: number) => {
            Text((item + 1) + '')
              .width('90%')
              .height(160)
              .backgroundColor('#f1f3f5')
              .textAlign(TextAlign.Center)
              .fontSize(30);
          }, (item: string) => item);
        }
        .index($$this.index) // 绑定索引状态变量
        .indicator(Indicator.digit()
          .top(200)
          .fontColor(Color.Gray)
          .selectedFontColor(Color.Gray)
          .digitFont({ size: 20, weight: FontWeight.Bold })
          .selectedDigitFont({ size: 20, weight: FontWeight.Normal }))
        .displayArrow(true, false)
        .cachedCount(3)
        .loop(false);
  
        Row({ space: 10 }) {
          Button('Add').onClick(() => {
            this.data.push(++this.total);
            this.index = this.total; // 修改索引，触发UI更新
          });
          Button('Remove').onClick(() => {
            this.data.pop();
            this.index -= 1; // 修改索引，触发UI更新
          });
        };
      }
      .width('100%')
      .margin({ top: 5 });
    }
  }
  ```
  效果预览：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/41DL42qKRbe_uVSHsyd2Hg/zh-cn_image_0000002658791415.png?HW-CC-KV=V1&HW-CC-Date=20261205T121417Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADBC1498E82735D432C111DEE0CA3A2DD7DDA1F1108B38BCF4E4C28C22F3A568)
- 场景二：实现Swiper组件在删除数据时切换到前一个元素而非第一个，有切换动画。
  可以通过使用Swiper组件的showNext和showPrevious方法解决，翻页默认带动效。
  ```
  @Entry
  @Component
  struct SwiperDeletesDataToPreviousElementTwo {
    private swiperController: SwiperController = new SwiperController();
    @State data: number[] = [];
    @State total: number = 2;
    index: number = 0;
  
    aboutToAppear(): void {
      for (let i = 0; i <= this.total; i++) {
        this.data.push(i);
      }
    }
  
    build() {
      Column({ space: 5 }) {
        Swiper(this.swiperController) {
          ForEach(this.data, (item: number) => {
            Text((item + 1) + '')
              .width('90%')
              .height(160)
              .backgroundColor('#f1f3f5')
              .textAlign(TextAlign.Center)
              .fontSize(30);
          }, (item: string) => item);
        }
        .index($$this.index) // 绑定索引状态变量
        .indicator(Indicator.digit()
          .top(200)
          .fontColor(Color.Gray)
          .selectedFontColor(Color.Gray)
          .digitFont({ size: 20, weight: FontWeight.Bold })
          .selectedDigitFont({ size: 20, weight: FontWeight.Normal }))
        .displayArrow(true, false)
        .cachedCount(3)
        .loop(false);
  
        Row({ space: 10 }) {
          Button('Add').onClick(() => {
            this.data.push(this.total++);
            this.swiperController.showNext();
          });
          Button('Remove').onClick(() => {
            this.data.pop();
            this.swiperController.showPrevious();
          });
        };
      }
      .width('100%')
      .margin({ top: 5 });
    }
  }
  ```
  效果预览：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/tovdGiWfThuwkJGe44If1A/zh-cn_image_0000002628552030.png?HW-CC-KV=V1&HW-CC-Date=20261205T121417Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF9001906B57079B5E22E73CCC10F73D7A572EDE9CEBA96162B9ABB76F584F73)
