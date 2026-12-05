---
title: "形状裁剪（clipShape）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-clip-shape
fileName: arkts-clip-shape
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > ArkUI（方舟UI框架） > UI开发 (ArkTS声明式开发范式) > 几何图形绘制"
updated: "2026-11-30 07:11:03"
---
# 形状裁剪（clipShape）

可利用[clipShape](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-sharp-clipping#clipshape12)接口将组件裁剪为所需的形状。调用该接口后，可以保留该形状覆盖的组件部分，同时移除组件的其余部分。裁剪形状本身是不可见的。

不同的形状支持的属性范围不同，路径是一种形状，除此之外还有椭圆、矩形等形状。

路径的形状不支持设置宽度和高度，具体形状支持的属性参考具体[形状](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-shape)的文档。

形状中的[fill](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-shape#fill)属性对clipShape接口不生效。

#### 裁剪圆形

通过设置CircleShape，将图片裁剪为圆形。

```
// xxx.ets
import { CircleShape } from '@kit.ArkUI';

@Entry
@Component
struct ClipShapeExample {
  build() {
    Column({ space: 15 }) {
      // 用一个280px直径的圆对图片进行裁剪
      // 请将$r('app.media.background')替换为实际资源文件
      Image($r('app.media.background'))
        .clipShape(new CircleShape({ width: '280px', height: '280px' }))
        .width('500px').height('280px')

      // 用一个350px直径的圆对图片进行裁剪
      // 请将$r('app.media.background')替换为实际资源文件
      Image($r('app.media.background'))
        .clipShape(new CircleShape({ width: '350px', height: '350px' }))
        .width('500px').height('370px')
    }
    .width('100%')
    .margin({ top: 15 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/HS9RBLmGQ0iMKVMP7R8U3A/zh-cn_image_0000002797991504.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=74A10A01D1DEEE943D13ABBA566FB0A7A36217FC3075CCD4ACF76625A8415D21)

#### 裁剪椭圆形

通过设置EllipseShape，将图片裁剪为椭圆形。

```
// xxx.ets
import { EllipseShape } from '@kit.ArkUI';

@Entry
@Component
struct ClipShapeExample {
  build() {
    Column({ space: 15 }) {
      // 请将$r('app.media.background')替换为实际资源文件
      Image($r('app.media.background'))
        .clipShape(new EllipseShape({ width: '280px', height: '200px' }))
        .width('500px').height('400px')

      // 请将$r('app.media.background')替换为实际资源文件
      Image($r('app.media.background'))
        .clipShape(new EllipseShape({ width: '380px', height: '280px' }))
        .width('500px').height('400px')
    }
    .width('100%')
    .margin({ top: 15 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/bsE0kbfOQP2VwaXHZniuHA/zh-cn_image_0000002826631375.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=E985827176FDA7A540B37CF8C40AAF5BD27CEB7755EE08FC9BE202BF5A047F6E)

#### 裁剪矩形

通过设置RectShape，将图片裁剪为矩形。

```
// xxx.ets
import { RectShape } from '@kit.ArkUI';

@Entry
@Component
struct ClipShapeExample {
  build() {
    Column({ space: 15 }) {
      // 请将$r('app.media.background')替换为实际资源文件
      Image($r('app.media.background'))
        .clipShape(new RectShape({ width: '200px', height: '200px' }))
        .width('500px').height('400px')

      // 请将$r('app.media.background')替换为实际资源文件
      Image($r('app.media.background'))
        .clipShape(new RectShape({ width: '380px', height: '280px' }))
        .width('500px').height('400px')
    }
    .width('100%')
    .margin({ top: 15 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/q7QZAZWiRjqPGenv2rIMZQ/zh-cn_image_0000002826511431.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=4908394272AFE1C3B34811BDF2AD77604FF9762046CBD4683D850B03DC840AE1)

#### 裁剪不规则形状

通过设置PathShape，将图片裁剪为不规则形状。

```
// xxx.ets
import { PathShape } from '@kit.ArkUI';

@Entry
@Component
struct ClipShapeExample {
  build() {
    Column({ space: 15 }) {
      Row() {
        // 请将$r('app.media.background')替换为实际资源文件
        Image($r('app.media.background'))
          .clipShape(new PathShape({ commands: 'M0 0 H400 V200 H0 Z' }))
          .width('500px').height('300px')
      }
      .clip(true)
      .borderRadius(20)
    }
    .width('100%')
    .margin({ top: 15 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/GnLuXLS-QwyD_-DyrfZ0nw/zh-cn_image_0000002798151436.png?HW-CC-KV=V1&HW-CC-Date=20261205T121143Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F636E01FF7FC5C833B59CA9505214AE89FBF99067D57A632554AA26549231BC)
