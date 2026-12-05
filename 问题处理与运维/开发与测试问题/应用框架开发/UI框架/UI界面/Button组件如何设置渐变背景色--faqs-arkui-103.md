---
title: "Button组件如何设置渐变背景色"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-103
fileName: faqs-arkui-103
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:38"
---
# Button组件如何设置渐变背景色

将Button的默认背景色设置为全透明，以确保渐变颜色正常显示。参考代码如下：

```
@Entry
@Component
struct Index {
  build() {
    Button('test')
      .width(200)
      .height(50)
      .backgroundColor('#00000000')
      .linearGradient({
        angle: 90,
        colors: [[0xff0000, 0.0], [0x0000ff, 0.3], [0xffff00, 1.0]]
      })
  }
}
```

**参考链接**

[Button](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-button)
