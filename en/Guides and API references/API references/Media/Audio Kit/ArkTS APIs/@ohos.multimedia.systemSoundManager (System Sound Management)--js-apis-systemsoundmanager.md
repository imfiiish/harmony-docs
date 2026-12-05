---
title: "@ohos.multimedia.systemSoundManager (System Sound Management)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-systemsoundmanager
fileName: js-apis-systemsoundmanager
lang: en
section: "Guides and API references > API references > Media > Audio Kit > ArkTS APIs"
updated: "2026-12-02 11:53:57"
---
# @ohos.multimedia.systemSoundManager (System Sound Management)

This module provides system sound management capabilities, including the definition of system sound effect types and the acquisition of system sound effect players. When you need to play system sound effects in an application to unify the use of system preset sound effects and deliver a consistent user experience, use the APIs of this module to complete the related operations.

**Note**:

The initial APIs of this module are supported since API version 23. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { systemSoundManager } from '@kit.AudioKit';
```

#### SystemSoundType

Enumerates the system sound effect types.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.SystemSound.Core

| Name | Value | Description |
| --- | --- | --- |
| PHOTO_SHUTTER | 0 | Camera shutter sound. |
| VIDEO_RECORDING_BEGIN | 1 | Video recording start sound. |
| VIDEO_RECORDING_END | 2 | Video recording end sound. |

#### systemSoundManager.createSystemSoundPlayer

createSystemSoundPlayer(): Promise<SystemSoundPlayer | null>

Creates a **SystemSoundPlayer** object. This API uses a promise to return the result.

- After calling createSystemSoundPlayer() to create a player, you must call release() to release the player resources when the player is no longer used.
- For details about the usage and the relationship between methods, see SystemSoundPlayer (System Sound Player).

**System capability**: SystemCapability.Multimedia.SystemSound.Core

**Return value**

| Type | Description |
| --- | --- |
| Promise<[SystemSoundPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-systemsoundplayer#systemsoundplayer) \| null> | The system sound player object, used to play system sound effects such as the camera shutter sound and video recording sound; null is returned on failure. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400101 | No memory. Return by promise. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

let systemSoundPlayer: systemSoundManager.SystemSoundPlayer | null = null;

systemSoundManager.createSystemSoundPlayer().then((systemSoundPlayerInstance) => {
  systemSoundPlayer = systemSoundPlayerInstance;
  console.info('Succeeded in creating the system sound player.');
}).catch((err: BusinessError) => {
  console.error(`Failed to create the system sound player. Code: ${err.code}, message: ${err.message}`);
});
```

#### SystemSoundPlayer

type SystemSoundPlayer = _SystemSoundPlayer

Defines a system sound effect player object, which is used to play system sound effects such as the camera shutter sound and the video recording sound.

**System capability**: SystemCapability.Multimedia.SystemSound.Core

| Type | Description |
| --- | --- |
| [_SystemSoundPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-systemsoundplayer#systemsoundplayer) | System sound effect player object. |
