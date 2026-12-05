---
title: "如何给UI组件设置不同情况下的属性"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-8
fileName: faqs-arkui-8
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:10"
---
# 如何给UI组件设置不同情况下的属性

使用if/else条件渲染设置组件属性值。具体可参考示例代码：

```
@Entry
@Component
struct TestHeightPage {
  @State message: string = 'Hello World';
  @State myHeight1: number = 30;
  @State myHeight2: number = 60;
  @State flag: boolean = false

  build() {
    Column() {
      Text(this.message)
        .fontSize(20)
        .fontWeight(FontWeight.Bold)
        .width('100%')
        .height(this.flag ? this.myHeight1 : this.myHeight2)
        .backgroundColor(Color.Orange)

      Button('Modify Text attribute height').onClick(() => {
        this.flag = !this.flag;
      }).margin({ top: 12 })
    }
    .height('100%')
  }
}
```

**参考链接**

[if/else：条件渲染](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-rendering-control-ifelse)
