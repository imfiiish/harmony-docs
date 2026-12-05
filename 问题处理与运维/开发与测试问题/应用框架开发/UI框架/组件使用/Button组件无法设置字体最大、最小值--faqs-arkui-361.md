---
title: "Button组件无法设置字体最大、最小值"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-361
fileName: faqs-arkui-361
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:42"
---
# Button组件无法设置字体最大、最小值

Button组件的[labelStyle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-button#labelstyle10)属性可以设置按钮标签文本和字体的样式。示例代码如下

```
@Entry
@Component
struct FontSizeButtonExample {
  @State text: string = 'hello';
  @State widthShortSize: number = 300;

  build() {
    Row() {
      Button(this.text)
        .width(this.widthShortSize)
        .height(100)
        //// Set the font size range to 20-40vp，Automatically adjust during actual rendering.
        .labelStyle({
          overflow: TextOverflow.Clip,
          maxLines: 1,
          minFontSize: 20,
          maxFontSize: 40,
          font: {
            size: 30,
            weight: FontWeight.Bolder,
            family: 'cursive',
            style: FontStyle.Italic
          }
        })
    }
  }
}
```

**参考链接**

[Button](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-button)
