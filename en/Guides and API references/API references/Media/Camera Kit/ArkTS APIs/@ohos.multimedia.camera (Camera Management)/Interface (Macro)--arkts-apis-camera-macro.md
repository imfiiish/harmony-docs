---
title: "Interface (Macro)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-macro
fileName: arkts-apis-camera-macro
lang: en
section: "Guides and API references > API references > Media > Camera Kit > ArkTS APIs > @ohos.multimedia.camera (Camera Management)"
updated: "2026-12-02 11:54:37"
---
# Interface (Macro)

**Macro** inherits from [MacroQuery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-macroquery).

It provides the API to enable macro photography.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 19.

#### Modules to Import

```
import { camera } from '@kit.CameraKit';
```

#### enableMacro19+

enableMacro(enabled: boolean): void

Enables or disables macro photography.

Before calling this API, call [isMacroSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-macroquery#ismacrosupported19) to check whether the current device supports macro photography.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| enabled | boolean | Yes | Whether to enable macro photography. **true** to enable, **false** otherwise. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400102 | Operation not allowed. |
| 7400103 | Session not config. |

**Example**

```
function enableMacro(photoSession: camera.PhotoSession): void {
  let isSupported: boolean = photoSession.isMacroSupported();
  if (isSupported) {
    photoSession.enableMacro(true);
  }
}
```
