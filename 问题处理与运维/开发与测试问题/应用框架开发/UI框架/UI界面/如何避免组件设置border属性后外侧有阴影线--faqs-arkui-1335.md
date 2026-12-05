---
title: "如何避免组件设置border属性后外侧有阴影线"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1335
fileName: faqs-arkui-1335
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:11"
---
# 如何避免组件设置border属性后外侧有阴影线

#### 问题现象

组件设置边框属性border后，边框外侧出现阴影线。

问题代码示例参考如下：

```
@Entry
@Component
struct NavigationPage {

  build() {
    Column() {
      Row()
        .height(300)
        .width(300)
        .backgroundColor('#0a59f7')
        .border({
          color: Color.White,
          radius: 100,
          width: 10
        })
    }
    .width('100%')
    .height('100%')
    .padding(24)
  }
}
```

问题效果预览：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/jOKVmWX-QQ6hX-OisXQpMg/zh-cn_image_0000002658959239.png?HW-CC-KV=V1&HW-CC-Date=20261205T121428Z&HW-CC-Expire=31536000000&HW-CC-Sign=A133425FB4C0D1DAE28D24DD3F018CD071C7611B50A1238E133CF27A39EE7A36)

#### 背景知识

- border用于设置组件的边框样式，包括边框宽度、颜色、圆角半径等。border的规格生效范围是组件内，与背景颜色重叠，属于双层绘制，当设置圆角半径较大，且设置了边框宽度时，由于抗锯齿像素是半透明像素的原因，无法遮挡下方内容，可能会出现背景颜色露出，外侧出现与背景色同色的线。
- outline用于设置组件的外描边样式。outline的规格生效范围在组件外，与组件的背景颜色分别绘制，不重叠。
- clipShape可以按指定形状裁剪组件，被裁剪的区域可以响应手势事件。

#### 解决方案

- 方案一：取消设置边框宽度，增加outline属性，以代替边框。由于outline规则在组件外，需要注意组件位置是否满足布局需要，可以通过外边距margin调整。
- 方案二：通过clipShape属性，将组件裁剪为期望的圆角样式。
  ```
  import { RectShape } from '@kit.ArkUI';
  const outLineWidth: number = 10;
  
  @Entry
  @Component
  struct BottomWithBar {
  
    build() {
      Column() {
        Row() {
          Text(`方案一`);
        }
        // 边框宽度10vp，取消后减少对应宽高
        .height(250)
        .width(250)
        .justifyContent(FlexAlign.Center)
        .backgroundColor('#0a59f7')
        .border({
          color: Color.White,
          radius: 100,
          // width:10，取消边框宽度设置。即无边框
        })
        // 新增outline属性
        .outline({
          width: outLineWidth,
          color: Color.White,
          radius: 100,
          style: OutlineStyle.SOLID
        })
        // 设置外边框，与outline宽度一致
        .margin(outLineWidth);
  
  
        Row() {
          Text(`方案二`);
        }
        .height(250)
        .width(250)
        .justifyContent(FlexAlign.Center)
        .backgroundColor('#0a59f7')
        .clipShape(
          new RectShape({
            radius: [80, 80, 80, 20] // 圆角尺寸，分别对应组件左上角、右上角、右下角、左下角
          })
            .height(200)
            .width(200));
      }
      .width('100%')
      .height('100%')
      .padding(24)
      .alignItems(HorizontalAlign.Center)
      .justifyContent(FlexAlign.SpaceAround);
    }
  }
  ```
  效果预览:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/D4vSxWTsSqqVnG2qb6-2Iw/zh-cn_image_0000002658839287.png?HW-CC-KV=V1&HW-CC-Date=20261205T121428Z&HW-CC-Expire=31536000000&HW-CC-Sign=C32E0CDF24385627737041405638982AD87BE8C57B1B5F3059316513D07DBCFB)

- 方案三：调整圆角半径，当圆角半径较小时，可以减轻外侧线的显示。

#### 常见FAQ

Q：设置border边框宽度之后出现的外侧阴影线是否属于Bug。

A：不属于Bug。对于两层绘制且拥有相同圆角时，由于抗锯齿像素是半透明像素的原因无法遮挡下层内容，这是GPU绘制正常原理，且在其他平台均有相同情况。
