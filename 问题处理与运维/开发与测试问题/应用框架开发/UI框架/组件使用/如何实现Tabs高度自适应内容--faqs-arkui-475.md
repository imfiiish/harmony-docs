---
title: "如何实现Tabs高度自适应内容"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-475
fileName: faqs-arkui-475
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:43"
---
# 如何实现Tabs高度自适应内容

可以给Tabs设置height('auto')。参考示例如下：

```
@Entry
@Component
struct Index {
  build() {
    Column() {
      Tabs() {
        TabContent() {
          Row() {
            Text('hello')
          }
          .width('100%')
        }
      }
      .height('auto')
      .barBackgroundColor(Color.Orange)
      .barHeight(0)
    }
    .height('100%')
    .width('100%')
  }
}
```
