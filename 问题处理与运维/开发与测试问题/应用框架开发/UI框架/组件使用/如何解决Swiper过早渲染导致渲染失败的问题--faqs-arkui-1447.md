---
title: "如何解决Swiper过早渲染导致渲染失败的问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1447
fileName: faqs-arkui-1447
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:03:17"
---
# 如何解决Swiper过早渲染导致渲染失败的问题

#### 问题现象

在Swiper组件中，在aboutToAppear回调中调用接口方法获取图片资源，Swiper组件却无法显示图片，如何解决这种情况下Swiper渲染失败问题？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/_gR8CVycReCeamJMQJ3Cbw/zh-cn_image_0000002658963479.png?HW-CC-KV=V1&HW-CC-Date=20261205T121422Z&HW-CC-Expire=31536000000&HW-CC-Sign=551264C38F8A275F1B504185F66B026633D8F29D0AF16EC12F9CCE854A4A2AB3)

#### 背景知识

[Swiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper)组件是滑块视图容器，能够提供给子组件滑动轮播显示的能力。[aboutToAppear](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-custom-component-lifecycle#abouttoappear)函数在创建自定义组件的新实例后，在执行其build函数之前执行。

#### 解决方案

通过请求数据创建页面时，存在加载网络资源等场景，由于网速等一些条件限制，可能出现数据接收晚于页面渲染完成的情况，导致页面没有渲染对象从而显示空白。

可以通过设置状态变量，对Swiper组件设置判断来控制Swiper组件的渲染，保证Swiper组件在获取图片资源之后再渲染，避免网络波动导致Swiper在没有获取数据的情况下渲染。在aboutToAppear方法中使用计时器来模拟网络延迟的情况。

```
class MySpecialDataSourceTwo implements IDataSource {
  private list: number[] = [];

  constructor(list: number[]) {
    this.list = list;
  }

  totalCount(): number {
    return this.list.length;
  }

  getData(index: number): number {
    return this.list[index];
  }

  registerDataChangeListener(): void {
  }

  unregisterDataChangeListener() {
  }
}

@Entry
@Component
struct SwiperPrematureRendering {
  private swiperController: SwiperController = new SwiperController();
  @State data: MySpecialDataSourceTwo = new MySpecialDataSourceTwo([]);
  @State isShow: boolean = false; // 设置一个标志位状态用来控制轮播图组件的显隐

  aboutToAppear(): void {
    // 模拟网络请求获取轮播图数据
    setTimeout(() => {
      let list: number[] = [];
      for (let i = 1; i <= 10; i++) {
        list.push(i);
      }
      this.data = new MySpecialDataSourceTwo(list);
      this.isShow = true;
    }, 3000);

  }

  build() {
    Column({ space: 5 }) {
      if (this.isShow) {
        Column() {
          Swiper(this.swiperController) {
            LazyForEach(this.data, (item: string) => {
              Text(item.toString())
                .width('90%')
                .height(160)
                .backgroundColor(0xAFEEEE)
                .textAlign(TextAlign.Center)
                .fontSize(30);
            }, (item: string) => item);
          }
          .cachedCount(2)
          .index(1)
          .autoPlay(true)
          .interval(4000)
          .loop(true)
          .duration(300);
        }.width('100%').justifyContent(FlexAlign.Center);
      } else {
        Text('loading.....').margin(20).textAlign(TextAlign.Center).width('100%');
      }
    };
  }
}
```
