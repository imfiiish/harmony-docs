---
title: "通过$r访问应用资源是否支持嵌套形式"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-102
fileName: faqs-arkui-102
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:19"
---
# 通过$r访问应用资源是否支持嵌套形式

$r当前不支持嵌套。第二个参数需使用ResourceManager获取应用资源的字符串。参考代码如下：

```
@Entry
@Component
struct Page16 {
  context = this.getUIContext();

  build() {
    Row() {
      Column() {
        Text($r('app.string.EntryAbility1_label2',
          this.context.getHostContext()!.resourceManager.getStringSync($r('app.string.EntryAbility_label'))))// path: resources\base\element\string.json
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

**参考链接**

[ResourceManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-resource-manager#resourcemanager)
