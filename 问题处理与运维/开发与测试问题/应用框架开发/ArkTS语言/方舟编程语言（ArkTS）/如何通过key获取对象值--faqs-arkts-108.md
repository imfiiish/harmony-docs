---
title: "如何通过key获取对象值"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-108
fileName: faqs-arkts-108
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:36"
---
# 如何通过key获取对象值

ArkTS中不支持通过索引访问字段，要使用索引的话可以考虑Record<key, value>，参考代码如下：

```
class Student {
  data: Record<string, string> = { 'name': 'aaa', 'age': 'bbb' };
}

@Entry
@Component
struct KeyObject {
  build() {
    Column() {
      Button('click')
        .onClick(() => {
          let student = new Student();
          console.info(`${student.data['name']}`);
        })
    }
    .justifyContent(FlexAlign.Center)
    .alignItems(HorizontalAlign.Center)
    .width('100%')
    .height('100%')
  }
}
```
