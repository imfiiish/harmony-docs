---
title: "通用属性width是否支持设置变量"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-191
fileName: faqs-arkui-191
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:34"
---
# 通用属性width是否支持设置变量

通用属性width支持设置变量。

```
@Entry
@Component
struct Page1 {
  @State message: string = 'Hello';
  @State widthNum: number = 300;

  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
          .width(this.widthNum)
          .backgroundColor(Color.Blue)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

效果如下所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/jFnZMQuqTzSWMIxcNk5gPg/zh-cn_image_0000002624635822.png?HW-CC-KV=V1&HW-CC-Date=20261205T121416Z&HW-CC-Expire=31536000000&HW-CC-Sign=5590C3FB30B13C0A81E71F58A796D966A53A88CD7015B387694220F334F35117)
