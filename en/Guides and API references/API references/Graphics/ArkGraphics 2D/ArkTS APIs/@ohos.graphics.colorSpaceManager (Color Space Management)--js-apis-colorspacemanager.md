---
title: "@ohos.graphics.colorSpaceManager (Color Space Management)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-colorspacemanager
fileName: js-apis-colorspacemanager
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > ArkTS APIs"
updated: "2026-12-02 11:53:39"
---
# @ohos.graphics.colorSpaceManager (Color Space Management)

The **colorSpaceManager** module provides APIs for creating and managing color space objects and obtaining basic color space attributes.

The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { colorSpaceManager } from '@kit.ArkGraphics2D';
```

#### ColorSpace

Enumerates the color space types.

**System capability**: SystemCapability.Graphic.Graphic2D.ColorManager.Core

| Name | Value | Description |
| --- | --- | --- |
| UNKNOWN | 0 | Unknown type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| ADOBE_RGB_1998 | 1 | Adobe RGB (1998). The conversion function is of the Adobe RGB (1998) type. The encoding range is of the Full type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| DCI_P3 | 2 | DCI-P3. The conversion function is of the Gamma 2.6 type. The encoding range is of the Full type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| DISPLAY_P3 | 3 | Display P3. The conversion function is of the SRGB type. The encoding range is of the Full type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| SRGB | 4 | SRGB. The conversion function is of the SRGB type. The encoding range is of the Full type. This is the default color space type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| CUSTOM | 5 | Custom type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| BT70911+ | 6 | BT709. The conversion function is of the BT709 type. The encoding range is of the Full type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| BT601_EBU11+ | 7 | BT601_P. The conversion function is of the BT709 type. The encoding range is of the Full type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| BT601_SMPTE_C11+ | 8 | BT601_N. The conversion function is of the BT709 type. The encoding range is of the Full type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| BT2020_HLG11+ | 9 | BT2020. The conversion function is of the HLG type. The encoding range is of the Full type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| BT2020_PQ11+ | 10 | BT2020. The conversion function is of the PQ type. The encoding range is of the Full type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| P3_HLG11+ | 11 | Display P3. The conversion function is of the HLG type. The encoding range is of the Full type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| P3_PQ11+ | 12 | Display P3. The conversion function is of the PQ type. The encoding range is of the Full type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| ADOBE_RGB_1998_LIMIT11+ | 13 | Adobe RGB (1998). The conversion function is of the Adobe RGB (1998) type. The encoding range is of the Limit type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| DISPLAY_P3_LIMIT11+ | 14 | Display P3. The conversion function is of the SRGB type. The encoding range is of the Limit type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| SRGB_LIMIT11+ | 15 | SRGB. The conversion function is of the SRGB type. The encoding range is of the Limit type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| BT709_LIMIT11+ | 16 | BT709. The conversion function is of the BT709 type. The encoding range is of the Limit type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| BT601_EBU_LIMIT11+ | 17 | BT601_P. The conversion function is of the BT709 type. The encoding range is of the Limit type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| BT601_SMPTE_C_LIMIT11+ | 18 | BT601_N. The conversion function is of the BT709 type. The encoding range is of the Limit type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| BT2020_HLG_LIMIT11+ | 19 | BT2020. The conversion function is of the HLG type. The encoding range is of the Limit type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| BT2020_PQ_LIMIT11+ | 20 | BT2020. The conversion function is of the PQ type. The encoding range is of the Limit type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| P3_HLG_LIMIT11+ | 21 | Display P3. The conversion function is of the HLG type. The encoding range is of the Limit type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| P3_PQ_LIMIT11+ | 22 | Display P3. The conversion function is of the PQ type. The encoding range is of the Limit type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| LINEAR_P311+ | 23 | Display P3. The conversion function is of the Linear type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| LINEAR_SRGB11+ | 24 | SRGB. The conversion function is of the Linear type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| LINEAR_BT70911+ | 24 | Same as that of LINEAR_SRGB. BT709. The conversion function is of the Linear type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| LINEAR_BT202011+ | 25 | BT2020. The conversion function is of the Linear type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| H_LOG18+ | 26 | BT2020. The conversion function is of the LOG type. |
| DISPLAY_BT2020_SRGB20+ | 27 | DISPLAY BT2020. The conversion function is of the SRGB type. The encoding range is of the Full type. |
| DISPLAY_SRGB11+ | 4 | Same as that of SRGB. SRGB. The conversion function is of the SRGB type. The encoding range is of the Full type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| DISPLAY_P3_SRGB11+ | 3 | Same as that of DISPLAY_P3. Display P3. The conversion function is of the SRGB type. The encoding range is of the Full type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| DISPLAY_P3_HLG11+ | 11 | Same as that of P3_HLG. Display P3. The conversion function is of the HLG type. The encoding range is of the Full type. **Atomic service API**: This API can be used in atomic services since API version 12. |
| DISPLAY_P3_PQ11+ | 12 | Same as that of P3_PQ. Display P3. The conversion function is of the PQ type. The encoding range is of the Full type. **Atomic service API**: This API can be used in atomic services since API version 12. |

#### ColorSpacePrimaries

The three primary colors (red, green, blue) and white as defined by the gamut standard, whose positions in the color space are represented by (x, y) coordinates based on real-world chromaticity.

**System capability**: SystemCapability.Graphic.Graphic2D.ColorManager.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| redX | number | No | No | X coordinate of the red color in the color space. |
| redY | number | No | No | Y coordinate of the red color in the color space. |
| greenX | number | No | No | X coordinate of the green color in the color space. |
| greenY | number | No | No | Y coordinate of the green color in the color space. |
| blueX | number | No | No | X coordinate of the blue color in the color space. |
| blueY | number | No | No | Y coordinate of the blue color in the color space. |
| whitePointX | number | No | No | X coordinate of the white point in the color space. |
| whitePointY | number | No | No | Y coordinate of the white point in the color space. |

#### colorSpaceManager.create

create(colorSpaceName: ColorSpace): ColorSpaceManager

Creates a standard color space object.

**System capability**: SystemCapability.Graphic.Graphic2D.ColorManager.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| colorSpaceName | [ColorSpace](#colorspace) | Yes | Type of the color space. **UNKNOWN** and **CUSTOM** cannot be used when creating standard color space objects. |

**Return value**

| Type | Description |
| --- | --- |
| [ColorSpaceManager](#colorspacemanager) | Color space object created. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [colorSpaceManager Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-colorspace-manager).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible cause: 1.Incorrect parameter type. 2.Parameter verification failed. |
| 18600001 | The parameter value is abnormal. |

**Example**

```
try {
  let colorSpace = colorSpaceManager.create(colorSpaceManager.ColorSpace.SRGB);
} catch (err) {
  console.error(`Failed to create SRGB colorSpace. Cause: ` + JSON.stringify(err));
}
```

#### colorSpaceManager.create

create(primaries: ColorSpacePrimaries, gamma: number): ColorSpaceManager

Creates a custom color space object.

**System capability**: SystemCapability.Graphic.Graphic2D.ColorManager.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| primaries | [ColorSpacePrimaries](#colorspaceprimaries) | Yes | Primaries of the color space. |
| gamma | number | Yes | Gamma value of the color space, which is a floating point number greater than 0. |

**Return value**

| Type | Description |
| --- | --- |
| [ColorSpaceManager](#colorspacemanager) | Color space object created. The color space type is **CUSTOM** of [ColorSpace](#colorspace). |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [colorSpaceManager Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-colorspace-manager).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible cause: 1.Incorrect parameter type. 2.Parameter verification failed. |
| 18600001 | The parameter value is abnormal. |

**Example**

```
try {
  let primaries: colorSpaceManager.ColorSpacePrimaries = {
    redX: 0.1,
    redY: 0.1,
    greenX: 0.2,
    greenY: 0.2,
    blueX: 0.3,
    blueY: 0.3,
    whitePointX: 0.4,
    whitePointY: 0.4
  };
  let gamma = 2.2;
  let colorSpace = colorSpaceManager.create(primaries, gamma);
} catch (err) {
  console.error(`Failed to create colorSpace with customized primaries and gamma. Cause: ` + JSON.stringify(err));
}
```

#### ColorSpaceManager

Implements management of color space objects.

Before calling any of the following APIs, you must use [create()](#colorspacemanagercreate) to create a color space manager.

#### getColorSpaceName

getColorSpaceName(): ColorSpace

Obtains the color space type.

**System capability**: SystemCapability.Graphic.Graphic2D.ColorManager.Core

**Return value**

| Type | Description |
| --- | --- |
| [ColorSpace](#colorspace) | Color space type. |

**Example**

```
try {
  let spaceName = colorSpace.getColorSpaceName();
  console.info(`spaceName: ` + spaceName.toString());
} catch (err) {
  console.error(`Fail to get colorSpace's name. Cause: ` + JSON.stringify(err));
}
```

#### getWhitePoint

getWhitePoint(): Array<number>

Obtains the coordinates of the white point in the color space.

**System capability**: SystemCapability.Graphic.Graphic2D.ColorManager.Core

**Return value**

| Type | Description |
| --- | --- |
| Array<number> | Coordinates [x, y] of the white point. |

**Example**

```
try {
  let point = colorSpace.getWhitePoint();
  console.info(`point: ` + point.toString());
} catch (err) {
  console.error(`Failed to get white point. Cause: ` + JSON.stringify(err));
}
```

#### getGamma

getGamma(): number

Obtains the gamma of the color space.

**System capability**: SystemCapability.Graphic.Graphic2D.ColorManager.Core

**Return value**

| Type | Description |
| --- | --- |
| number | Gamma of the color space. |

**Example**

```
try {
  let gamma = colorSpace.getGamma();
  console.info(`gamma: ` + gamma.toString());
} catch (err) {
  console.error(`Failed to get gamma. Cause: ` + JSON.stringify(err));
}
```
