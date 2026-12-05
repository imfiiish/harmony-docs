---
title: "Interface (MacroQuery)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-macroquery
fileName: arkts-apis-camera-macroquery
lang: en
section: "Guides and API references > API references > Media > Camera Kit > ArkTS APIs > @ohos.multimedia.camera (Camera Management)"
updated: "2026-12-02 11:54:39"
---
# Interface (MacroQuery)

MacroQuery provides the API to check the support for macro photography.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 19.

#### Modules to Import

```
import { camera } from '@kit.CameraKit';
```

#### isMacroSupported19+

isMacroSupported(): boolean

Checks whether macro photography is supported in the current state. This API must be called after [commitConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#commitconfig11).

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| boolean | Check result for the support of macro photography. **true** if supported, **false** otherwise. |

**Example**

```
function isMacroSupported(photoSession: camera.PhotoSession): boolean {
  let isSupported: boolean = photoSession.isMacroSupported();
  return isSupported;
}
```
