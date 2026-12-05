---
title: "@ohos.graphics.sendableColorSpaceManager (Sendable Color Space Management)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sendablecolorspacemanager
fileName: js-apis-sendablecolorspacemanager
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > ArkTS APIs"
updated: "2026-12-02 11:53:39"
---
# @ohos.graphics.sendableColorSpaceManager (Sendable Color Space Management)

The **sendableColorSpaceManager** module provides APIs for creating and managing sendable color space objects and obtaining basic attributes of sendable color spaces.

The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { sendableColorSpaceManager } from '@kit.ArkGraphics2D';
```

#### ISendable

type ISendable = lang.ISendable

The ISendable type is redefined to align with the API specifications of the current module.

**System capability**: SystemCapability.Graphic.Graphic2D.ColorManager.Core

| Type | Description |
| --- | --- |
| [lang.ISendable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkts-lang#isendable) | Parent type of all sendable types. |

#### sendableColorSpaceManager.create

create(colorSpaceName: colorSpaceManager.ColorSpace): ColorSpaceManager

Creates a standard color space object that is sendable.

**System capability**: SystemCapability.Graphic.Graphic2D.ColorManager.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| colorSpaceName | [colorSpaceManager.ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-colorspacemanager#colorspace) | Yes | Type of the color space. **UNKNOWN** and **CUSTOM** cannot be used when creating standard color space objects. |

**Return value**

| Type | Description |
| --- | --- |
| [ColorSpaceManager](#colorspacemanager) | Sendable color space object created. This instance inherits from **ISendable** and can be passed by reference between concurrent ArkTS instances (including the main thread and the worker threads of TaskPool or Worker). For details, see [Using Sendable Objects](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/sendable-guide). |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [colorSpaceManager Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-colorspace-manager).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible cause: 1.Incorrect parameter type. 2.Parameter verification failed. |
| 18600001 | The parameter value is abnormal. |

**Example**

```
import { colorSpaceManager, sendableColorSpaceManager } from '@kit.ArkGraphics2D';
let colorSpace: sendableColorSpaceManager.ColorSpaceManager;
colorSpace = sendableColorSpaceManager.create(colorSpaceManager.ColorSpace.SRGB);
```

#### sendableColorSpaceManager.create

create(primaries: colorSpaceManager.ColorSpacePrimaries, gamma: number): ColorSpaceManager

Creates a custom color space object that is sendable.

**System capability**: SystemCapability.Graphic.Graphic2D.ColorManager.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| primaries | [colorSpaceManager.ColorSpacePrimaries](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-colorspacemanager#colorspaceprimaries) | Yes | Primaries of the color space. |
| gamma | number | Yes | Gamma value of the color space, which is a floating point number greater than 0. |

**Return value**

| Type | Description |
| --- | --- |
| [ColorSpaceManager](#colorspacemanager) | Sendable color space object created. The color space type is **CUSTOM**, which is one of the enumerated values of [colorSpaceManager.ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-colorspacemanager#colorspace). This instance inherits from **ISendable** and can be passed by reference between concurrent ArkTS instances (including the main thread and the worker threads of TaskPool or Worker). For details, see [Using Sendable Objects](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/sendable-guide). |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [colorSpaceManager Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-colorspace-manager).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible cause: 1.Incorrect parameter type. 2.Parameter verification failed. |
| 18600001 | The parameter value is abnormal. |

**Example**

```
import { colorSpaceManager, sendableColorSpaceManager } from '@kit.ArkGraphics2D';
let colorSpace: sendableColorSpaceManager.ColorSpaceManager;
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
let gamma: number = 2.2;
colorSpace = sendableColorSpaceManager.create(primaries, gamma);
```

#### ColorSpaceManager

Implements management of color space objects.

Before calling any of the following APIs, you must use [create()](#sendablecolorspacemanagercreate) to create a color space manager.

#### getColorSpaceName

getColorSpaceName(): colorSpaceManager.ColorSpace

Obtains the color space type.

**System capability**: SystemCapability.Graphic.Graphic2D.ColorManager.Core

**Return value**

| Type | Description |
| --- | --- |
| [colorSpaceManager.ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-colorspacemanager#colorspace) | Color space type. |

**Example**

```
let spaceName: colorSpaceManager.ColorSpace = colorSpace.getColorSpaceName();
```

#### getWhitePoint

getWhitePoint(): collections.Array<number>

Obtains the coordinates of the white point in the color space.

**System capability**: SystemCapability.Graphic.Graphic2D.ColorManager.Core

**Return value**

| Type | Description |
| --- | --- |
| [collections.Array<number>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-collections-array) | Coordinates [x, y] of the white point. |

**Example**

```
import { collections } from '@kit.ArkTS';
let point: collections.Array<number> = colorSpace.getWhitePoint();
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
let gamma: number = colorSpace.getGamma();
```
