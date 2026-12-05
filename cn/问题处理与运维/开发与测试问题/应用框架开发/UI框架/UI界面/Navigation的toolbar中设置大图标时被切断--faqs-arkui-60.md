---
title: "Navigation的toolbar中设置大图标时被切断"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-60
fileName: faqs-arkui-60
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:38"
---
# Navigation的toolbar中设置大图标时被切断

当图片尺寸超过toolbar高度时，可通过scale属性进行缩放调整。参考代码如下：

```
@Entry
@Component
struct NavigationExample {
  build() {
    Column() {
      Navigation() {
      }.toolbarConfiguration(this.navigationToolbar)
    }
    .height('100%')
    .width('100%')
    .backgroundColor(Color.Gray)
  }

  @Builder
  navigationToolbar() {
    Row() {
      Column() {
        Image($r('app.media.icon')).width(24)
      }.layoutWeight(1)

      Column() {
        Image($r('app.media.icon')).width(24).scale({ x: 2, y: 2 })
      }.layoutWeight(1)

      Column() {
        Image($r('app.media.icon')).width(24)
      }.layoutWeight(1)
    }
    .height(34)
    .width('100%').backgroundColor(Color.White)
  }
}
```

**参考链接**

[图形变换](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-transformation)
