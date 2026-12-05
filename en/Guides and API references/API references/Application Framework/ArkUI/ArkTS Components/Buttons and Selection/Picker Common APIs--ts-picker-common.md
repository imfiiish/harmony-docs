---
title: "Picker Common APIs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-picker-common
fileName: ts-picker-common
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Buttons and Selection"
updated: "2026-12-02 11:58:30"
---
# Picker Common APIs

This topic covers the common APIs of picker components.

The initial APIs of this module are supported since API version 10. Updates will be marked with a superscript to indicate their earliest API version.

#### PickerTextStyle

Defines the text style configuration for the picker component.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| color | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Text color. |
| font | [Font](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#font) | No | Yes | Text style. |

#### PickerDialogButtonStyle12+

Defines the button style of the picker dialog box.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [ButtonType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttontype) | No | Yes | Button type. |
| style | [ButtonStyleMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttonstylemode11) | No | Yes | Style and importance of the button. |
| role | [ButtonRole](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttonrole12) | No | Yes | Role of the button. |
| fontSize | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | Yes | Font size of the button. |
| fontColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Color of button text. |
| fontWeight | [FontWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#fontweight) \| number \| string | No | Yes | Font weight of button text For the number type, the value ranges from 100 to 900, at an interval of 100. A larger value indicates a heavier font weight. For the string type, only strings that represent a number, for example, **"200"**, and the following enumerated values of **FontWeight** are supported: **"bold"**, **"bolder"**, **"lighter"**, **"regular"**, and **"medium"**. |
| fontStyle | [FontStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#fontstyle) | No | Yes | Font style of button text. |
| fontFamily | [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) \| string | No | Yes | Font family. The 'HarmonyOS Sans' font and [registered custom fonts](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-font) are supported. |
| backgroundColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Background color of the button. |
| borderRadius | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) \| [BorderRadiuses](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#borderradiuses9) | No | Yes | Corner radius of the button. |
| primary | boolean | No | Yes | Whether the button responds to the **Enter** key by default when the dialog box is displayed and the **Tab** key is not used for sequential focus navigation. **true**: After the dialog box is displayed and the **Tab** key is not used for sequential focus navigation, pressing the **Enter** key triggers the event bound to the button. **false**: After the dialog box is displayed and the **Tab** key is not used for sequential focus navigation, pressing the **Enter** key does not trigger the event bound to the button. Default value: **false**. |

#### DateRange19+

Defines the date range, which specifies the start and end dates.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| start | Date | No | Yes | Start date of the date range. |
| end | Date | No | Yes | End date of the date range. |
