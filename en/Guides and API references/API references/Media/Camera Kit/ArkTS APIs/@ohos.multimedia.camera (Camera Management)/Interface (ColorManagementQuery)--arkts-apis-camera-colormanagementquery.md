---
title: "Interface (ColorManagementQuery)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-colormanagementquery
fileName: arkts-apis-camera-colormanagementquery
lang: en
section: "Guides and API references > API references > Media > Camera Kit > ArkTS APIs > @ohos.multimedia.camera (Camera Management)"
updated: "2026-12-02 11:54:30"
---
# Interface (ColorManagementQuery)

ColorManagementQuery provides the APIs for color space query.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 12.

#### Modules to Import

```
import { camera } from '@kit.CameraKit';
```

#### getSupportedColorSpaces12+

getSupportedColorSpaces(): Array<colorSpaceManager.ColorSpace>

Obtains the supported color spaces.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| Array<[colorSpaceManager.ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-colorspacemanager#colorspace)> | Array of color spaces supported. If the API call fails, undefined is returned. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| Error Code | Error Message |
| --- | --- |
| 7400103 | Session not config, only throw in session usage. Applicable versions: 12-17 |

**Example**

```
import { colorSpaceManager } from '@kit.ArkGraphics2D';

function getSupportedColorSpaces(session: camera.PhotoSession): Array<colorSpaceManager.ColorSpace> {
  let colorSpaces: Array<colorSpaceManager.ColorSpace> = [];
  colorSpaces = session.getSupportedColorSpaces();
  return colorSpaces;
}
```
