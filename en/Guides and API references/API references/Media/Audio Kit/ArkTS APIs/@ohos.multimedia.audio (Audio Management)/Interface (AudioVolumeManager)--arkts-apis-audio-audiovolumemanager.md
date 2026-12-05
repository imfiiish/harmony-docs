---
title: "Interface (AudioVolumeManager)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiovolumemanager
fileName: arkts-apis-audio-audiovolumemanager
lang: en
section: "Guides and API references > API references > Media > Audio Kit > ArkTS APIs > @ohos.multimedia.audio (Audio Management)"
updated: "2026-12-02 11:54:29"
---
# Interface (AudioVolumeManager)

**AudioVolumeManager** is a volume management module in the audio system. This module provides audio volume management capabilities, including obtaining and setting the app-level volume, obtaining the audio stream volume and volume range, and listening for system and app-level volume changes. When you need to precisely control the app volume or respond to system volume changes, use the APIs of this module to perform related operations.

Before calling any API in AudioVolumeManager, you must use [getVolumeManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiomanager#getvolumemanager9) to obtain an AudioVolumeManager instance.

- The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 9.

#### Modules to Import

```
import { audio } from '@kit.AudioKit';
```

#### getVolumeGroupManager9+

getVolumeGroupManager(groupId: number, callback: AsyncCallback<AudioVolumeGroupManager>): void

Obtains a VolumeGroupManager instance. This API uses an asynchronous callback to return the result.

**System capability**: SystemCapability.Multimedia.Audio.Volume

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| groupId | number | Yes | Volume group ID. The default value is **DEFAULT_VOLUME_GROUP_ID**. |
| callback | AsyncCallback<[AudioVolumeGroupManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiovolumegroupmanager)> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined** and **data** is the VolumeGroupManager instance obtained; otherwise, **err** is an error object. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

let groupId: number = audio.DEFAULT_VOLUME_GROUP_ID;
let audioVolumeGroupManager: audio.AudioVolumeGroupManager;

audioVolumeManager.getVolumeGroupManager(groupId, (err: BusinessError, value: audio.AudioVolumeGroupManager) => {
  if (err) {
    console.error(`Failed to obtain the volume group manager. Code: ${err.code}, message: ${err.message}`);
    return;
  }
  audioVolumeGroupManager = value;
  console.info('Succeeded in obtaining the volume group manager.');
});
```

#### getVolumeGroupManager9+

getVolumeGroupManager(groupId: number): Promise<AudioVolumeGroupManager>

Obtains a VolumeGroupManager instance. This API uses a promise to return the result.

**System capability**: SystemCapability.Multimedia.Audio.Volume

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| groupId | number | Yes | Volume group ID. The default value is **DEFAULT_VOLUME_GROUP_ID**. |

**Return value**

| Type | Description |
| --- | --- |
| Promise< [AudioVolumeGroupManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiovolumegroupmanager) > | Promise used to return the VolumeGroupManager instance. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

let groupId: number = audio.DEFAULT_VOLUME_GROUP_ID;
let audioVolumeGroupManager: audio.AudioVolumeGroupManager;

audioVolumeManager.getVolumeGroupManager(groupId).then((value: audio.AudioVolumeGroupManager) => {
  audioVolumeGroupManager = value;
  console.info('Succeeded in obtaining the volume group manager.');
}).catch((err: BusinessError) => {
  console.error(`Failed to obtain the volume group manager. Code: ${err.code}, message: ${err.message}`);
});
```

#### getVolumeGroupManagerSync10+

getVolumeGroupManagerSync(groupId: number): AudioVolumeGroupManager

Obtains a VolumeGroupManager instance. This API returns the result synchronously.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.Multimedia.Audio.Volume

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| groupId | number | Yes | Volume group ID. The default value is **DEFAULT_VOLUME_GROUP_ID**. |

**Return value**

| Type | Description |
| --- | --- |
| [AudioVolumeGroupManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiovolumegroupmanager) | VolumeGroupManager instance. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Audio Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-audio).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1.Mandatory parameters are left unspecified. 2.Incorrect parameter types. |
| 6800101 | Parameter verification failed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

try {
  let audioVolumeGroupManager: audio.AudioVolumeGroupManager = audioVolumeManager.getVolumeGroupManagerSync(audio.DEFAULT_VOLUME_GROUP_ID);
  console.info('Succeeded in obtaining the volume group manager.');
} catch (err) {
  let error = err as BusinessError;
  console.error(`Failed to obtain the volume group manager. Code: ${error.code}, message: ${error.message}`);
}
```

#### getAppVolumePercentage19+

getAppVolumePercentage(): Promise<number>

Obtains the volume of the application. (The volume range is 0 to 100.) This API uses a promise to return the result.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.Multimedia.Audio.Volume

**Return value**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return the app volume. The value range is [0, 100], in percentage (%). |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

audioVolumeManager.getAppVolumePercentage().then((value: number) => {
  console.info(`Succeeded in obtaining the app volume percentage, appVolumePercentage: ${value}.`);
}).catch((err: BusinessError) => {
  console.error(`Failed to obtain the app volume percentage. Code: ${err.code}, message: ${err.message}`);
});
```

#### setAppVolumePercentage19+

setAppVolumePercentage(volume: number): Promise<void>

Sets the volume (within a range of 0 to 100) for the application. This API uses a promise to return the result.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.Multimedia.Audio.Volume

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| volume | number | Yes | Volume to set. The value range is [0, 100], in percentage (%). |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Audio Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-audio).

| ID | Error Message |
| --- | --- |
| 6800101 | Parameter verification failed. |
| 6800301 | Crash or blocking occurs in system process. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

audioVolumeManager.setAppVolumePercentage(20).then(() => {
  console.info('Succeeded in setting the app volume percentage.');
}).catch((err: BusinessError) => {
  console.error(`Failed to set the app volume percentage. Code: ${err.code}, message: ${err.message}`);
});
```

#### on('volumeChange')(deprecated)

on(type: 'volumeChange', callback: Callback<VolumeEvent>): void

Subscribes to the system volume change event, which is triggered when the system volume is changed. This API uses an asynchronous callback to return the result.

This API is supported since API version 9 and deprecated since API version 20. You are advised to use [on('streamVolumeChange')](#onstreamvolumechange20) instead.

**System capability**: SystemCapability.Multimedia.Audio.Volume

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The event **'volumeChange'** is triggered when the system volume is changed. |
| callback | Callback<[VolumeEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#volumeevent9)> | Yes | Callback used to return the changed volume. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Audio Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-audio).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1.Mandatory parameters are left unspecified; 2.Incorrect parameter types. |
| 6800101 | Parameter verification failed. |

**Example**

```
audioVolumeManager.on('volumeChange', (volumeEvent: audio.VolumeEvent) => {
  console.info(`Volume changed, volumeEvent: ${JSON.stringify(volumeEvent)}.`);
});
```

#### off('volumeChange')(deprecated)

off(type: 'volumeChange', callback?: Callback<VolumeEvent>): void

Unsubscribes from the system volume change event.

This API is supported since API version 12 and deprecated since API version 20. You are advised to use [off('streamVolumeChange')](#offstreamvolumechange20) instead.

**System capability**: SystemCapability.Multimedia.Audio.Volume

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. This field has a fixed value of **'volumeChange'**. |
| callback | Callback<[VolumeEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#volumeevent9)> | No | Callback used to return the result. If a callback is passed, only the listener for events corresponding to this callback will be unregistered. The callback must be the same as that bound to [on('volumeChange')](#onvolumechangedeprecated). If no parameter is passed, all listeners for events of this event type will be unregistered. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Audio Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-audio).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1.Mandatory parameters missing; 2.Incorrect parameter types. |
| 6800101 | Parameter verification failed. |

**Example**

```
// Cancel all subscriptions to the event.
audioVolumeManager.off('volumeChange');

// For the same event, if the callback parameter passed to the off API is the same as that passed to the on API, the off API cancels the subscription registered with the specified callback parameter.
let volumeChangeCallback = (volumeEvent: audio.VolumeEvent) => {
  console.info(`Volume changed, volumeEvent: ${JSON.stringify(volumeEvent)}.`);
};

audioVolumeManager.on('volumeChange', volumeChangeCallback);

audioVolumeManager.off('volumeChange', volumeChangeCallback);
```

#### on('appVolumeChange')19+

on(type: 'appVolumeChange', callback: Callback<VolumeEvent>): void

Subscribes to the application-level volume change event of the application (triggered when the application-level volume is changed). This API uses an asynchronous callback to return the result.

**System capability**: SystemCapability.Multimedia.Audio.Volume

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The event **'appVolumeChange'** is triggered when the application-level volume is changed. |
| callback | Callback<[VolumeEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#volumeevent9)> | Yes | Callback used to return the changed volume. |

**Error codes**

For details about the error codes, see [Audio Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-audio).

| ID | Error Message |
| --- | --- |
| 6800101 | Parameter verification failed. |

**Example**

```
audioVolumeManager.on('appVolumeChange', (volumeEvent: audio.VolumeEvent) => {
  console.info(`App volume changed, appVolumeEvent: ${JSON.stringify(volumeEvent)}.`);
});
```

#### off('appVolumeChange')19+

off(type: 'appVolumeChange', callback?: Callback<VolumeEvent>): void

Unsubscribes from the app-level volume change event of the app.

**System capability**: SystemCapability.Multimedia.Audio.Volume

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. This field has a fixed value of **'appVolumeChange'**. |
| callback | Callback<[VolumeEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#volumeevent9)> | No | Callback used to return the result. If a callback is passed, only the listener for events corresponding to this callback will be unregistered. The callback must be the same as that bound to [on('appVolumeChange')](#onappvolumechange19). If no parameter is passed, all listeners for events of this event type will be unregistered. |

**Error codes**

For details about the error codes, see [Audio Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-audio).

| ID | Error Message |
| --- | --- |
| 6800101 | Parameter verification failed. |

**Example**

```
// Cancel all subscriptions to the event.
audioVolumeManager.off('appVolumeChange');

// For the same event, if the callback parameter passed to the off API is the same as that passed to the on API, the off API cancels the subscription registered with the specified callback parameter.
let appVolumeChangeCallback = (volumeEvent: audio.VolumeEvent) => {
  console.info(`App volume changed, appVolumeEvent: ${JSON.stringify(volumeEvent)}.`);
};

audioVolumeManager.on('appVolumeChange', appVolumeChangeCallback);

audioVolumeManager.off('appVolumeChange', appVolumeChangeCallback);
```

#### getVolumeByStream20+

getVolumeByStream(streamUsage: StreamUsage): number

Obtains the volume of a specified audio stream.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.Multimedia.Audio.Volume

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| streamUsage | [StreamUsage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#streamusage) | Yes | Audio stream for which the volume is to be obtained. |

**Return value**

| Type | Description |
| --- | --- |
| number | Volume. |

**Error codes**

For details about the error codes, see [Audio Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-audio).

| ID | Error Message |
| --- | --- |
| 6800101 | Parameter verification failed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

// Obtain the volume of a specified audio stream.
try {
  let volume: number = audio.getAudioManager().getVolumeManager().getVolumeByStream(audio.StreamUsage.STREAM_USAGE_MUSIC);
  console.info(`Succeeded in obtaining the volume by stream, volume: ${volume}.`);
} catch (err) {
  let error = err as BusinessError;
  console.error(`Failed to obtain the volume by stream. Code: ${error.code}, message: ${error.message}`);
}
```

#### getMinVolumeByStream20+

getMinVolumeByStream(streamUsage: StreamUsage): number

Obtains the minimum volume of a specified audio stream.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.Multimedia.Audio.Volume

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| streamUsage | [StreamUsage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#streamusage) | Yes | Audio stream for which the minimum volume is to be obtained. |

**Return value**

| Type | Description |
| --- | --- |
| number | Volume. |

**Error codes**

For details about the error codes, see [Audio Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-audio).

| ID | Error Message |
| --- | --- |
| 6800101 | Parameter verification failed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

// Obtain the minimum volume of a specified audio stream.
try {
  let volume: number = audio.getAudioManager().getVolumeManager().getMinVolumeByStream(audio.StreamUsage.STREAM_USAGE_MUSIC);
  console.info(`Succeeded in obtaining the minimum volume by stream, minVolume: ${volume}.`);
} catch (err) {
  let error = err as BusinessError;
  console.error(`Failed to obtain the minimum volume by stream. Code: ${error.code}, message: ${error.message}`);
}
```

#### getMaxVolumeByStream20+

getMaxVolumeByStream(streamUsage: StreamUsage): number

Obtains the maximum volume of a specified audio stream.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.Multimedia.Audio.Volume

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| streamUsage | [StreamUsage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#streamusage) | Yes | Audio stream for which the maximum volume is to be obtained. |

**Return value**

| Type | Description |
| --- | --- |
| number | Volume. |

**Error codes**

For details about the error codes, see [Audio Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-audio).

| ID | Error Message |
| --- | --- |
| 6800101 | Parameter verification failed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

// Obtain the maximum volume of a specified audio stream.
try {
  let volume: number = audio.getAudioManager().getVolumeManager().getMaxVolumeByStream(audio.StreamUsage.STREAM_USAGE_MUSIC);
  console.info(`Succeeded in obtaining the maximum volume by stream, maxVolume: ${volume}.`);
} catch (err) {
  let error = err as BusinessError;
  console.error(`Failed to obtain the maximum volume by stream. Code: ${error.code}, message: ${error.message}`);
}
```

#### isSystemMutedForStream20+

isSystemMutedForStream(streamUsage: StreamUsage): boolean

Checks whether a specified audio stream is muted.

**System capability**: SystemCapability.Multimedia.Audio.Volume

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| streamUsage | [StreamUsage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#streamusage) | Yes | Audio stream to check. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Check result for whether the audio stream is muted. **true** if muted, **false** otherwise. |

**Error codes**

For details about the error codes, see [Audio Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-audio).

| ID | Error Message |
| --- | --- |
| 6800101 | Parameter verification failed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

// Check whether a specified audio stream is muted.
try {
  let isMuted: boolean = audio.getAudioManager().getVolumeManager().isSystemMutedForStream(audio.StreamUsage.STREAM_USAGE_MUSIC);
  console.info(`Succeeded in checking whether the system is muted for the stream, isMuted: ${isMuted}.`);
} catch (err) {
  let error = err as BusinessError;
  console.error(`Failed to check whether the system is muted for the stream. Code: ${error.code}, message: ${error.message}`);
}
```

#### getVolumeInUnitOfDbByStream20+

getVolumeInUnitOfDbByStream(streamUsage: StreamUsage, volumeLevel: number, device: DeviceType): number

Obtains the volume (in dB) calculated by the system based on the audio stream, volume level, and device type.

**System capability**: SystemCapability.Multimedia.Audio.Volume

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| streamUsage | [StreamUsage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#streamusage) | Yes | Audio stream type. |
| volumeLevel | number | Yes | Volume level. |
| device | [DeviceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#devicetype) | Yes | Device type. |

**Return value**

| Type | Description |
| --- | --- |
| number | Volume of the audio stream, in dB. |

**Error codes**

For details about the error codes, see [Audio Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-audio).

| ID | Error Message |
| --- | --- |
| 6800101 | Parameter verification failed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

// Obtain the volume (in dB) calculated by the system based on the audio stream, volume level, and device type.
try {
  let volumeInDb: number = audio.getAudioManager().getVolumeManager().getVolumeInUnitOfDbByStream(audio.StreamUsage.STREAM_USAGE_MUSIC, 5, audio.DeviceType.SPEAKER);
  console.info(`Succeeded in obtaining the volume in dB by stream, volumeInDb: ${volumeInDb}.`);
} catch (err) {
  let error = err as BusinessError;
  console.error(`Failed to obtain the volume in dB by stream. Code: ${error.code}, message: ${error.message}`);
}
```

#### on('streamVolumeChange')20+

on(type: 'streamVolumeChange', streamUsage: StreamUsage, callback: Callback<StreamVolumeEvent>): void

Subscribes to the system audio volume change event, which is triggered when the system audio volume is changed. This API uses an asynchronous callback to return the result.

**System capability**: SystemCapability.Multimedia.Audio.Volume

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The event **'streamVolumeChange'** is triggered when the system audio volume is changed. |
| streamUsage | [StreamUsage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#streamusage) | Yes | Type of the audio stream whose volume change needs to be listened for. |
| callback | Callback<[StreamVolumeEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#streamvolumeevent20)> | Yes | Callback used to return the changed volume. |

**Error codes**

For details about the error codes, see [Audio Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-audio).

| ID | Error Message |
| --- | --- |
| 6800101 | Parameter verification failed. |

**Example**

```
audioVolumeManager.on('streamVolumeChange', audio.StreamUsage.STREAM_USAGE_MUSIC, (streamVolumeEvent: audio.StreamVolumeEvent) => {
  console.info(`Stream volume changed, streamVolumeEvent: ${JSON.stringify(streamVolumeEvent)}.`);
});
```

#### off('streamVolumeChange')20+

off(type: 'streamVolumeChange', callback?: Callback<StreamVolumeEvent>): void

Unsubscribes from the system audio stream volume change event.

**System capability**: SystemCapability.Multimedia.Audio.Volume

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. This field has a fixed value of **'streamVolumeChange'**. |
| callback | Callback<[StreamVolumeEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#streamvolumeevent20)> | No | Callback used to return the result. If a callback is passed, only the listener for events corresponding to this callback will be unregistered. The callback must be the same as that bound to [on('streamVolumeChange')](#onstreamvolumechange20). If no parameter is passed, all listeners for events of this event type will be unregistered. |

**Example**

```
// Cancel all subscriptions to the event.
audioVolumeManager.off('streamVolumeChange');

// For the same event, if the callback parameter passed to the off API is the same as that passed to the on API, the off API cancels the subscription registered with the specified callback parameter.
let streamVolumeChangeCallback = (streamVolumeEvent: audio.StreamVolumeEvent) => {
  console.info(`Stream volume changed, streamVolumeEvent: ${JSON.stringify(streamVolumeEvent)}.`);
};

audioVolumeManager.on('streamVolumeChange', audio.StreamUsage.STREAM_USAGE_MUSIC, streamVolumeChangeCallback);

audioVolumeManager.off('streamVolumeChange', streamVolumeChangeCallback);
```
