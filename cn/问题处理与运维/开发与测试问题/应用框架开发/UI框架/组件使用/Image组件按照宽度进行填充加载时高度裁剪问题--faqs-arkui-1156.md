---
title: "Image组件按照宽度进行填充加载时高度裁剪问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1156
fileName: faqs-arkui-1156
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:02:49"
---
# Image组件按照宽度进行填充加载时高度裁剪问题

#### 问题现象

在指定Image容器的高度的情况下，将图片按照宽度进行填充加载，并且需要图片从上到下展示，对高度超出部分进行裁剪，如何实现？

不作处理时的代码如下：

```
@Entry
@Component
struct DisplayTest1 {
  build() {
    Column({ space: 20 }) {
      Row() {
        Image($r('app.media.startIcon'))
          .objectFit(ImageFit.None);
      }
      .width('100%')
      .height(200) // 需要设置的图片高度
      .backgroundColor('#ECA724');
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center);
  }
}
```

预览效果图如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/0IfvQVgUSYihxl1dYz1xFQ/zh-cn_image_0000002628569614.png?HW-CC-KV=V1&HW-CC-Date=20261205T121421Z&HW-CC-Expire=31536000000&HW-CC-Sign=27FBC4E732FD02AC887FA7852B4DC2EA9B8A9A3F02CF092EDD8A714A658B270E)

#### 背景知识

- 关于图片的填充加载，可以使用Image组件的objectFit属性，此属性可以设置图片的填充效果。objectFit属性的参数类型为ImageFit，所有图片的填充效果见ImageFit参考文档。
- Scroll组件为可滚动的容器组件，当子组件的布局尺寸超过父组件的尺寸时，内容可以滚动。

#### 解决方案

目前没有哪一种ImageFit可以直接实现该效果，因此需要先设置Image的填充方式，再对溢出容器部分进行裁剪处理。

1. 首先将Image填充加载，把objectFit属性改为.objectFit(ImageFit.Cover)。
  此时预览效果图如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/VYAGN2zbRg-9erk_TYOVDw/zh-cn_image_0000002628409714.png?HW-CC-KV=V1&HW-CC-Date=20261205T121421Z&HW-CC-Expire=31536000000&HW-CC-Sign=F02061CA9DC95DDEDB43A2FA0A8250CA525C6BD72273BBBFE283EF6549AFE342)

1. 然后对超出Row容器的部分进行裁剪，满足图片从上到下展示。此时可以使用Scroll容器替代Row容器，因为Scroll容器默认是对元素进行从上往下滚动，再将Scroll的滚动条隐藏，并设置不可滚动就能实现效果。
  修改后的示例代码如下：
  ```
  @Entry
  @Component
  struct DisplayTest2 {
    build() {
      Column({ space: 20 }) {
        Scroll() {
          Image($r('app.media.startIcon'))
            .objectFit(ImageFit.Cover);
        }
        .width('100%')
        .height(200) // 需要设置的图片高度
        .scrollBar(BarState.Off) // 滚动条常驻显示
        .enabled(false) // 禁用滑动
        .backgroundColor('#ECA724');
      }
      .width('100%')
      .height('100%')
      .justifyContent(FlexAlign.Center);
    }
  }
  ```
  预览效果图如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/vdaoDpiBS_24lM8p_Aivgg/zh-cn_image_0000002658928935.png?HW-CC-KV=V1&HW-CC-Date=20261205T121421Z&HW-CC-Expire=31536000000&HW-CC-Sign=40F484BE72F113EB84A8BC25784065126C45FEB381825976DE9F363E7EE38655)
  此时的效果已满足该场景要求。
