---
title: "实现Image组件的渐变模糊效果"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-850
fileName: faqs-arkui-850
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:39"
---
# 实现Image组件的渐变模糊效果

#### 问题现象

Image组件如何基于图片内容实现模糊渐变和纯颜色遮罩渐变效果。

#### 背景知识

- linearGradientBlur为组件添加内容线性渐变模糊效果。
- linearGradient设置组件的颜色渐变效果，支持方向控制和多颜色配置。
- Stack：堆叠容器，子组件按照顺序依次入栈，后一个子组件覆盖前一个子组件。

#### 解决方案

方案一：可以通过linearGradientBlur设置组件的内容线性渐变模糊效果，具体可以参考官网案例[设置组件线性渐变模糊效果](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-image-effect#示例2设置组件线性渐变模糊效果)。

方案二：通过视觉叠加效果，使用Stack组件将线性渐变遮罩层叠加于图片之上，实现底部透明至不透明的视觉融合效果（可叠加多个渐变层）。

示例代码如下：

```
@Entry
@Component
struct demo {
  build() {
    Column({ space: 5 }) {
      Column() {
        Text('原始图片')
          .fontSize(30);
        // 本地资源，需自行替换
        Image($r('app.media.startIcon'))
          .width('100%')
          .height(300)
          .objectFit(ImageFit.Auto);
      };

      Text('渐变图片')
        .fontSize(30);
      Stack() {
        // 本地资源，需自行替换
        Image($r('app.media.startIcon'))
          .width('100%')
          .height(300)
          .objectFit(ImageFit.Auto);
        Row()
          .width('100%')
          .height(300)
          .linearGradient({
            direction: GradientDirection.Bottom,
            colors: [
              [0x1000000, 0],
              [0x1000000, 0.2],
              [0x2000000, 0.3],
              [0x2000000, 0.4],
              [0x2000000, 0.5],
              [0x2000000, 0.6],
              [0x0100000, 0.9],
              [0x0000000, 1.0]
            ]
          });
      }
      .alignContent(Alignment.Bottom);
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center);
  }
}
```

运行效果如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/qRFA2HVvQrCZoQiMlghzag/zh-cn_image_0000002628398642.png?HW-CC-KV=V1&HW-CC-Date=20261205T121431Z&HW-CC-Expire=31536000000&HW-CC-Sign=202FE93AC3C62923CB10B4C56CBDB1219535E0EC27C5E92F3CEEB9FE645EA6B5)

#### 总结

方案一可以为组件添加内容线性渐变模糊效果，实现类似毛玻璃的景深效果（如近实远虚、半透明模糊背景）；方案二为纯颜色渐变效果，实现两种或多种颜色的平滑过渡（如从白色渐变到黑色）。
