---
title: "SystemSoundPlayer (Sound Effect Player)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-systemsoundplayer
fileName: js-apis-inner-multimedia-systemsoundplayer
lang: en
section: "Guides and API references > API references > Media > Audio Kit > ArkTS APIs > multimedia"
updated: "2026-12-02 11:53:59"
---
# SystemSoundPlayer (Sound Effect Player)

This module provides the system sound effect playback capability, including loading and unloading of system sounds, and supports the playback of system sound effects such as photo capture and video recording. When standard system notification sounds need to be integrated into an application to improve user experience consistency, use the APIs of this module to complete the related operations.

**SystemSoundPlayer** needs to be used with [@ohos.multimedia.systemSoundManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-systemsoundmanager) to complete the function of managing system sounds.

The initial APIs of this module are supported since API version 23. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { systemSoundManager } from '@kit.AudioKit';
```

#### SystemSoundPlayer

**SystemSoundPlayer** provides playback functions for camera shutter and video recording sounds. Before calling the APIs of **SystemSoundPlayer**, you need to create a **SystemSoundPlayer** object through [createSystemSoundPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-systemsoundmanager#systemsoundmanagercreatesystemsoundplayer).

#### load

load(soundType: systemSoundManager.SystemSoundType): Promise<void>

Loads the system sound effect. This API uses a promise to return the result.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.SystemSound.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| soundType | [systemSoundManager.SystemSoundType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-systemsoundmanager#systemsoundtype) | Yes | System sound effect type to load. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400103 | I/O error. |
| 5400105 | Crash or blocking occurs in system process. |
| 5400108 | Parameter check failed. Returned by promise. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

systemSoundPlayer?.load(systemSoundManager.SystemSoundType.PHOTO_SHUTTER).then(() => {
  console.info('Succeeded in loading the system sound.');
}).catch((err: BusinessError) => {
  console.error(`Failed to load the system sound. Code: ${err.code}, message: ${err.message}`);
});
```

#### play

play(soundType: systemSoundManager.SystemSoundType): Promise<void>

Plays the system sound effect. This API uses a promise to return the result.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.SystemSound.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| soundType | [systemSoundManager.SystemSoundType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-systemsoundmanager#systemsoundtype) | Yes | Type of the system sound effect to play. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400103 | I/O error. |
| 5400105 | Crash or blocking occurs in system process. |
| 5400108 | Parameter check failed. Returned by promise. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

systemSoundPlayer?.play(systemSoundManager.SystemSoundType.PHOTO_SHUTTER).then(() => {
  console.info('Succeeded in playing the system sound.');
}).catch((err: BusinessError) => {
  console.error(`Failed to play the system sound. Code: ${err.code}, message: ${err.message}`);
});
```

#### unload

unload(soundType: systemSoundManager.SystemSoundType): Promise<void>

Unloads the system sound effect that has been loaded. This API uses a promise to return the result.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.SystemSound.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| soundType | [systemSoundManager.SystemSoundType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-systemsoundmanager#systemsoundtype) | Yes | Type of the system sound effect to unload. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400105 | Crash or blocking occurs in system process. |
| 5400108 | Parameter check failed. Returned by promise. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

systemSoundPlayer?.unload(systemSoundManager.SystemSoundType.PHOTO_SHUTTER).then(() => {
  console.info('Succeeded in unloading the system sound.');
}).catch((err: BusinessError) => {
  console.error(`Failed to unload the system sound. Code: ${err.code}, message: ${err.message}`);
});
```

#### release

release(): Promise<void>

Releases the system sound effect player. This API uses a promise to return the result.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.SystemSound.Core

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400105 | Crash or blocking occurs in system process. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

systemSoundPlayer?.release().then(() => {
  console.info('Succeeded in releasing the system sound player.');
}).catch((err: BusinessError) => {
  console.error(`Failed to release the system sound player. Code: ${err.code}, message: ${err.message}`);
});
```
