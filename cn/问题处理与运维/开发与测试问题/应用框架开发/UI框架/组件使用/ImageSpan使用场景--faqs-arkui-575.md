---
title: "ImageSpan使用场景"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-575
fileName: faqs-arkui-575
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:48"
---
# ImageSpan使用场景

#### 问题现象

如何实现下图中的追加评论效果？

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/q0ktzGYZQQerAI8Tl0qFcQ/zh-cn_image_0000002658791437.png?HW-CC-KV=V1&HW-CC-Date=20261205T121417Z&HW-CC-Expire=31536000000&HW-CC-Sign=2865FFF3785B22291DA7AA3503D0E522262A549DB5C88163F557980C781DC07B)

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/Y-ZRks9oRlmis7fpCoeelg/zh-cn_image_0000002628552050.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121417Z&HW-CC-Expire=31536000000&HW-CC-Sign=641FC82AF77395FDF2E37C4FA0C5D6AD92F219878FA8696125B242A015628B92)

#### 背景知识

- Span：作为Text、ContainerSpan组件的子组件，用于显示行内文本的组件。
- ImageSpan：Text、ContainerSpan组件的子组件，用于显示行内图片。

#### 解决方案

将图片换成镂空图，ImageSpan使用margin属性调整位置。

```
@Entry
@Component
struct ImageSpanExample {
  content: string = '到了绿湖底部，面上神色一动。';

  build() {
    Column() {
      Text() {
        Span("\n" + this.content)
          .fontSize(20)
        Span('  11  ')
        ImageSpan($r('app.media.startIcon'))  // 需开发者换成镂空的图
          .width('26vp')
          .height('26vp')
          .margin({ left: -27, bottom: -2 })
      }
    }
    .width('100%')
    .height('100%')
  }
}
```
