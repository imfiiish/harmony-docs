---
title: "使用Text嵌套Span或者使用属性字符串渲染文本，部分文本颜色显示异常"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-387
fileName: faqs-arkui-387
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:42"
---
# 使用Text嵌套Span或者使用属性字符串渲染文本，部分文本颜色显示异常

**问题现象**

1、使用Text嵌套Span时，文本组合会导致后续文字的颜色无法正常渲染。

```
@Entry
@Component
struct Index {
  build() {
    Column() {
      Text() {
        Span('r')
          .fontColor(Color.Blue)
        Span('f')
          .fontColor(Color.Red)
      }
      .fontSize(50)
    }
    .width('100%')
    .height('100%')
  }
}
```

预期效果应为r显示蓝色、f显示红色，但实际rf都显示为蓝色：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/FJsi1wPLSdK1EZErnxchRg/zh-cn_image_0000002624635842.png?HW-CC-KV=V1&HW-CC-Date=20261205T121416Z&HW-CC-Expire=31536000000&HW-CC-Sign=E96E1345A04ADF6E57D16D57C54873E8B4B2F82D26C5645B320617B6B28C1E4D)

2、使用属性字符串，同段文本设置不同样式后，与预期渲染结果不符。

```
import { LengthMetrics } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  textController: TextController = new TextController();

  async onPageShow() {
    let style1: MutableStyledString = new MutableStyledString('');
    style1.appendStyledString(new StyledString('sr', [{
      start: 0,
      length: 2,
      styledKey: StyledStringKey.FONT,
      styledValue: new TextStyle({ fontColor: Color.Blue, fontSize: LengthMetrics.px(150) })
    }]));
    style1.appendStyledString(new StyledString('fff', [{
      start: 0,
      length: 5,
      styledKey: StyledStringKey.FONT,
      styledValue: new TextStyle({ fontColor: Color.Orange, fontSize: LengthMetrics.px(150) })
    }]));
    this.textController.setStyledString(style1);
  }

  build() {
    Row() {
      Column() {
        Text(undefined, { controller: this.textController })
          .fontSize(30)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

预期结果应该是sr为蓝色，fff为黄色，实际srf结合为蓝色。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/wV5i5GoJTEi-7X6Fe8yPjQ/zh-cn_image_0000002624475938.png?HW-CC-KV=V1&HW-CC-Date=20261205T121416Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C0205DD6386320E1CB449749A92526B9E7D0EF57161382670A0A0A8D5C7A516)

**解决措施**

此问题与[fontFeature](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-text#fontfeature12)有关，fontFeature 中的 "liga" 属性默认开启, 导致部分字符发生连接, 两个码点匹配到一个glyph，因此颜色展示异常，可禁用 "liga": "\"liga\" 0"。

系统默认字体支持的liga连字：Th fb ff fb ffb ffh ffi ffk ffl fh fi fk fl rf rt rv rx ry。

在对应的Text组件上添加如下代码，即可取消连字：

```
Text()
// ...
  .fontFeature("\"liga\" 0")
```
