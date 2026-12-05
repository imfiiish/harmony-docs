---
title: "Class (TypefaceArguments)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-typefacearguments
fileName: arkts-apis-graphics-drawing-typefacearguments
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > ArkTS APIs > @ohos.graphics.drawing (Drawing Module)"
updated: "2026-12-02 11:53:45"
---
# Class (TypefaceArguments)

Provides a class for configuring font attributes, used to configure the attribute parameters of a variable font (such as axis tags like the font weight dimension and their corresponding attribute values).

- The initial APIs of this module are supported since API version 11. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this class are supported since API version 20.
- This module uses the physical pixel unit, px.
- The module operates under a single-threaded model. The caller needs to manage thread safety and context state transitions.

#### Modules to Import

```
import { drawing } from '@kit.ArkGraphics2D';
```

#### constructor20+

constructor()

Constructor for typeface arguments.

**Atomic service API**: This API can be used in atomic services since API version 22.

**System capability**: SystemCapability.Graphics.Drawing

**Example**

```
import { drawing } from '@kit.ArkGraphics2D';
let typefaceArgument = new drawing.TypefaceArguments();
```

#### addVariation20+

addVariation(axis: string, value: number)

Adds a variable dimension axis tag and its corresponding attribute value to the font attributes.

**Atomic service API**: This API can be used in atomic services since API version 22.

**System capability**: SystemCapability.Graphics.Drawing

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| axis | string | Yes | Variable-dimension axis label of the font attribute object. The supported labels depend on the loaded font file. For details about the supported attributes and label values, see the corresponding font file. |
| value | number | Yes | Attribute value corresponding to the variable-dimension axis label of the font attribute object. The value must be within the range supported by the font file. Otherwise, it does not take effect. If the attribute value is less than the supported minimum, it defaults to the minimum. If the attribute value is greater than the supported maximum, it defaults to the maximum. Open the corresponding font file to view the supported attribute values. |

**Error codes**

For details about the following error code, see [Drawing and Display Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-drawing).

| ID | Error Message |
| --- | --- |
| 25900001 | Parameter error.Possible causes: Incorrect parameter range. |

**Example**

```
import { drawing } from '@kit.ArkGraphics2D';

let typefaceArgument = new drawing.TypefaceArguments();
typefaceArgument.addVariation('wght', 10);
```
