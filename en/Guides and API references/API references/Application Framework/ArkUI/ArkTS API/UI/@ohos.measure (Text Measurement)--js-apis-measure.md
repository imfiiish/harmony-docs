---
title: "@ohos.measure (Text Measurement)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-measure
fileName: js-apis-measure
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI"
updated: "2026-12-02 11:58:40"
---
# @ohos.measure (Text Measurement)

This module provides APIs for calculating text width and height, and supports configuring various text attributes (such as the font size, style, weight, and line height). It is applicable to scenarios where the text size needs to be obtained before component construction, such as adaptive layout, text clipping, and dynamic UI size adjustment, helping you achieve more precise layout calculation and performance optimization.

- The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest supported version.
- This module cannot be used in the file declaration of [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability). In other words, the APIs of this module can be used only after a component instance is created; they cannot be called in the lifecycle of the UIAbility.
- To perform more complex text measurements, you are advised to use the measurement APIs under [Paragraph](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text#paragraph) in the graphics module.
- When calling the text measurement APIs, you are advised not to use [ApplicationContext.setFontSizeScale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-applicationcontext#applicationcontextsetfontsizescale13) to set the application font size scale at the same time. To ensure timing consistency, you are advised to listen for font scale changes on your own to guarantee the accuracy of measurement results.
- For measuring text after truncation, direct use of the string length for truncation may lead to inaccuracies, because certain Unicode characters (for example, emojis) have code points with a length greater than 1. As such, you are advised to perform iterative processing based on Unicode code points during truncation.

#### Modules to Import

```
import { MeasureText } from '@kit.ArkUI';
```

#### MeasureText.measureText(deprecated)

static measureText(options: MeasureOptions): number

Measures the single-line display width of the specified text. For multi-line text (separated by newline characters **\n**), this API returns the width of the longest line.

- This API is supported since API version 9 and deprecated since API version 18. You are advised to use [measureText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-measureutils#measuretext12) instead. Before calling this API, you need to obtain the [MeasureUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-measureutils) object using the [getMeasureUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getmeasureutils12) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext). Directly using **measureText** can lead to the issue of [ambiguous UI context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context).
- Since API version 12, you can use the [getMeasureUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getmeasureutils12) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [MeasureUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-measureutils) object associated with the current UI context.
- **measureText** always measures single-line text width. Layout constraints in **options** (**constraintWidth**, **maxLines**, and more) do not affect results. For layout-constrained width measurement, use [measureTextSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-measureutils#measuretextsize12).

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [MeasureOptions](#measureoptions) | Yes | Information about the measured text. |

**Return value**

| Type | Description |
| --- | --- |
| number | Text width. Unit: px |

Directly using **MeasureText** can lead to the issue of [ambiguous UI context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context). To avoid this, obtain the [MeasureUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-measureutils) object associated with the current UI context by using the [getMeasureUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getmeasureutils12) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).

**Example**

```
import { MeasureText } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  @State textWidth: number = MeasureText.measureText({
    // You are advised to use this.getUIContext().getMeasureUtils().measureText().
    textContent: "Hello World",
    fontSize: '50px'
  });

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

#### MeasureText.measureTextSize(deprecated)

static measureTextSize(options: MeasureOptions): SizeOptions

Measures the width and height of the given text.

- This API is supported since API version 10 and deprecated since API version 18. You are advised to use [measureTextSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-measureutils#measuretextsize12) instead. Before calling this API, you need to obtain the [MeasureUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-measureutils) object using the [getMeasureUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getmeasureutils12) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext). Directly using **measureTextSize** can lead to the issue of [ambiguous UI context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context).
- Since API version 12, you can use the [getMeasureUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getmeasureutils12) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [MeasureUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-measureutils) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [MeasureOptions](#measureoptions) | Yes | Information about the measured text. |

**Return value**

| Type | Description |
| --- | --- |
| [SizeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#sizeoptions) | Layout width and height occupied by the text. **Note:** The return values of the text width and height are both in px. |

Directly using **MeasureText** can lead to the issue of [ambiguous UI context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context). To avoid this, obtain the [MeasureUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-measureutils) object associated with the current UI context by using the [getMeasureUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getmeasureutils12) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).

**Example**

```
import { MeasureText } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  textSize: SizeOptions = MeasureText.measureTextSize({
    // You are advised to use this.getUIContext().getMeasureUtils().measureTextSize().
    textContent: "Hello World",
    fontSize: '50px'
  });

  build() {
    Row() {
      Column() {
        Text(`The width of 'Hello World': ${this.textSize.width}`)
        Text(`The height of 'Hello World': ${this.textSize.height}`)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

#### MeasureOptions

Provides attributes of the measured text.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| textContent | string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | No | Content of the measured text. |
| constraintWidth10+ | number \| string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | Yes | Layout width of the measured text. Value range: [0, +∞). **NOTE** The default unit is vp. The value cannot be a percentage. This parameter takes effect only in the **measureTextSize** API. If it is not set, the text width is the maximum width of a single-line layout. If it is set, the set value is used, which also affects the line breaking mode and height calculation result of the text. **Model restriction:** This API can be used only in the stage model. |
| fontSize | number \| string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | Yes | Font size of the measured text. Value range: [0, +∞). A value beyond the range causes an abnormal calculation result. Default value: **16** **Note:** The value cannot be a percentage. When **fontSize** is of the number type, the fp unit is used since API version 12, and the vp unit is used before API version 12. |
| fontStyle | number \| [FontStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#fontstyle) | No | Yes | Font style of the measured text. Default value: **FontStyle.Normal** The value range of the number type is [0, 1], with an interval of 1, corresponding to the enumerated values in **FontStyle** in sequence. When the value is out of range, the default value **FontStyle.Normal** is used. |
| fontWeight | number \| string \| [FontWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#fontweight) | No | Yes | Font weight of the measured text. The value range of the number type is [100, 900], with an interval of 100. The default value is **400**. A larger value indicates a heavier font weight. When the value is out of range or not on an interval value, the default value **400** is used. For the string type, only strings of the number type, for example, "400", as well as "bold", "bolder", "lighter", "regular", and "medium" are supported, which correspond to the enumerated values in **FontWeight**. Default value: **FontWeight.Normal** |
| fontFamily | string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | Yes | Font family of the measured text. The default font is **'HarmonyOS Sans'**, and currently only this font is supported. When another font name is set, the default font **'HarmonyOS Sans'** is used. |
| letterSpacing | number \| string | No | Yes | Letter spacing of the measured text. Default value: **0** **Note:** The default unit is vp. The string type supports strings with units, for example, **'10px'** and **'10vp'**. |
| textAlign10+ | number \| [TextAlign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#textalign) | No | Yes | Horizontal alignment mode of the measured text. Default value: **TextAlign.Start** The value range of the number type is [0, 3], with an interval of 1, corresponding to the enumerated values in **TextAlign** in sequence. When the value is out of range, the default value **TextAlign.Start** is used. **Model restriction:** This API can be used only in the stage model. |
| overflow10+ | number \| [TextOverflow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#textoverflow) | No | Yes | Truncation mode when the measured text is too long. It takes effect only when used together with **maxLines**. Default value: **1** The value range of the number type is [0, 3], with an interval of 1, corresponding to the enumerated values in **TextOverflow** in sequence. When the value is out of range, the default value **1** is used. **Note:** When set to **TextOverflow.Ellipsis**, it can be used together with **wordBreak.BREAK_ALL** and **maxLines** to truncate English words by letter and display the excess part with an ellipsis. **Model restriction:** This API can be used only in the stage model. |
| maxLines10+ | number | No | Yes | Maximum number of lines of the measured text. When the actual number of lines exceeds this value, the calculation result of **measureTextSize** is based on the maximum number of lines, and the excess part is not included in the height calculation. Value range: [0, INT32_MAX]. When a negative number or a value beyond the range is passed in, the default value is used. Default value: no limit **Note:** It can be used together with **TextOverflow.Ellipsis** of **overflow** and **wordBreak.BREAK_ALL** to truncate English words by letter and display the excess part with an ellipsis. **Model restriction:** This API can be used only in the stage model. |
| lineHeight10+ | number \| string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | Yes | Line height of the measured text, which affects the height calculation result and line spacing of multi-line text. A larger value indicates larger line spacing. Value range: [0, +∞). The string type supports strings with units, for example, **'10px'** and **'10vp'**. Default value: the default line height of the system The default unit is vp. **Model restriction:** This API can be used only in the stage model. |
| baselineOffset10+ | number \| string | No | Yes | Baseline offset of the measured text. Default value: **0**. Unit: vp. The string type supports strings with units, for example, **'10px'** and **'10vp'**. **Note:** A positive number indicates that the baseline is offset upward, and a negative number indicates that the baseline is offset downward. **Model restriction:** This API can be used only in the stage model. |
| textCase10+ | number \| [TextCase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#textcase) | No | Yes | Case of the measured text. Default value: **TextCase.Normal** The value range of the number type is [0, 2], with an interval of 1, corresponding to the enumerated values in **TextCase** in sequence. When the value is out of range, the default value **TextCase.Normal** is used. **Model restriction:** This API can be used only in the stage model. |
| textIndent11+ | number \| string | No | Yes | Indentation of the first line of text. Value range: [0, +∞). When the value is out of range, the default value **0** is used. Default value: **0**. **Note:** The default unit is vp. The string type supports strings with units, for example, **'10px'** and **'10vp'**. **Model restriction:** This API can be used only in the stage model. |
| wordBreak11+ | [WordBreak](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#wordbreak11) | No | Yes | Word breaking rule. Default value: **WordBreak.BREAK_WORD** **Note:** WordBreak.BREAK_ALL, when used together with **TextOverflow.Ellipsis** of **overflow** and **maxLines**, can truncate English words by letter and display the excess part with an ellipsis. **Model restriction:** This API can be used only in the stage model. |
