---
title: "如何获取Text组件中文字的宽度"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-57
fileName: faqs-arkui-57
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:38"
---
# 如何获取Text组件中文字的宽度

使用@ohos.measure中的measureText()方法计算指定文本单行布局下的宽度。具体可参考如下代码：

```
@Entry
@Component
struct IndexTest {
  @State textWidth: number = this.getUIContext().getMeasureUtils().measureText({
    textContent: "Hello World",
    fontSize: '50px'
  })

  build() {
    Row() {
      Column() {
        Text(`The width of 'Hello World': ${this.textWidth}`)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

**参考链接**

[@ohos.measure (文本计算)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-measure)
