---
title: "组件背景拉伸常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/arkui-uimana-faq-0009
fileName: arkui-uimana-faq-0009
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面 > 常见问题"
updated: "2026-10-27 03:22:03"
---
# 组件背景拉伸常见问题

**Q：给Text组件设置一个点九图的聊天气泡背景，聊天气泡根据内容自动拉伸时，聊天气泡边上会变形、失真，如何解决？**

**A**：

方案一：通过设置Image组件的[resizable](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-image#resizable11)属性实现图片的安全拉伸效果。

示例代码如下：

通过@Builder装饰器封装容器背景样式，根据点九图设置合适的Image组件拉伸属性resizable。

```
@Builder
function bubbleBackground() {
  // .9图地址
  Image($r('app.media.imageresizable_border'))
    .objectFit(ImageFit.Fill)
    .resizable({
      slice: {
        top: 3,
        bottom: 3,
        left: 5,
        right: 5
      }
    })
    .width('100%')
    .height('100%')
}
```

给容器组件Column/Row设置background属性为bubbleBackground函数，Text作为其子组件。

```
Column() {
        Text('200减30券')
          .fontColor('#0A59F7')
      }
      .padding(3)
      .background(bubbleBackground)
```

方案二：HarmonyOS支持[图片边框设置](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-border-image)，通过给Text组件设置[borderImage](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-border-image#borderimage)属性，实现图片自适应拉伸的效果，实现类似点九图的效果。

示例代码如下：

```
Text('满5000减4000')
        .fontColor('#0A59F7')
        .textAlign(TextAlign.Center)
        .margin({ top: 20 })
        .padding(3)
        .borderImage({
          source: $r('app.media.imageresizable_border'),
          slice: {
            top: 3,
            bottom: 3,
            left: 5,
            right: 5
          },
          width: {
            top: 3,
            bottom: 3,
            left: 5,
            right: 5
          },
          repeat: RepeatMode.Stretch,
          fill: true
        })
```

完整代码：

```
@Builder
function bubbleBackground() {
  // .9图地址
  Image($r('app.media.imageresizable_border'))
    .objectFit(ImageFit.Fill)
    .resizable({
      slice: {
        top: 3,
        bottom: 3,
        left: 5,
        right: 5
      }
    })
    .width('100%')
    .height('100%')
}

@Entry
@Component
struct NinePatchPage {
  build() {
    Column() {
      Column() {
        Text('200减30券')
          .fontColor('#0A59F7')
      }
      .padding(3)
      .background(bubbleBackground)

      Column() {
        Text('满减')
          .fontColor('#0A59F7')
      }
      .margin({ top: 20 })
      .padding(3)
      .background(bubbleBackground)

      Text('满5000减4000')
        .fontColor('#0A59F7')
        .textAlign(TextAlign.Center)
        .margin({ top: 20 })
        .padding(3)
        .borderImage({
          source: $r('app.media.imageresizable_border'),
          slice: {
            top: 3,
            bottom: 3,
            left: 5,
            right: 5
          },
          width: {
            top: 3,
            bottom: 3,
            left: 5,
            right: 5
          },
          repeat: RepeatMode.Stretch,
          fill: true
        })
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center)
    .alignItems(HorizontalAlign.Center)
  }
}
```

效果图如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/PWvIrGExQ6qpbxoBCbQ37Q/zh-cn_image_0000002765916856.png?HW-CC-KV=V1&HW-CC-Date=20261205T121425Z&HW-CC-Expire=31536000000&HW-CC-Sign=B697D99AB1A46C7F99739C6598E0068AE8B0E0380D7DE4022D06FA0F0483A6E3)
