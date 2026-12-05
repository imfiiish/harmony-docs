---
title: "如何设置图片显示的分辨率"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-image-8
fileName: faqs-image-8
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 拍照和图片 > 图片处理（Image）"
updated: "2026-10-27 03:22:36"
---
# 如何设置图片显示的分辨率

可以通过[sourceSize](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-image#sourcesize)属性设置图片分辨率。实例代码如下，原图尺寸为1280×960，示例将图片解码为40×40。

```
@Entry
@Component
struct Index {
  build() {
    Column() {
      Row({ space: 50 }) {
        Image($r('app.media.example'))
          .sourceSize({
            width: 40,
            height: 40
          })
          .objectFit(ImageFit.ScaleDown)
          .aspectRatio(1)
          .width('25%')
          .border({ width: 1 })
          .overlay('width:40 height:40', { align: Alignment.Bottom, offset: { x: 0, y: 40 } })
      }
    }
  }
}
```
