---
title: "Clipping Shapes (clipShape)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-clip-shape
fileName: arkts-clip-shape
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Geometric Shapes"
updated: "2026-12-02 11:50:45"
---
# Clipping Shapes (clipShape)

You can use the [clipShape](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sharp-clipping#clipshape12) API to clip components into desired shapes. After this API is called, only the portion of the component covered by the shape will remain, while the rest will be removed. The clipping shape itself is invisible.

Different shapes support different ranges of attributes. A path is one type of shape, along with others like ellipses and rectangles.

Path shapes do not support width and height settings. For details about attributes supported by each shape, see [@ohos.arkui.shape (Shape)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-shape).

The [fill](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-shape#fill) attribute of shapes has no effect on the **clipShape** API.

#### Clipping an Image into a Circle

Clip an image into a circle using **CircleShape**.

```
// xxx.ets
import { CircleShape } from '@kit.ArkUI';

@Entry
@Component
struct ClipShapeExample {
  build() {
    Column({ space: 15 }) {
      // Clip the image using a circle with a diameter of 280 px.
      // Replace $r('app.media.background') with the actual resource file.
      Image($r('app.media.background'))
        .clipShape(new CircleShape({ width: '280px', height: '280px' }))
        .width('500px').height('280px')

      // Clip the image using a circle with a diameter of 350 px.
      // Replace $r('app.media.background') with the actual resource file.
      Image($r('app.media.background'))
        .clipShape(new CircleShape({ width: '350px', height: '350px' }))
        .width('500px').height('370px')
    }
    .width('100%')
    .margin({ top: 15 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/m5fz_9rLTqK6qVKaaQ7pvQ/en-us_image_0000002800109280.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=55B589141DF89AF14866991150AE1D2FB3A3D7997452CD33E03DC5AA9C760D73)

#### Clipping an Image into an Ellipse

Clip an image into an ellipse using **EllipseShape**.

```
// xxx.ets
import { EllipseShape } from '@kit.ArkUI';

@Entry
@Component
struct ClipShapeExample {
  build() {
    Column({ space: 15 }) {
      // Replace $r('app.media.background') with the actual resource file.
      Image($r('app.media.background'))
        .clipShape(new EllipseShape({ width: '280px', height: '200px' }))
        .width('500px').height('400px')

      // Replace $r('app.media.background') with the actual resource file.
      Image($r('app.media.background'))
        .clipShape(new EllipseShape({ width: '380px', height: '280px' }))
        .width('500px').height('400px')
    }
    .width('100%')
    .margin({ top: 15 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/96GzkTMIQXK-gbJsp4-Qbw/en-us_image_0000002828549177.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A45689BB4F467BD217227AB39EB65874DDE3C684C7BA07CA589B7C58F355948)

#### Clipping an Image into a Rectangle

Clip an image into a rectangle using **RectShape**.

```
// xxx.ets
import { RectShape } from '@kit.ArkUI';

@Entry
@Component
struct ClipShapeExample {
  build() {
    Column({ space: 15 }) {
      // Replace $r('app.media.background') with the actual resource file.
      Image($r('app.media.background'))
        .clipShape(new RectShape({ width: '200px', height: '200px' }))
        .width('500px').height('400px')

      // Replace $r('app.media.background') with the actual resource file.
      Image($r('app.media.background'))
        .clipShape(new RectShape({ width: '380px', height: '280px' }))
        .width('500px').height('400px')
    }
    .width('100%')
    .margin({ top: 15 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/RdwXRgVdQhqPi2poz-DHfg/en-us_image_0000002828669103.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=99813726A7441DD120ACFC7A476694E2DC84C7D4B7F113E7E475E1B38DB5E52C)

#### Clipping an Image into Custom Shapes

Clip an image into custom shapes using **PathShape**.

```
// xxx.ets
import { PathShape } from '@kit.ArkUI';

@Entry
@Component
struct ClipShapeExample {
  build() {
    Column({ space: 15 }) {
      Row() {
        // Replace $r('app.media.background') with the actual resource file.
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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/PatVhUfET2yVqtjilAHQMA/en-us_image_0000002800269220.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BDF3FFC1C2AD708F93579643B6062051C7183A0F637392811F346C5E3637120)
