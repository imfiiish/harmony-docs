---
title: "Text Display (Text/Span)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-text-display
fileName: arkts-common-components-text-display
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Text"
updated: "2026-12-02 11:50:25"
---
# Text Display (Text/Span)

The **Text** component is used to display textual content. It can be bound to a custom text selection menu, allowing users to select features as needed. Additionally, you can extend this custom menu to add more options, further enhancing user experience. The **Span** component is used to display inline text.

For details, see the API documentation for [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) and [Span](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-span).

For details, see [FAQs About Text Display (Text/Span)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-text-faq#faqs-about-text-display-textspan).

#### Creating Text

You can create text in either of the following ways:

- Entering strings
  ```
  Text('I am a piece of text')
  ```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/47EsWIm4ThmGIOlNMMIccQ/en-us_image_0000002828549005.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=483BBB3D63FF10B85BE8B0798C986BDB4087161E4A2E02465EA8F4078EA889C2)

- Referencing Resource objects
  Resource reference types can be created using $r. The resource file is located at **/resources/base/element/string.json** with the following content:
  ```
  {
    "string": [
      {
        "name": "module_desc",
        "value": "Module description"
      }
    ]
  }
  ```
  ```
  // Replace $r('app.string.module_desc') with the actual resource file. In this example, the value in the resource file is "Module description."
  Text($r('app.string.module_desc'))
    .baselineOffset(0)
    .fontSize(30)
    .border({ width: 1 })
    .padding(10)
    .width(300)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/lRCajXCcQie_FGWxqVAABg/en-us_image_0000002828668933.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8F53104CA91FF3E4092D1009635C20F69D6E61447B57585712FD50E5321C0FF)

#### Adding Child Components

The [Span](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-span) component can only act as a child of the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) and [RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor) components. You can add one or more **Span** child components to a **Text** component to display a piece of information, such as the product description and statement of commitment.

- Creating a **Span** component
  A **Span** component is only visible when embedded within a **Text** component. Using a **Span** independently displays no content. If both **Text** and **Span** content are configured, the **Span** content overrides the **Text** content.
  ```
  // Replace $r('app.string.TextSpan_textContent_text') with the actual resource file. In this example, the value in the resource file is "I am Text."
  Text($r('app.string.TextSpan_textContent_text')) {
    // Replace $r('app.string.TextSpan_textContent_span') with the actual resource file. In this example, the value in the resource file is "I am Span."
    Span($r('app.string.TextSpan_textContent_span'))
  }
  .padding(10)
  .borderWidth(1)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/fERBE4NDRqSmsPO3x_Mj_g/en-us_image_0000002800269050.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=6729ECEDF9CA80379296C574C2EF8A2B7B34D2BB5633A4AD6B71A0DEDFCC4724)
- Setting the text decoration
  Use the [decoration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-span#decoration) attribute to set the style and color of the text decorative line.
  ```
  Text() {
    // Replace $r('app.string.TextSpan_textContent_span_one') with the actual resource file. In this example, the value in the resource file is "I am Span1."
    Span($r('app.string.TextSpan_textContent_span_one'))
      .fontSize(16)
      .fontColor(Color.Grey)
      .decoration({ type: TextDecorationType.LineThrough, color: Color.Red })
    // Replace $r('app.string.TextSpan_textContent_span_two') with the actual resource file. In this example, the value in the resource file is "I am Span2."
    Span($r('app.string.TextSpan_textContent_span_two'))
      .fontColor(Color.Blue)
      .fontSize(16)
      .fontStyle(FontStyle.Italic)
      .decoration({ type: TextDecorationType.Underline, color: Color.Black })
    // Replace $r('app.string.TextSpan_textContent_span_three') with the actual resource file. In this example, the value in the resource file is "I am Span3."
    Span($r('app.string.TextSpan_textContent_span_three'))
      .fontSize(16)
      .fontColor(Color.Grey)
      .decoration({ type: TextDecorationType.Overline, color: Color.Green })
  }
  .borderWidth(1)
  .padding(10)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/rEIXBNqdTh2ouXII8qwALg/en-us_image_0000002800109112.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=43240D8ED2181DDCE6D01A0313260D9CA5A2CAE6D0C4195A8E7E4D6A64C54059)
- Use the [textCase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-span#textcase) attribute to set the text case.
  ```
  Text() {
    Span('I am Upper-span').fontSize(12)
      .textCase(TextCase.UpperCase)
  }
  .borderWidth(1)
  .padding(10)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/6d71rmZnTMKddPhEFY4bLw/en-us_image_0000002828549007.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=54E6EAFF08535FE4C2DD373CE9B51B9401E0C7029F63A61137690BE18134D7E6)
- Adding events
  Because **Span** components do not have independent size information, they only support the [onClick](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click#onclick) and [onHover](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-hover#onhover) events.
  ```
  // xxx.ets
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  @Entry
  @Component
  struct TextSpanOnHover {
    @State textStr1: string = '';
    @State textStr2: string = '';
  
    build() {
      NavDestination() {
        Row() {
          Column() {
            Text() {
              Span('I am Upper-span')
                .textCase(TextCase.UpperCase)
                .fontSize(30)
                .onClick(() => {
                  hilog.info(0x0000, 'Sample_TextComponent', 'Span onClick is triggering');
                  this.textStr1 = 'Span onClick is triggering';
                })
                .onHover(() => {
                  hilog.info(0x0000, 'Sample_TextComponent', 'Span onHover is triggering');
                  this.textStr2 = 'Span onHover is triggering';
                })
            }
  
            Text('onClick: ' + this.textStr1)
              .fontSize(20)
            Text('onHover: ' + this.textStr2)
              .fontSize(20)
          }.width('100%')
        }
        .height('100%')
      }
      // ···
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/AzumCp2PQJCtU-fmW41caQ/en-us_image_0000002828668935.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=3ED8CEEDD63D98988B84590F6E90F7CB3B6015B33A6DDA0ED678ACCBB91B3037)

#### Creating a Custom Text Style

The **Text** component supports custom text style configuration. The following table lists the key attributes for text styling.

| Name | Description |
| --- | --- |
| baselineOffset | Offset of the text baseline. |
| contentTransition | Digital flip animation effect. |
| copyOption | Whether text can be copied and pasted. |
| decoration | Text decoration, such as the line style, color, and thickness. |
| enableAutoSpacing | Whether to enable automatic spacing between Chinese and Western characters. |
| enableDataDetector | Whether to enable recognition for special entities within the text. |
| font | Font-related attributes. |
| fontColor | Text color. |
| fontFamily | Font family. |
| fontFeature | Typographic features, such as numeric width adjustment. |
| fontSize | Font size. |
| fontStyle | Font style. |
| fontWeight | Font weight. |
| halfLeading | Whether half leading is enabled. |
| heightAdaptivePolicy | Font size adjustment strategy for adaptive text layout. |
| letterSpacing | Letter spacing. |
| lineHeight | Line height. |
| lineSpacing | Spacing between lines. |
| marqueeOptions | Marquee behavior, including the enabled status, step, loop count, and direction. |
| maxFontSize | Maximum font size for adaptive scaling. |
| maxLines | Maximum number of visible lines. |
| minFontSize | Minimum font size for adaptive scaling. |
| optimizeTrailingSpace | Whether to optimize trailing spaces at line endings. |
| privacySensitive | Whether to enable privacy mode on widgets. |
| shaderStyle | Gradient color effect. |
| textCase | Text case conversion. |
| textAlign | Horizontal alignment mode of text paragraphs. |
| textIndent | Indent of the first line of text. |
| textOverflow | Handling of overflow text. |
| textSelectable | Whether text can be selected. |
| textVerticalAlign | Vertical alignment mode of text paragraphs. |
| wordBreak | Word breaking rule. |

The following examples demonstrate usage of common APIs.

- Use the [textAlign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#textalign) attribute to set the alignment mode of text.
  ```
  // Replace $r('app.string.TextAlign_Start') with the actual resource file. In this example, the value in the resource file is "Left-aligned."
  Text($r('app.string.TextAlign_Start'))
    .width(300)
    .textAlign(TextAlign.Start)
    .border({ width: 1 })
    .padding(10)
  // Replace $r('app.string.TextAlign_Center') with the actual resource file. In this example, the value in the resource file is "Center-aligned."
  Text($r('app.string.TextAlign_Center'))
    .width(300)
    .textAlign(TextAlign.Center)
    .border({ width: 1 })
    .padding(10)
  // Replace $r('app.string.TextAlign_End') with the actual resource file. In this example, the value in the resource file is "Right-aligned."
  Text($r('app.string.TextAlign_End'))
    .width(300)
    .textAlign(TextAlign.End)
    .border({ width: 1 })
    .padding(10)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/yVYaZgHhSUaiK8YFwjteaA/en-us_image_0000002800269052.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DD748AE5979ECD58D0FEF7B615445F2C60988EF4AA8D57BF66AFB703F94346D)
- Use the [textOverflow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#textoverflow) attribute to set the display mode for when the text is too long. This attribute must be used together with [maxLines](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#maxlines). By default, the text is automatically wrapped. Since API version 18, when text overflow is set to marquee mode, you can configure marquee parameters such as enabled status, scroll step, loop count, and direction.
  ```
  Text('This is the setting of textOverflow to Clip text content This is the setting of textOverflow ' +
    'to None text content. This is the setting of textOverflow to Clip text content This is the setting ' +
    'of textOverflow to None text content.')
    .width(250)
    .textOverflow({ overflow: TextOverflow.None })
    .maxLines(1)
    .fontSize(12)
    .border({ width: 1 })
    .padding(10)
  // The value in the 'app.string.CustomTextStyle_textContent_epsis' resource file is
  // 'I am extra long text, with an ellipse displayed for any excess.'
  Text($r('app.string.CustomTextStyle_textContent_epsis'))
    .width(250)
    .textOverflow({ overflow: TextOverflow.Ellipsis })
    .maxLines(1)
    .fontSize(12)
    .border({ width: 1 })
    .padding(10)
  // The value in the 'app.string.CustomTextStyle_textContent_marq' resource file is
  // 'When the text overflows its size,
  // the text is displayed in scrolling mode.'
  Text($r('app.string.CustomTextStyle_textContent_marq'))
    .width(250)
    .textOverflow({ overflow: TextOverflow.MARQUEE })
    .maxLines(1)
    .fontSize(12)
    .border({ width: 1 })
    .padding(10)
  // The value in the 'app.string.CustomTextStyle_textContent_marq_def' resource file is
  // 'When text exceeds its container dimensions, it scrolls to display fully.
  // Custom marquee parameters can be configured.'
  Text($r('app.string.CustomTextStyle_textContent_marq_def'))
    .width(250)
    .textOverflow({ overflow: TextOverflow.MARQUEE })
    .maxLines(1)
    .fontSize(12)
    .border({ width: 1 })
    .padding(10)
    .marqueeOptions({
      start: true,
      fromStart: true,
      step: 6,
      loop: -1,
      delay: 0,
      fadeout: false,
      marqueeStartPolicy: MarqueeStartPolicy.DEFAULT
    })
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/V9d-BULkRqaFqst26vtK8Q/en-us_image_0000002800109114.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=4283A99402FB13367F455CBC7EEEB44BB4187114AC32AA0010C2EC912F819E95)
- Use the [lineHeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#lineheight) attribute to set the text line height.
  ```
  Text('This is the text with the line height set. This is the text with the line height set.')
    .width(300).fontSize(12).border({ width: 1 }).padding(10)
  Text('This is the text with the line height set. This is the text with the line height set.')
    .width(300)
    .fontSize(12)
    .border({ width: 1 })
    .padding(10)
    .lineHeight(20)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/WfTDiZTsQOqjj3Ml1OGvMw/en-us_image_0000002828549009.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B108826700136D837E95FB1E56100EF348DA3BAC72E74AC484BAB3E35AD31CF)
- Use the [decoration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#decoration) attribute to set the style, color, and thickness of the text decoration line.
  ```
  Text('This is the text')
    .decoration({
      type: TextDecorationType.LineThrough,
      color: Color.Red
    })
    .borderWidth(1).padding(15).margin(5)
  Text('This is the text')
    .decoration({
      type: TextDecorationType.Overline,
      color: Color.Red
    })
    .borderWidth(1).padding(15).margin(5)
  Text('This is the text')
    .decoration({
      type: TextDecorationType.Underline,
      color: Color.Red
    })
    .borderWidth(1).padding(15).margin(5)
  Text('This is the text')
    .decoration({
      type: TextDecorationType.Underline,
      color: Color.Blue,
      style: TextDecorationStyle.DASHED
    })
    .borderWidth(1).padding(15).margin(5)
  Text('This is the text')
    .decoration({
      type: TextDecorationType.Underline,
      color: Color.Blue,
      style: TextDecorationStyle.DOTTED
    })
    .borderWidth(1).padding(15).margin(5)
  Text('This is the text')
    .decoration({
      type: TextDecorationType.Underline,
      color: Color.Blue,
      style: TextDecorationStyle.DOUBLE
    })
    .borderWidth(1).padding(15).margin(5)
  Text('This is the text')
    .decoration({
      type: TextDecorationType.Underline,
      color: Color.Blue,
      style: TextDecorationStyle.WAVY,
      thicknessScale: 4
    })
    .borderWidth(1).padding(15).margin(5)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/92eaXeB_QWKOyMW-O-4JDQ/en-us_image_0000002828668937.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC348060C8DB3859DCAD8262B154F4EDF61A60EE8EF5F7A052969B0C38A4240C)
- Use the [baselineOffset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#baselineoffset) attribute to set the baseline offset of the text.
  ```
  Text('This is the text content with baselineOffset 0.')
    .baselineOffset(0)
    .fontSize(12)
    .border({ width: 1 })
    .padding(10)
    .width('100%')
    .margin(5)
  Text('This is the text content with baselineOffset 30.')
    .baselineOffset(30)
    .fontSize(12)
    .border({ width: 1 })
    .padding(10)
    .width('100%')
    .margin(5)
  Text('This is the text content with baselineOffset -20.')
    .baselineOffset(-20)
    .fontSize(12)
    .border({ width: 1 })
    .padding(10)
    .width('100%')
    .margin(5)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/kEq0Fjh7SvaMx7gdNdY47A/en-us_image_0000002800269054.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B94CFC35D62F2F921E36AB65EA5C1A30F05EF6A6379CC0E582D5650DAA488AC)
- Use the [letterSpacing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#letterspacing) attribute to set the letter spacing.
  ```
  Text('This is the text content with letterSpacing 0.')
    .letterSpacing(0)
    .fontSize(12)
    .border({ width: 1 })
    .padding(10)
    .width('100%')
    .margin(5)
  Text('This is the text content with letterSpacing 3.')
    .letterSpacing(3)
    .fontSize(12)
    .border({ width: 1 })
    .padding(10)
    .width('100%')
    .margin(5)
  Text('This is the text content with letterSpacing -1.')
    .letterSpacing(-1)
    .fontSize(12)
    .border({ width: 1 })
    .padding(10)
    .width('100%')
    .margin(5)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/HUYCbbo1TLCOjqFHF8UONg/en-us_image_0000002800109116.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=C26D250E115BF0BF8D93DF9EC8A9F9F48DA568CC7C39919D15CA804C9E4E0E5D)
- Use the [minFontSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#minfontsize) and [maxFontSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#maxfontsize) attributes to adaptively adjust the font size.
  **minFontSize** and **maxFontSize** specify the minimum and maximum font size, respectively. For the settings to take effect, these attributes must be used together with [maxLines](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#maxlines) or layout constraint settings.
  ```
  /* Replace $r('app.string.CustomTextStyle_textContent_one_style') with the actual resource file.
   * In this example, the value of this resource file is "My max font size is 30, min font size is 5, width is 250, maxLines is 1".
   */
  Text($r('app.string.CustomTextStyle_textContent_one_style'))
    .width(250)
    .maxLines(1)
    .maxFontSize(30)
    .minFontSize(5)
    .border({ width: 1 })
    .padding(10)
    .margin(5)
  /* Replace $r('app.string.CustomTextStyle_textContent_two_style') with the actual resource file.
   * In this example, the value of this resource file is "My max font size is 30, min font size is 5, width is 250, maxLines is 2".
   */
  Text($r('app.string.CustomTextStyle_textContent_two_style'))
    .width(250)
    .maxLines(2)
    .maxFontSize(30)
    .minFontSize(5)
    .border({ width: 1 })
    .padding(10)
    .margin(5)
  /* Replace $r('app.string.CustomTextStyle_textContent_no_max') with the actual resource file.
   * In this example, the value of this resource file is "My max font size is 30, min font size is 15, width is 250, height is 50".
   */
  Text($r('app.string.CustomTextStyle_textContent_no_max'))
    .width(250)
    .height(50)
    .maxFontSize(30)
    .minFontSize(15)
    .border({ width: 1 })
    .padding(10)
    .margin(5)
  /* Replace $r('app.string.CustomTextStyle_textContent_high') with the actual resource file.
   * In this example, the value of this resource file is "My max font size is 30, min font size is 15, width is 250, height is 100".
   */
  Text($r('app.string.CustomTextStyle_textContent_high'))
    .width(250)
    .height(100)
    .maxFontSize(30)
    .minFontSize(15)
    .border({ width: 1 })
    .padding(10)
    .margin(5)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/gWIwk3DMTRWSPAV2CpgO-w/en-us_image_0000002828549011.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=300A2BD9FC6BC8F0390AC6A0A13102306D6F4C12258BB51184BC352FBE4A7E3F)
- Use the [textCase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#textcase) attribute to set the text case.
  ```
  Text('This is the text content with textCase set to Normal.')
    .textCase(TextCase.Normal)
    .border({ width: 1 })
    .padding(10)
    .margin(5)
  
  // The text is displayed in lowercase.
  Text('This is the text content with textCase set to LowerCase.')
    .textCase(TextCase.LowerCase)
    .border({ width: 1 })
    .padding(10)
    .margin(5)
  
  // The text is displayed in uppercase.
  Text('This is the text content with textCase set to UpperCase.')
    .textCase(TextCase.UpperCase)
    .border({ width: 1 })
    .padding(10)
    .margin(5)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/FvKZSrqMSIqkAW0pXmzJGQ/en-us_image_0000002828668939.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=64255E8F9554F2DB9140B9FA65B26FFA4FB611901CC756D5E5347B4012EEFFB8)
- Use the [copyOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#copyoption9) attribute to set whether copy and paste is allowed.
  ```
  // Replace $r('app.string.CustomTextStyle_textContent_incopy') with the actual resource file. In this example, the value in the resource file is "This text can be copied."
  Text($r('app.string.CustomTextStyle_textContent_incopy'))
    .fontSize(30)
    .copyOption(CopyOptions.InApp)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/7_5PpNTPRneimXmlAzlZAQ/en-us_image_0000002800269056.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=56AEC33215AB64EEA16114441F2D696A7EF7E82CB9B0E67F6FF0553D02435715)
- Via the [fontFamily](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#fontfamily) attribute, set the text font family. The app currently supports the 'HarmonyOS Sans' font and [custom font registration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-font).
  ```
  Text('This is the text content with fontFamily')
    .fontSize(30)
    .fontFamily('HarmonyOS Sans')
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/aKqvMvehTLmVfj3qqkOqaA/en-us_image_0000002800109118.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0000DB985D293EE43F76FD6B7BAE3EA50C95D2B5D89DE382CF7ADA560C8D0EA)
- Since API version 20, you can use the [contentTransition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#contenttransition20) attribute to configure digital flip animation effects.
  ```
  @Entry
  @Component
  struct ContentTransitionDemo {
    private static readonly INITIAL_SCORE: number = 98;
    @State number: number = ContentTransitionDemo.INITIAL_SCORE;
    @State numberTransition: NumericTextTransition =
      new NumericTextTransition({ flipDirection: FlipDirection.DOWN, enableBlur: false });
    build() {
      NavDestination() {
        Column() {
          Text(this.number + '')
            .borderWidth(1)
            .fontSize(40)
            .contentTransition(this.numberTransition)
          Button('change number')
            .onClick(() => {
              this.number++
            })
            .margin(10)
        }
        .width('100%')
        .height('100%')
      }
      // ···
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/-wtQjV7LQxiQSj6jDllZlw/en-us_image_0000002828549013.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F016C43B51EE5F2658ED1FF10DEB8DC9D4EC89DB2CEB6E3CDE66181E71FB65F)
- Since API version 20, you can use [optimizeTrailingSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#optimizetrailingspace20) to control whether trailing spaces at the end of each line are optimized during text layout. This addresses alignment issues caused by trailing spaces.
  ```
  Column() {
    // Trailing spaces at the end of each line are optimized.
    Text('Trimmed space enabled     ')
      .fontSize(30)
      .fontWeight(FontWeight.Bold)
      .margin({ top: 20 })
      .optimizeTrailingSpace(true)
      .textAlign(TextAlign.Center)
    // Trailing spaces at the end of each line are not optimized.
    Text('Trimmed space disabled     ')
      .fontSize(30)
      .fontWeight(FontWeight.Bold)
      .margin({ top: 20 })
      .optimizeTrailingSpace(false)
      .textAlign(TextAlign.Center)
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/iTTaK5JsTguq8pYIodfJBQ/en-us_image_0000002828668941.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=014D3F5C76AA748A94B2399903EF104ABB1F5F76ED6E0EA3CCD993D907C8BB18)
- Since API version 20, you can use [lineSpacing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#linespacing20) to configure text line spacing. If [LineSpacingOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#linespacingoptions20) is not specified, line spacing is applied above the first line and below the last line by default. When **onlyBetweenLines** is set to **true**, line spacing is applied only between lines, with no extra spacing above the first line.
  ```
  import { LengthMetrics } from '@kit.ArkUI';
  
  @Extend(Text)
  function style() {
    .width(250)
    .height(100)
    .maxFontSize(30)
    .minFontSize(15)
    .border({ width: 1 })
  }
  
  @Entry
  @Component
  struct LineSpacing {
    build() {
      NavDestination() {
        Column() {
          Text('The line spacing of this context is set to 20_px, and the spacing is effective only between the lines.')
            .lineSpacing(LengthMetrics.px(20), { onlyBetweenLines: true })
            .style()
        }
      }
      // ···
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/dBu3G4BJRBiBdrcP9l2o_w/en-us_image_0000002800269058.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=641AB9906A07D9F507318AF1D547F5982E5B8F4AE0850E5D1BA70F50F1862334)
- Since API version 20, you can use [enableAutoSpacing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#enableautospacing20) to enable or disable automatic spacing between Chinese and English characters.
  ```
  @Entry
  @Component
  struct EnableAutoSpacing {
    @State enableSpacing: boolean = false;
  
    build() {
      NavDestination() {
      Column() {
        Row({ space: 20 }) {
          // Replace $r('app.string.Enable_automatic_spacing') with the actual resource file. In this example, the value in the resource file is "Enable automatic spacing."
          Button($r('app.string.Enable_automatic_spacing'))
            .onClick(() => this.enableSpacing = true)
            .backgroundColor(this.enableSpacing ? '#4CAF50' : '#E0E0E0')
            .fontColor(this.enableSpacing ? Color.White : Color.Black)
          // Replace $r('app.string.off_automatic_spacing') with the actual resource file. In this example, the value in the resource file is "Disable automatic spacing."
          Button($r('app.string.off_automatic_spacing'))
            .onClick(() => this.enableSpacing = false)
            .backgroundColor(!this.enableSpacing ? '#F44336' : '#E0E0E0')
            .fontColor(!this.enableSpacing ? Color.White : Color.Black)
        }
        .width('100%')
        .justifyContent(FlexAlign.Center)
        .margin({ top: 30, bottom: 20 })
        // Replace $r('app.string.Automatic_spacing_has_been_enabled') with the actual resource file. In this example, the value in the resource file is "Current status: Automatic spacing enabled."
        // Replace $r('app.string.Automatic_spacing_has_been_turned_off') with the actual resource file. In this example, the value in the resource file is "Current status: Automatic spacing disabled."
        Text(this.enableSpacing ? $r('app.string.Automatic_spacing_has_been_enabled') : $r('app.string.Automatic_spacing_has_been_turned_off'))
          .fontSize(16)
          .fontColor(this.enableSpacing ? '#4CAF50' : '#F44336')
          .margin({ bottom: 20 })
  
        // Set whether to enable automatic spacing between Chinese and English characters.
        /* Replace $r('app.string.Chinese_and_Western_Auto_Spacing_automatic_spacing') with the actual resource file.
         * In this example, the value of this resource file is "Chinese-Western Auto Spacing".
         */
        Text($r('app.string.Chinese_and_Western_Auto_Spacing_automatic_spacing'))
          .fontSize(24)
          .padding(15)
          .backgroundColor('#F5F5F5')
          .width('90%')
          .enableAutoSpacing(this.enableSpacing)
      }
      .width('100%')
      .height('100%')
      .padding(20)
      }
      // ...
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/Y1TbsdOKRNi8ZnuOJIXEjg/en-us_image_0000002800109120.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=202CB93749D74112EADF7C88CBD26CB45C6625F0A7536FF05D3AC6CECB5F5D16)
- Since API version 20, you can use [shaderStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#shaderstyle20) to apply gradient color effects to text.
  ```
  @Entry
  @Component
  struct ShaderStyleDemo {
    @State message: string = 'Hello World';
    @State linearGradientOptions: LinearGradientOptions =
      {
        direction: GradientDirection.LeftTop,
        colors: [[Color.Red, 0.0], [Color.Blue, 0.3], [Color.Green, 0.5]],
        repeating: true,
      };
  
    build() {
      NavDestination() {
        Column({ space: 5 }) {
          // Replace $r('app.string.direction_LeftTop') with the actual resource file. In this example, the value in the resource file is "Linear gradient (top left direction)."
          Text($r('app.string.direction_LeftTop')).fontSize(18).width('90%').fontColor(0xCCCCCC)
            .margin({ top: 40, left: 40 })
          Text(this.message)
            .fontSize(50)
            .width('80%')
            .height(50)
            .shaderStyle(this.linearGradientOptions)
        }
        .height('100%')
        .width('100%')
      }
      // ...
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/D3rXEECLTomEvI96N96s9g/en-us_image_0000002828549015.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDB35AF6A0D535B246F6C8C7A921CFCF76DDF42497832B77A5C6C146B4A63D36)

#### Adding Events

You can bind the **Text** component to the [onClick](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click#onclick), [onTouch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-touch#ontouch), or other universal events to respond to user operations.

```
// xxx.ets
import { hilog } from '@kit.PerformanceAnalysisKit';
@Entry
@Component
struct GeneralEvents {
  @State textStr1: string = '';
  @State textStr2: string = '';

  build() {
    NavDestination() {
      Row() {
        Column() {
          Text('This is a text component.')
            .fontSize(30)
            .onClick(() => {
              hilog.info(0x0000, 'Sample_TextComponent', 'Text onClick is triggering');
              this.textStr1 = 'Text onClick is triggering';
            })
            .onTouch(() => {
              hilog.info(0x0000, 'Sample_TextComponent', 'Text onTouch is triggering');
              this.textStr2 = 'Text onTouch is triggering';
            })
          Text('onClick: ' + this.textStr1)
            .fontSize(20)
          Text('onTouch: ' + this.textStr2)
            .fontSize(20)
        }.width('100%')
      }
      .height('100%')
    }
    // ···
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/OAhAEQ59TP2S37VZLAXz2A/en-us_image_0000002828668943.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C7483FDBCDD5A80411D1F5F8CAA0C98790A8D41012F0E06980FFDA160ED14D7)

#### Setting Vertical Alignment

Since API version 20, use the [textVerticalAlign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#textverticalalign20) attribute to vertically align text paragraphs.

- The following example demonstrates how to use the **textVerticalAlign** attribute to center text vertically:
  ```
  // Replace $r('app.media.startIcon') with the actual resource file.
  Text() {
    Span('Hello')
      .fontSize(50)
    ImageSpan($r('app.media.startIcon'))
      .width(30).height(30)
      .verticalAlign(ImageSpanAlignment.FOLLOW_PARAGRAPH)
    Span('World')
  }
  .textVerticalAlign(TextVerticalAlign.CENTER)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/UlfIzTxkQgGtdxtCtruOBw/en-us_image_0000002800269060.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=C23B3FFF3B3F0B60FC9F8AB308A58BC192C1D73563CCBACE2D13057CAB67DE85)

#### Configuring the Selection Menu

#### Displaying the Selection Menu

- When text is selected, a menu containing the copy, translate, and search options is displayed.
  The [copyOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#copyoption9) attribute must be set for text selection to be enabled.
  ```
  // Replace $r('app.string.selected_menu') with the actual resource file. In this example, the value in the resource file is "This is text used to demonstrate the selection menu."
  Text($r('app.string.selected_menu'))
    .fontSize(30)
    .copyOption(CopyOptions.InApp)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/F_C8AcsySSq5eEED-s1nOw/en-us_image_0000002800109122.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=B048326C22D7AC1CEBE42280348582641A2738D9B50DEFAC44395920C141E9A5)
- Use the [bindSelectionMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#bindselectionmenu11) attribute to bind a custom selection menu to the **Text** component.
  ```
  controller: TextController = new TextController();
  options: TextOptions = { controller: this.controller };
  ```
  ```
  // Replace $r('app.string.show_selected_menu') with the actual resource file. In this example, the value in the resource file is "This is text used to demonstrate the selection menu."
  Text($r('app.string.show_selected_menu'), this.options)
    .fontSize(30)
    .copyOption(CopyOptions.InApp)
    .bindSelectionMenu(TextSpanType.TEXT, this.RightClickTextCustomMenu, TextResponseType.RIGHT_CLICK, {
      onAppear: () => {
        // Replace $r('app.string.SelectMenu_Text_Ejected') with the actual resource file. In this example, the value in the resource file is "This callback is triggered when the custom selection menu is displayed."
        hilog.info(0x0000, 'Sample_TextComponent',
          this.getUIContext()
            .getHostContext()!.resourceManager.getStringSync($r('app.string.SelectMenu_Text_Ejected').id));
      },
      onDisappear: () => {
        // The value in the 'SelectMenu_Text_Close' resource file is 'This callback is triggered when the custom selection menu is closed.'
        hilog.info(0x0000, 'Sample_TextComponent',
          this.getUIContext()
            .getHostContext()!.resourceManager.getStringSync($r('app.string.SelectMenu_Text_Close').id));
      }
    })
  ```
  ```
  // Define menu items.
  @Builder
  RightClickTextCustomMenu() {
    Column() {
      Menu() {
        MenuItemGroup() {
          // Replace $r('app.media.app_icon') with the actual resource file.
          MenuItem({ startIcon: $r('app.media.app_icon'), content: 'CustomMenu One', labelInfo: '' })
            .onClick(() => {
              // Use the closeSelectionMenu API to close the menu.
              this.controller.closeSelectionMenu();
            })
          MenuItem({ startIcon: $r('app.media.app_icon'), content: 'CustomMenu Two', labelInfo: '' })
          MenuItem({ startIcon: $r('app.media.app_icon'), content: 'CustomMenu Three', labelInfo: '' })
        }
      }.backgroundColor('#F0F0F0')
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/QCzcgpkURIqifKlxE_UQBg/en-us_image_0000002828549017.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CB82CAC0EECBA0186ADDF18BA36137D2E3FD9CB8808A0529F45B2FE19EF7781)
- Customize menu items by configuring the [editMenuOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#editmenuoptions12) attribute of the **Text** component. You can set the text content, icons, and callbacks for extended menu items.
  ```
  // Replace $r('app.string.show_selected_menu') with the actual resource file. In this example, the value in the resource file is "This is text used to demonstrate the selection menu."
  Text($r('app.string.show_selected_menu'))
    .fontSize(20)
    .copyOption(CopyOptions.LocalDevice)
    .editMenuOptions({
      onCreateMenu: this.onCreateMenu, onMenuItemClick: this.onMenuItemClick
    })
  ```
  ```
  // Define onCreateMenu and onMenuItemClick.
  // Replace $r('app.media.app_icon') with the actual resource file.
  onCreateMenu = (menuItems: Array<TextMenuItem>) => {
    let item1: TextMenuItem = {
      content: 'customMenu1',
      icon: $r('app.media.app_icon'),
      id: TextMenuItemId.of('customMenu1'),
    };
    let item2: TextMenuItem = {
      content: 'customMenu2',
      id: TextMenuItemId.of('customMenu2'),
      icon: $r('app.media.app_icon'),
    };
    menuItems.push(item1);
    menuItems.unshift(item2);
    return menuItems;
  }
  onMenuItemClick = (menuItem: TextMenuItem, textRange: TextRange) => {
    if (menuItem.id.equals(TextMenuItemId.of('customMenu2'))) {
      // Replace $r('app.string.SelectMenu_Text_customMenu') with the actual resource file. In this example, the value in the resource file is "Intercept id: customMenu2 start:".
      hilog.info(0x0000, 'Sample_TextComponent',
        this.getUIContext().getHostContext()!.resourceManager.getStringSync($r('app.string.SelectMenu_Text_customMenu')
          .id) + textRange.start + '; end:' +
        textRange.end);
      return true;
    }
    if (menuItem.id.equals(TextMenuItemId.COPY)) {
      // Replace $r('app.string.SelectMenu_Text_copy') with the actual resource file. In this example, the value in the resource file is "Intercept COPY start:".
      hilog.info(0x0000, 'Sample_TextComponent',
        this.getUIContext().getHostContext()!.resourceManager.getStringSync($r('app.string.SelectMenu_Text_copy').id) +
        textRange.start + '; end:' + textRange.end);
      return true;
    }
    if (menuItem.id.equals(TextMenuItemId.SELECT_ALL)) {
      // Replace $r('app.string.SelectMenu_Text_SelectionAll') with the actual resource file. In this example, the value in the resource file is "Do not intercept SELECT_ALL start:".
      hilog.info(0x0000, 'Sample_TextComponent',
        this.getUIContext()
          .getHostContext()!.resourceManager.getStringSync($r('app.string.SelectMenu_Text_SelectionAll').id) +
        textRange.start + '; end:' +
        textRange.end);
      return false;
    }
    return false;
  };
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/IVD_CyxnTq2LOhzfPmYwiQ/en-us_image_0000002828668945.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=5980C14C822A10997EBC7D1ECE3CC02EEC964129733264F900244B510D39B1EE)

#### Closing the Selection Menu

When using the **Text** component, you can close the selection state and menu by clicking blank areas in the following scenarios:

- Clicking blank areas within the **Text** component's layout boundaries closes the selection state and menu.
- Clicking blank areas outside the **Text** component requires the [selection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#selection11) attribute to be set on the **Text** component. Example:
  ```
  // xxx.ets
  @Entry
  @Component
  struct SelectionChange {
    @State text: string =
      'This is set selection to Selection text content This is set selection to Selection text content.';
    @State start: number = 0;
    @State end: number = 20;
  
    build() {
      NavDestination() {
        Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Start, justifyContent: FlexAlign.Start }) {
          Text(this.text)
            .fontSize(12)
            .border({ width: 1 })
            .lineHeight(20)
            .margin(30)
            .copyOption(CopyOptions.InApp)
            .selection(this.start, this.end)
            .onTextSelectionChange((selectionStart, selectionEnd) => {
              // Update the selection range position.
              this.start = selectionStart;
              this.end = selectionEnd;
            })
        }
        .height(600)
        .width(335)
        .borderWidth(1)
        .onClick(() => {
          // Listen for click events on the parent component and clear the selection by setting start and end positions to -1.
          this.start = -1;
          this.end = -1;
        })
      }
      // ···
    }
  }
  ```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/lxujLE7kTQmdMK_F8YM3WQ/en-us_image_0000002800269062.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=D57690BCA4E8A3267B426A4279831B181DE76521C4CB5F4FCBF9E54009BC653D)

#### Disabling System Menu Callbacks and Custom Extended Menu Items

Since API version 12, use [editMenuOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#editmenuoptions12) to disable system menu callbacks and custom extended menu items .

```
// xxx.ets
@Entry
@Component
struct CustomAndBlockMenus {
  private static readonly CREATE_MENU_ITEM_ID_1: string = 'create1';
  private static readonly CREATE_MENU_ITEM_ID_2: string = 'create2';
  private static readonly PREPARE_MENU_ITEM_ID: string = 'prepare1';
  private controller: TextController = new TextController();
  @State private text: string = 'Text editMenuOptions';
  @State private endIndex: number = 0;
  @State blockCallbackText: string = '';

  // Auxiliary method for creating a menu item.
  private createMenuItem(id: string, content: string): TextMenuItem {
    // Replace $r('app.media.startIcon') with the image resource file you use.
    return {
      content: content,
      icon: $r('app.media.startIcon'),
      id: TextMenuItemId.of(id)
    };
  }

  // Search for the menu item index.
  private findMenuItemIndex(menuItems: Array<TextMenuItem>, menuItemId: TextMenuItemId): number {
    return menuItems.findIndex((item: TextMenuItem) => item.id.equals(menuItemId));
  }

  // Callback triggered when a menu is created.
  private onCreateMenu = (menuItems: Array<TextMenuItem>): Array<TextMenuItem> => {
    const createItem1: TextMenuItem = this.createMenuItem(
      CustomAndBlockMenus.CREATE_MENU_ITEM_ID_1,
      'create1'
    );

    const createItem2: TextMenuItem = this.createMenuItem(
      CustomAndBlockMenus.CREATE_MENU_ITEM_ID_2,
      'create2'
    );

    // Add a custom menu item.
    menuItems.push(createItem1);
    menuItems.unshift(createItem2);

    // Remove unnecessary system menu items.
    this.removeMenuItemById(menuItems, TextMenuItemId.AI_WRITER);
    this.removeMenuItemById(menuItems, TextMenuItemId.TRANSLATE);

    return menuItems;
  }

  // Remove a specified menu item.
  private removeMenuItemById(menuItems: Array<TextMenuItem>, menuItemId: TextMenuItemId): void {
    const targetIndex: number = this.findMenuItemIndex(menuItems, menuItemId);
    if (targetIndex !== -1) {
      menuItems.splice(targetIndex, 1);
    }
  }

  // Callback triggered when a menu item is clicked.
  private onMenuItemClick = (menuItem: TextMenuItem, textRange: TextRange): boolean => {
    const menuItemId: TextMenuItemId = menuItem.id;

    // Handle the custom menu item. If false is returned, the menu closes after the custom menu item is tapped.
    if (menuItemId.equals(TextMenuItemId.of(CustomAndBlockMenus.CREATE_MENU_ITEM_ID_2))) {
      let msg = 'Intercept id: create2 start:' + textRange.start + '; end:' + textRange.end;
      this.blockCallbackText = msg;
      return false;
    }
    // Handle the custom menu item. If true is returned, the menu does not close after the custom menu item is tapped.
    if (menuItemId.equals(TextMenuItemId.of(CustomAndBlockMenus.PREPARE_MENU_ITEM_ID))) {
      let msg = 'Intercept id: prepare1 start:' + textRange.start + '; end:+' + textRange.end;
      this.blockCallbackText = msg;
      return true;
    }

    // Handle the system menu item. If true is returned, the default system logic is intercepted, and the menu does not close when Copy is tapped.
    if (menuItemId.equals(TextMenuItemId.COPY)) {
      let msg = 'Intercept COPY start:' + textRange.start + '; end:' + textRange.end;
      this.blockCallbackText = msg;
      // The menu can be closed through the text controller. The handles also disappear, leaving only the selected area, which can be dismissed by tapping.
      this.controller.closeSelectionMenu();
      return true;
    }
    // Handle the system menu item. If false is returned, the default system logic is not intercepted, and the custom logic is also executed.
    if (menuItemId.equals(TextMenuItemId.SELECT_ALL)) {
      let msg = 'Allow SELECT_ALL start:' + textRange.start + '; end:' + textRange.end;
      this.blockCallbackText = msg;
      return false;
    }

    return false;
  }
  // Callback triggered when the menu is prepared.
  private onPrepareMenu = (menuItems: Array<TextMenuItem>): Array<TextMenuItem> => {
    const prepareItem: TextMenuItem = this.createMenuItem(
      CustomAndBlockMenus.PREPARE_MENU_ITEM_ID,
      `prepare1_${this.endIndex}`
    );

    menuItems.unshift(prepareItem);
    return menuItems;
  }
  // Edit menu options.
  @State private editMenuOptions: EditMenuOptions = {
    onCreateMenu: this.onCreateMenu,
    onMenuItemClick: this.onMenuItemClick,
    onPrepareMenu: this.onPrepareMenu
  };
  // Callback triggered when the text selection changes.
  private onTextSelectionChange = (selectionStart: number, selectionEnd: number): void => {
    this.endIndex = selectionEnd;
  }

  build() {
    NavDestination() {
      Column() {
        Text(this.text, { controller: this.controller })
          .fontSize(20)
          .copyOption(CopyOptions.LocalDevice)
          .editMenuOptions(this.editMenuOptions)
          .margin({ top: 100 })
          .onTextSelectionChange(this.onTextSelectionChange)
        Text(this.blockCallbackText).borderWidth(1)
      }
      .width('90%')
      .margin('5%')
    }
  }
}
```

#### Disabling System Service Menu Items

- Starting from API version 20, you can use [disableSystemServiceMenuItems](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-textmenucontroller#disablesystemservicemenuitems20) to disable all system service menu items in the text selection menu. For details, see the API documentation for [disableSystemServiceMenuItems](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-textmenucontroller#disablesystemservicemenuitems20). The following example is only one example from a complete sample project. To avoid affecting other page examples in the project, system service menus are disabled and restored only in the page's appear and disappear lifecycle callbacks. In actual scenarios, you can choose other timing, such as [onCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate) and [onDestroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#ondestroy) of [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability).
  ```
  import { TextMenuController } from '@kit.ArkUI';
  // xxx.ets
  @Entry
  @Component
  struct ServiceMenuItems {
    aboutToAppear(): void {
      // Disable all system service menus.
      TextMenuController.disableSystemServiceMenuItems(true);
    }
  
    aboutToDisappear(): void {
      // Restore system service menu items when the page disappears.
      TextMenuController.disableSystemServiceMenuItems(false);
    }
    build() {
      NavDestination() {
        Row() {
          Column() {
            // Replace $r('app.string.Service_MenuItems_Text') with the actual resource file. In this example, the value in the resource file is "This is a piece of text. Long press to display the text selection menu."
            Text($r('app.string.Service_MenuItems_Text'))
              .height(60)
              .fontStyle(FontStyle.Italic)
              .fontWeight(FontWeight.Bold)
              .textAlign(TextAlign.Center)
              .copyOption(CopyOptions.InApp)
              .editMenuOptions({
                onCreateMenu: (menuItems: Array<TextMenuItem>) => {
                  // menuItems does not contain the disabled system menu items.
                  return menuItems;
                },
                onMenuItemClick: (menuItem: TextMenuItem, textRange: TextRange) => {
                  return false;
                }
              })
          }.width('100%')
        }
        .height('100%')
      }
      // ...
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/qpLm6OOUR7aBbYJBDwSUJw/en-us_image_0000002800109124.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=12E177D44FF3DC482D5B00D7834991344434275D5A8FA248D12734033832E28B)
- Starting from API version 20, you can use [disableMenuItems](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-textmenucontroller#disablemenuitems20) to disable specified system service menu items in the text selection menu. For details, see the API documentation for [disableMenuItems](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-textmenucontroller#disablemenuitems20). The following example is only one example in the complete sample project. To avoid affecting other page examples in the project, system service menus are disabled and restored only in the page's appearing and disappearing lifecycle. In actual scenarios, you can choose other timings, such as [onCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate) and [onDestroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#ondestroy) of [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability).
  ```
  import { TextMenuController } from '@kit.ArkUI';
  
  // xxx.ets
  @Entry
  @Component
  struct DisableMenuItems {
    aboutToAppear(): void {
      // Disable the search menu item.
      TextMenuController.disableMenuItems([TextMenuItemId.SEARCH])
    }
  
    aboutToDisappear(): void {
      // Restore system service menu items.
      TextMenuController.disableMenuItems([])
    }
  
    build() {
      NavDestination() {
        Row() {
          Column() {
            // Replace $r('app.string.Service_MenuItems_Text') with the actual resource file. In this example, the value in the resource file is "This is a piece of text. Long press to display the text selection menu."
            Text($r('app.string.Service_MenuItems_Text'))
              .height(60)
              .fontStyle(FontStyle.Italic)
              .fontWeight(FontWeight.Bold)
              .textAlign(TextAlign.Center)
              .copyOption(CopyOptions.InApp)
              .editMenuOptions({
                onCreateMenu: (menuItems: Array<TextMenuItem>) => {
                  // menuItems does not contain the search menu item.
                  return menuItems;
                },
                onMenuItemClick: (menuItem: TextMenuItem, textRange: TextRange) => {
                  return false
                }
              })
          }.width('100%')
        }
        .height('100%')
      }
      // ...
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/xVfINEpXQaOXumbpljamSw/en-us_image_0000002828549019.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=245C75C7E908FEDCF854DE8803A72FC7EEAD5DF0349BEADDAD15D0786EB11A25)

#### Customizing the Default Menu Refresh Behavior

Since API version 20, the [onPrepareMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#properties-1) callback is triggered before the menu is displayed when the text selection range changes. You can configure menu data within this callback.

```
// Replace $r('app.media.xxx') with the actual resource file.
// xxx.ets
import { hilog } from '@kit.PerformanceAnalysisKit';
const DOMAIN = 0x0000;
@Entry
@Component
struct PrepareMenu {
  @State text: string = 'Text editMenuOptions';
  @State endIndex: number = 0;
  onCreateMenu = (menuItems: Array<TextMenuItem>) => {
    let item1: TextMenuItem = {
      content: 'create1',
      icon: $r('app.media.startIcon'),
      id: TextMenuItemId.of('create1'),
    };
    let item2: TextMenuItem = {
      content: 'create2',
      id: TextMenuItemId.of('create2'),
      icon: $r('app.media.startIcon'),
    };
    menuItems.push(item1);
    menuItems.unshift(item2);
    return menuItems;
  }
  onMenuItemClick = (menuItem: TextMenuItem, textRange: TextRange) => {
    if (menuItem.id.equals(TextMenuItemId.of('create2'))) {
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'intercept id: create2 start:' + textRange.start + '; end:' + textRange.end);
      return true;
    }
    if (menuItem.id.equals(TextMenuItemId.of('prepare1'))) {
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'intercept id: prepare1 start:' + textRange.start + '; end:' + textRange.end);
      return true;
    }
    if (menuItem.id.equals(TextMenuItemId.COPY)) {
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'intercept COPY start:' + textRange.start + '; end:' + textRange.end);
      return true;
    }
    if (menuItem.id.equals(TextMenuItemId.SELECT_ALL)) {
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'No interception SELECT_ALL start:' + textRange.start + '; end:' + textRange.end);
      return false;
    }
    return false;
  }
  onPrepareMenu = (menuItems: Array<TextMenuItem>) => {
    let item1: TextMenuItem = {
      content: 'prepare1_' + this.endIndex,
      icon: $r('app.media.startIcon'),
      id: TextMenuItemId.of('prepare1'),
    };
    menuItems.unshift(item1);
    return menuItems;
  }
  @State editMenuOptions: EditMenuOptions = {
    onCreateMenu: this.onCreateMenu,
    onMenuItemClick: this.onMenuItemClick,
    onPrepareMenu: this.onPrepareMenu
  };

  build() {
    NavDestination() {
    Column() {
      Text(this.text)
        .fontSize(20)
        .copyOption(CopyOptions.LocalDevice)
        .editMenuOptions(this.editMenuOptions)
        .margin({ top: 100 })
        .onTextSelectionChange((selectionStart: number, selectionEnd: number) => {
          this.endIndex = selectionEnd;
        })
    }
    .width('90%')
    .margin('5%')
    }
    // ...
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/rf-fkH4dRuKnc79C-hPoVQ/en-us_image_0000002828668947.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF62FF1F0E141B6B19D32E8823DE84DDB12AD74BA12FADF408177FAF32B8CBA8)

#### Configuring the AI Menu

The **Text** component enables AI menu display through the [enableDataDetector](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#enabledatadetector11) and [dataDetectorConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#datadetectorconfig11) attributes. The AI menu appears in the following scenarios: (1) Clicking an AI entity (recognizable content such as addresses and email addresses) displays entity recognition options. (2) After text selection, entity recognition options appear in both the text selection menu and right-click context menu.

Since API version 20, entity recognition options can be displayed in both text selection menus and right-click context menus. This feature takes effect when [enableDataDetector](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#enabledatadetector11) is set to **true** and [copyOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#copyoption9) is set to **CopyOptions.LocalDevice**. The menu options include **url** (opening a link), **email** (creating an email), **phoneNumber** (calling), **address** (navigating to the location), and **dateTime** (creating a calendar reminder) in [TextMenuItemId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#textmenuitemid12).

The selection range must encompass a complete AI entity for the corresponding options to appear.

- To enable the entity recognition options that pop up when tapping an AI entity, set [enableDataDetector](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#enabledatadetector11) to true. The following example shows this:
  ```
  // The value in the 'app.string.AIMenu_Text_One' resource file is 'Phone number: (86) (755)  ********  \n \n URL: www.********.com
  // \n \n Email: ***@example.com\n \n Address: XX District, XX City, XX Province \n \n Time: XX:XX, MM, DD, YYYY.'
  Text($r('app.string.AIMenu_Text_One'))
    .fontSize(16)
    .copyOption(CopyOptions.LocalDevice)
    .enableDataDetector(true) // Enable entity recognition.
    .dataDetectorConfig({
      // Configure recognition styles.
      // types can be PHONE_NUMBER (phone number), URL (link), EMAIL (email), ADDRESS (address), and DATE_TIME (time).
      // If types is set to null or [], all types of entities are recognized.
      types: [], onDetectResultUpdate: (result: string) => {
      }
    })
  ```
- Use [dataDetectorConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#datadetectorconfig11) to customize entity recognition styles. For details, see [TextDataDetectorConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#textdatadetectorconfig11).
- Use [editMenuOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#editmenuoptions12) to adjust the menu position. For implementation details, see [Example 12: Setting Custom Menu Extensions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#example-12-setting-custom-menu-extensions).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/y-TF7MCaSqa8IBQIBo4wiQ/en-us_image_0000002800269064.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=077036A8BC14D7CE3FA42EDA6491FB0CCCACCC71AFBAD77481C153E6DC333F11)

#### Cross-Node Selection

In scenarios such as article reading, product details, and agreement terms, the body content is usually carried by independent Text components such as titles, subtitles, and multiple paragraphs. If continuous selection cannot cross the boundaries of multiple text components, the selection experience in multi-Text scenarios becomes fragmented.

Starting from API version 26.0.0, you can use the [SelectionContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-selectioncontainer) component to provide unified cross-node text selection, copying, and menu extension capabilities for multiple Text child components. After a long press, the user can drag across different Text nodes to continuously select text. The selected text is concatenated in the visual order of the Text components and copied as a whole. It also supports unified configuration of the selection handle color, highlight color, text concatenation strategy, and custom menus. SelectionContainer uses the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) layout by default. If a linear layout is required, place container components such as Column or Row inside SelectionContainer.

#### Implementing Cross-Node Text Selection and Copying

Place multiple Text components inside a SelectionContainer, and set the copyable range through [copyOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-selectioncontainer#copyoption) to implement continuous selection and copying across Text components. You can uniformly set the selection handle and highlight colors through [caretColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-selectioncontainer#caretcolor) and [selectedBackgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-selectioncontainer#selectedbackgroundcolor), and listen to selection changes and the copying process through [onTextSelectionChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-selectioncontainer#ontextselectionchange), [onWillCopy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-selectioncontainer#onwillcopy), and [onCopy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-selectioncontainer#oncopy).

```
// xxx.ets
import {
  SelectionContainer,
  SelectionContainerAttribute,
  SelectionContainerTextJoinStyle
} from '@kit.ArkUI';

@Entry
@Component
struct SelectionContainerDemo {
  @State selectedParts: string = '';
  @State copiedText: string = '';

  build() {
    NavDestination() {
      Column({ space: 16 }) {
        Text('Select text across nodes in the area below')
          .fontSize(16)
          .fontColor('#999999')

        SelectionContainer() {
          Column({ space: 12 }) {
            Text('Cross-node selection sample article')
              .fontSize(24)
              .fontWeight(FontWeight.Bold)
            Text('In an article reading scenario, the title and body are usually carried by multiple Text components. Users expect to select text continuously across paragraphs.')
              .fontSize(16)
            Text('The SelectionContainer component provides cross-node selection, copy, and menu extension capabilities for multiple text nodes, improving the interaction experience in complex text layouts.')
              .fontSize(16)
          }
        }
        .copyOption(CopyOptions.InApp)
        .textJoinStyle(SelectionContainerTextJoinStyle.NEWLINE)
        .caretColor(Color.Red)
        .selectedBackgroundColor('#33007DFF')
        .onTextSelectionChange((value: Array<string>) => {
          this.selectedParts = value.join(' | ');
        })
        .onWillCopy((value: string) => {
          this.copiedText = `Preparing to copy: ${value}`;
          return true;
        })
        .onCopy((value: string) => {
          this.copiedText = `Copy succeeded: ${value}`;
        })
        .border({ width: 1, color: '#DCDCDC' })
        .padding(12)
        .width('100%')

        Text(`Selected content: ${this.selectedParts}`)
          .fontSize(14)
          .fontColor('#666666')
        Text(this.copiedText)
          .fontSize(14)
          .fontColor('#666666')
      }
      .width('100%')
      .padding(16)
    }
    // ...
  }
}
```

#### Configuring Cross-Node Text Concatenation

When cross-node selection involves multiple Text components, the text copied to the clipboard must be concatenated in visual order. You can set the concatenation method through [textJoinStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-selectioncontainer#textjoinstyle): [SelectionContainerTextJoinStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-selectioncontainer#selectioncontainertextjoinstyle).NEWLINE inserts a line break between different text nodes, while .DIRECT concatenates them directly without adding a separator.

```
// xxx.ets
import {
  SelectionContainer,
  SelectionContainerAttribute,
  SelectionContainerTextJoinStyle
} from '@kit.ArkUI';

@Entry
@Component
struct SelectionContainerJoinStyle {
  @State joinStyle: SelectionContainerTextJoinStyle = SelectionContainerTextJoinStyle.NEWLINE;
  @State selectedText: string = '';
  @State copiedText: string = '';

  build() {
    NavDestination() {
      Column({ space: 16 }) {
        Row({ space: 12 }) {
          Button('Concatenate with newline')
            .type(ButtonType.Capsule)
            .backgroundColor(this.joinStyle === SelectionContainerTextJoinStyle.NEWLINE ? '#007DFF' : '#E0E0E0')
            .fontColor(this.joinStyle === SelectionContainerTextJoinStyle.NEWLINE ? Color.White : Color.Black)
            .onClick(() => {
              this.joinStyle = SelectionContainerTextJoinStyle.NEWLINE;
            })
          Button('Concatenate directly')
            .type(ButtonType.Capsule)
            .backgroundColor(this.joinStyle === SelectionContainerTextJoinStyle.DIRECT ? '#007DFF' : '#E0E0E0')
            .fontColor(this.joinStyle === SelectionContainerTextJoinStyle.DIRECT ? Color.White : Color.Black)
            .onClick(() => {
              this.joinStyle = SelectionContainerTextJoinStyle.DIRECT;
            })
        }

        SelectionContainer() {
          Column({ space: 12 }) {
            Text('First paragraph: the concatenation method used after copying the selection is determined by textJoinStyle.')
              .fontSize(18)
            Text('Second paragraph: when concatenating with a newline, a newline character is inserted between the two paragraphs; when concatenating directly, no separator is inserted.')
              .fontSize(18)
          }
        }
        .copyOption(CopyOptions.InApp)
        .textJoinStyle(this.joinStyle)
        .onTextSelectionChange((value: Array<string>) => {
          this.selectedText = value.join(' | ');
        })
        .onWillCopy((value: string) => {
          this.copiedText = value;
          return true;
        })
        .onCopy((value: string) => {
          this.copiedText = value;
        })
        .border({ width: 1, color: '#DCDCDC' })
        .padding(12)
        .width('100%')

        Text(`Selected content: ${this.selectedText}`)
          .fontSize(14)
          .fontColor('#666666')
        Text('Copied content (showing the difference in concatenation methods):')
          .fontSize(14)
          .fontColor('#666666')
        Text(this.copiedText)
          .fontSize(14)
          .fontColor('#333333')
          .backgroundColor('#F5F5F5')
          .padding(8)
          .borderRadius(4)
          .width('100%')
      }
      .width('100%')
      .padding(16)
    }
    // ...
  }
}
```

#### Binding a Custom Selection Menu

When the system default menu cannot meet business requirements, you can bind a fully custom selection menu through [bindSelectionMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-selectioncontainer#bindselectionmenu). Unlike the system menu, the content, style, and trigger conditions of a custom menu are all defined by the developer.

```
// xxx.ets
import {
  SelectionContainer,
  SelectionContainerAttribute,
  SelectionContainerMenuOptions,
  SelectionContainerTextJoinStyle
} from '@kit.ArkUI';

@Entry
@Component
struct SelectionContainerCustomMenu {
  @State selectedText: string = '';
  @State menuLog: string = '';

  build() {
    NavDestination() {
      Column({ space: 16 }) {
        Text('Select text in the area below to try the custom menu')
          .fontSize(16)
          .fontColor('#999999')

        SelectionContainer() {
          Column({ space: 12 }) {
            Text('First paragraph: after cross-node selection, long press to bring up a fully customized selection menu.')
              .fontSize(18)
            Text('Second paragraph: bind a custom menu through bindSelectionMenu to replace the system default menu.')
              .fontSize(18)
          }
        }
        .copyOption(CopyOptions.InApp)
        .textJoinStyle(SelectionContainerTextJoinStyle.DIRECT)
        .bindSelectionMenu(
          TextSpanType.TEXT,
          this.menuBuilder,
          TextResponseType.DEFAULT,
          {
            onAppear: (text: string) => {
              this.menuLog = `Menu appeared, selected text: ${text}`;
            },
            onDisappear: () => {
              this.menuLog = 'Menu disappeared';
            }
          } as SelectionContainerMenuOptions
        )
        .onTextSelectionChange((value: Array<string>) => {
          this.selectedText = value.join(' | ');
        })
        .border({ width: 1, color: '#DCDCDC' })
        .padding(12)
        .width('100%')

        Text(`Selected content: ${this.selectedText}`)
          .fontSize(14)
          .fontColor('#666666')
        Text(this.menuLog)
          .fontSize(14)
          .fontColor('#999999')
      }
      .width('100%')
      .padding(16)
    }
    // ...
  }

  @Builder
  menuBuilder() {
    Column() {
      Menu() {
        MenuItemGroup() {
          MenuItem({ content: 'Custom copy', labelInfo: '' })
            .onClick(() => {
              this.menuLog = 'Custom copy clicked';
            })
          MenuItem({ content: 'Custom share', labelInfo: '' })
            .onClick(() => {
              this.menuLog = 'Custom share clicked';
            })
          MenuItem({ content: 'Custom translate', labelInfo: '' })
            .onClick(() => {
              this.menuLog = 'Custom translate clicked';
            })
        }
      }
      .radius($r('sys.float.ohos_id_corner_radius_card'))
      .clip(true)
      .backgroundColor('#F0F0F0')
    }
  }
}
```

#### Extending System Menu Options

To add custom options while retaining the system menu items, you can use [editMenuOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-selectioncontainer#editmenuoptions). This approach supports adding custom menu items and removing specified system menu items, and intercepting or allowing the system default behavior through the return value in the [onMenuItemClick](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-selectioncontainer#onmenuitemclickwithtextcallback) callback.

```
// xxx.ets
import {
  OnMenuItemClickWithTextCallback,
  SelectionContainer,
  SelectionContainerAttribute,
  SelectionContainerEditMenuOptions,
  SelectionContainerTextJoinStyle
} from '@kit.ArkUI';

@Entry
@Component
struct SelectionContainerExtendMenu {
  @State selectedText: string = '';
  @State menuClickLog: string = '';

  onCreateMenu = (menuItems: Array<TextMenuItem>): Array<TextMenuItem> => {
    let targetIndex: number = menuItems.findIndex((item: TextMenuItem) => item.id.equals(TextMenuItemId.TRANSLATE));
    if (targetIndex !== -1) {
      menuItems.splice(targetIndex, 1);
    }
    targetIndex = menuItems.findIndex((item: TextMenuItem) => item.id.equals(TextMenuItemId.SEARCH));
    if (targetIndex !== -1) {
      menuItems.splice(targetIndex, 1);
    }
    let highlightItem: TextMenuItem = {
      content: 'Annotate',
      id: TextMenuItemId.of('highlight')
    };
    let bookmarkItem: TextMenuItem = {
      content: 'Favorite',
      id: TextMenuItemId.of('bookmark')
    };
    let commentItem: TextMenuItem = {
      content: 'Comment',
      id: TextMenuItemId.of('comment')
    };
    menuItems.push(highlightItem);
    menuItems.push(bookmarkItem);
    menuItems.push(commentItem);
    return menuItems;
  }

  onMenuItemClick: OnMenuItemClickWithTextCallback = (menuItem: TextMenuItem, text: string): boolean => {
    this.menuClickLog = `Menu item clicked: ${menuItem.content}, selected text: ${text}`;
    if (menuItem.id.equals(TextMenuItemId.COPY)) {
      this.selectedText = `Copied: ${text}`;
      return true;
    }
    if (menuItem.id.equals(TextMenuItemId.SELECT_ALL)) {
      this.selectedText = `Select all operation: ${text}`;
      return false;
    }
    if (menuItem.id.equals(TextMenuItemId.of('highlight'))) {
      this.selectedText = `Annotated: ${text}`;
      return true;
    }
    if (menuItem.id.equals(TextMenuItemId.of('bookmark'))) {
      this.selectedText = `Favorited: ${text}`;
      return true;
    }
    if (menuItem.id.equals(TextMenuItemId.of('comment'))) {
      this.selectedText = `Commented: ${text}`;
      return true;
    }
    return false;
  }

  @State editMenuOptions: SelectionContainerEditMenuOptions = {
    onCreateMenu: this.onCreateMenu,
    onMenuItemClick: this.onMenuItemClick
  };

  build() {
    NavDestination() {
      Column({ space: 16 }) {
        Text('Select text in the area below to try the extended menu')
          .fontSize(16)
          .fontColor('#999999')

        SelectionContainer() {
          Column({ space: 12 }) {
            Text('First paragraph: use editMenuOptions to extend custom items on top of the system menu.')
              .fontSize(18)
            Text('Second paragraph: you can remove unwanted system menu items and add custom items such as annotate, favorite, and comment.')
              .fontSize(18)
          }
        }
        .copyOption(CopyOptions.InApp)
        .textJoinStyle(SelectionContainerTextJoinStyle.DIRECT)
        .editMenuOptions(this.editMenuOptions)
        .onTextSelectionChange((value: Array<string>) => {
          this.selectedText = value.join(' | ');
        })
        .border({ width: 1, color: '#DCDCDC' })
        .padding(12)
        .width('100%')

        Text(this.selectedText)
          .fontSize(14)
          .fontColor('#666666')
        Text(this.menuClickLog)
          .fontSize(14)
          .fontColor('#999999')
      }
      .width('100%')
      .padding(16)
    }
    // ...
  }
}
```

#### Closing the Menu and Clearing the Selection Through the Controller

In scenarios such as page navigation and pop-up window overlay, you need to proactively close the selection menu or clear the selection state. You can close the menu through [closeSelectionMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-selectioncontainer#selectioncontainercontroller) of [SelectionContainerController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-selectioncontainer#closeselectionmenu), and clear the selection state through [clearTextSelection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-selectioncontainer#cleartextselection).

```
// xxx.ets
import {
  SelectionContainer,
  SelectionContainerAttribute,
  SelectionContainerController
} from '@kit.ArkUI';

@Entry
@Component
struct SelectionContainerControllerDemo {
  private controller: SelectionContainerController = new SelectionContainerController();
  @State selectedText: string = '';

  build() {
    NavDestination() {
      Column({ space: 16 }) {
        Text('Select text across nodes in the area below, then tap the button to operate')
          .fontSize(16)
          .fontColor('#999999')

        SelectionContainer({ controller: this.controller }) {
          Column({ space: 12 }) {
            Text('First paragraph: after selection, you can close the selection menu or clear the selected text through the controller.')
              .fontSize(18)
            Text('Second paragraph: closeSelectionMenu only closes the menu, while clearTextSelection also clears the selection state.')
              .fontSize(18)
          }
        }
        .copyOption(CopyOptions.InApp)
        .onTextSelectionChange((value: Array<string>) => {
          this.selectedText = value.join(' | ');
        })
        .border({ width: 1, color: '#DCDCDC' })
        .padding(12)
        .width('100%')

        Row({ space: 12 }) {
          Button('Close selection menu')
            .type(ButtonType.Capsule)
            .onClick(() => {
              this.controller.closeSelectionMenu();
            })
          Button('Clear text selection')
            .type(ButtonType.Capsule)
            .onClick(() => {
              this.controller.clearTextSelection();
              this.selectedText = '';
            })
        }

        Text(`Selected content: ${this.selectedText}`)
          .fontSize(14)
          .fontColor('#666666')
      }
      .width('100%')
      .padding(16)
    }
    // ...
  }
}
```

#### Implementing Hot Search Rankings

This example demonstrates how to implement a hot search list using the [maxLines](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#maxlines), [textOverflow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#textoverflow), [textAlign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#textalign), and [constraintSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#constraintsize) attributes.

```
@Entry
@Component
struct TextHotSearch {
  build() {
    NavDestination() {
      Column({ space: 12 }) {
        // ...
          Column() {
            Row() {
              Text('1').fontSize(14).fontColor(Color.Red).margin({ left: 10, right: 10 })
              // Replace $r('app.string.TextHotSearch_textContent_one') with the actual resource file. In this example, the value in the resource file is "I am entry 1."
              Text($r('app.string.TextHotSearch_textContent_one'))
                .fontSize(12)
                .fontColor(Color.Blue)
                .maxLines(1)
                .textOverflow({ overflow: TextOverflow.Ellipsis })
                .fontWeight(300)
              // Replace $r('app.string.TextHotSearch_textContent_two') with the actual resource file. In this example, the value in the resource file is "Top Hit."
              Text($r('app.string.TextHotSearch_textContent_two'))
                .margin({ left: 6 })
                .textAlign(TextAlign.Center)
                .fontSize(10)
                .fontColor(Color.White)
                .fontWeight(600)
                .backgroundColor(0x770100)
                .borderRadius(5)
                .width(15)
                .height(14)
            }.width('100%').margin(5)

            Row() {
              Text('2').fontSize(14).fontColor(Color.Red).margin({ left: 10, right: 10 })
              /* Replace $r('app.string.TextHotSearch_textContent_three') with the actual resource file.
               * In this example, the value of this resource file is "I am hot search term 2 I am hot search term 2 I am hot search term 2 I am hot search term 2 I am hot search term 2".
               */
              Text($r('app.string.TextHotSearch_textContent_three'))
                .fontSize(12)
                .fontColor(Color.Blue)
                .fontWeight(300)
                .constraintSize({ maxWidth: 200 })
                .maxLines(1)
                .textOverflow({ overflow: TextOverflow.Ellipsis })
              // Replace $r('app.string.TextHotSearch_textContent_four') with the actual resource file. In this example, the value in the resource file is "Hot."
              Text($r('app.string.TextHotSearch_textContent_four'))
                .margin({ left: 6 })
                .textAlign(TextAlign.Center)
                .fontSize(10)
                .fontColor(Color.White)
                .fontWeight(600)
                .backgroundColor(0xCC5500)
                .borderRadius(5)
                .width(15)
                .height(14)
            }.width('100%').margin(5)

            Row() {
              Text('3').fontSize(14).fontColor(Color.Orange).margin({ left: 10, right: 10 })
              // Replace $r('app.string.TextHotSearch_textContent_five') with the actual resource file. In this example, the value in the resource file is "I am entry 3."
              Text($r('app.string.TextHotSearch_textContent_five'))
                .fontSize(12)
                .fontColor(Color.Blue)
                .fontWeight(300)
                .maxLines(1)
                .constraintSize({ maxWidth: 200 })
                .textOverflow({ overflow: TextOverflow.Ellipsis })
              // Replace $r('app.string.TextHotSearch_textContent_four') with the actual resource file. In this example, the value in the resource file is "Hot."
              Text($r('app.string.TextHotSearch_textContent_four'))
                .margin({ left: 6 })
                .textAlign(TextAlign.Center)
                .fontSize(10)
                .fontColor(Color.White)
                .fontWeight(600)
                .backgroundColor(0xCC5500)
                .borderRadius(5)
                .width(15)
                .height(14)
            }.width('100%').margin(5)

            Row() {
              Text('4').fontSize(14).fontColor(Color.Grey).margin({ left: 10, right: 10 })
              /* Replace $r('app.string.TextHotSearch_textContent_six') with the actual resource file.
               * In this example, the value of this resource file is "I am hot search term 4 I am hot search term 4 I am hot search term 4 I am hot search term 4 I am hot search term 4".
               */
              Text($r('app.string.TextHotSearch_textContent_six'))
                .fontSize(12)
                .fontColor(Color.Blue)
                .fontWeight(300)
                .constraintSize({ maxWidth: 200 })
                .maxLines(1)
                .textOverflow({ overflow: TextOverflow.Ellipsis })
            }.width('100%').margin(5)
          }.width('100%')
        // ...
      }
      .width('100%')
      .height('100%')
      .padding({ left: 12, right: 12 })
    }
    // ...
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/GGYD7YrfRjGxdYgiRePVVg/en-us_image_0000002800109126.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=0BFCF10E82641FDF2FDE41201787A1621D231DDFF71716676816E91139ECC3AF)

#### Sample Code

- Text Effect Collection
