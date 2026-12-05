---
title: "Symbol Glyph Modifier"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-symbolglyphmodifier
fileName: ts-universal-attributes-attribute-symbolglyphmodifier
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Attributes > Dynamic Attributes and Customization"
updated: "2026-12-02 11:59:59"
---
# Symbol Glyph Modifier

**SymbolGlyphModifier** is used to dynamically set the attributes and styles of the **SymbolGlyph** component. The **if/else** statements can be used. [SymbolGlyph](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph) is a component used to display symbol glyphs.

The initial APIs of this module are supported since API version 12. Updates will be marked with a superscript to indicate their earliest API version.

#### SymbolGlyphModifier

Defines the **SymbolGlyphModifier**.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### constructor

constructor(src?: Resource)

A constructor used to create a **SymbolGlyphModifier** object.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| src | [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | Resource information. |

#### applyNormalAttribute

applyNormalAttribute?(instance: SymbolGlyphAttribute): void

Applies the style of a component in the normal state.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| instance | [SymbolGlyphAttribute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph) | Yes | Dynamic attribute setting for the SymbolGlyph component. |

#### Example

This example demonstrates how to use [SymbolGlyphModifier](#symbolglyphmodifier) and the [cancelButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#cancelbutton18) attribute of the **TextInput** component to customize the style of the symbol-type cancel button on the right side of the text box.

```
import { SymbolGlyphModifier } from '@kit.ArkUI';

// xxx.ets
@Entry
@Component
struct Index {
  @State text: string = '';
  symbolModifier: SymbolGlyphModifier =
    new SymbolGlyphModifier($r('sys.symbol.trash')).fontColor([Color.Red]).fontSize(16).fontWeight(FontWeight.Regular);

  build() {
    Column() {
      TextInput({ text: this.text, placeholder: 'input your word...' })
        .height(50)
        .cancelButton({
          style: CancelButtonStyle.CONSTANT,
          icon: this.symbolModifier // The symbol type is supported since API version 18.
        })
    }.margin(10)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/1pfY5QAbRz2BB3YQxb-MyA/en-us_image_0000002828670855.png?HW-CC-KV=V1&HW-CC-Date=20261205T130526Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC9753D99C1C8325558FB3E58CD4DA8AE7818795E02ED28B2C82251A931357C1)
