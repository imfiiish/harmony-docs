---
title: "What should I do if some text colors are displayed abnormally when I use a Text component to nest a Span component or use an attribute string to render text?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-387
fileName: faqs-arkui-387
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# What should I do if some text colors are displayed abnormally when I use a Text component to nest a Span component or use an attribute string to render text?

**Symptom**

1. When a **Span** component is nested in the **Text** component, subsequent texts in the text combination cannot be rendered properly.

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

**r** and **f** should be blue and red, respectively, but both appear blue.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/A48GCPTWQp22JgV1FVWpXw/en-us_image_0000002371388781.png?HW-CC-KV=V1&HW-CC-Date=20261205T130712Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2C3B8BE56D7652E5449CF694C87EE42780C675AA211927DCFF54E3A63DE3926)

2. When attribute strings are used to set different styles for the same text, the rendering result does not meet the expectation.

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

**sr** should be blue and **fff** should be yellow, but **srf** appears blue.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/qX_qDP6YRU2KueNiB12yPQ/en-us_image_0000002337590428.png?HW-CC-KV=V1&HW-CC-Date=20261205T130712Z&HW-CC-Expire=31536000000&HW-CC-Sign=337ECB0297C8A4782A72EE726BB82CEFB64878427BBCBAC772F62B0E91CF1FD0)

**Solution**

The **liga** attribute in [fontFeature](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#fontfeature12) is enabled by default. As a result, some characters are connected as a **glyph**, and the color display is abnormal. To solve this problem, you can disable the **liga** attribute.

The system's default font supports the following liga ligatures: Th, fb, ff, fb, ffb, ffh, ffi, ffk, ffl, fh, fi, fk, fl, rf, rt, rv, rx, ry.

Add the following code to the **Text** component to cancel ligature:

```
Text()
// ...
  .fontFeature("\"liga\" 0")
```
