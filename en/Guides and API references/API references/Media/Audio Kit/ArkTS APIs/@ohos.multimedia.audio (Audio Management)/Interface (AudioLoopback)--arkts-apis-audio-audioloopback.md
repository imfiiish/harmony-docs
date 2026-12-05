---
title: "Interface (AudioLoopback)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioloopback
fileName: arkts-apis-audio-audioloopback
lang: en
section: "Guides and API references > API references > Media > Audio Kit > ArkTS APIs > @ohos.multimedia.audio (Audio Management)"
updated: "2026-12-02 11:54:31"
---
# Interface (AudioLoopback)

This interface provides APIs for audio monitoring.

Before calling any API in AudioLoopback, you must use [audio.createAudioLoopback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-f#audiocreateaudioloopback20) to create an AudioLoopback instance.

When audio loopback is enabled, the system creates a low-latency renderer and capturer to implement low-latency in-ear monitoring. The audio captured is routed back to the renderer through an internal path. The renderer follows the audio focus strategy for [STREAM_USAGE_MUSIC](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#streamusage), whereas the capturer follows the strategy for [SOURCE_TYPE_MIC](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#sourcetype8).

The input/output devices are automatically selected by the system. If the current input/output devices do not support low latency, audio loopback cannot be enabled. During operation, if the audio focus is preempted by another audio stream and the input/output devices are switched to devices that do not support low latency, the system automatically disables audio loopback.

- The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 20.

#### Modules to Import

```
import { audio } from '@kit.AudioKit';
```

#### getStatus20+

getStatus(): Promise<AudioLoopbackStatus>

Obtains the audio loopback status. This API uses a promise to return the result.

**System capability**: SystemCapability.Multimedia.Audio.Capturer

**Return value**

| Type | Description |
| --- | --- |
| Promise<[AudioLoopbackStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioloopbackstatus20)> | Promise used to return the audio loopback status. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

audioLoopback.getStatus().then((status: audio.AudioLoopbackStatus) => {
  console.info(`AudioLoopback: Status: ${status}`);
}).catch((err: BusinessError) => {
  console.error(`AudioLoopback: Status :ERROR: ${err}`);
})
```

#### setVolume20+

setVolume(volume: number): Promise<void>

Sets the volume for audio loopback. This API uses a promise to return the result.

**System capability**: SystemCapability.Multimedia.Audio.Capturer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| volume | number | Yes | Volume to set, which is in the range [0.0, 1.0]. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Audio Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-audio).

| ID | Error Message |
| --- | --- |
| 6800101 | Parameter verification failed. The value must range from 0.0 to 1.0. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

audioLoopback.setVolume(0.5).then(() => {
  console.info('setVolume Success!');
}).catch((err: BusinessError) => {
  console.error(`setVolume Fail: ${err}`);
});
```

#### getVolume

getVolume(): number

Obtains the audio loopback output volume.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Audio.Capturer

**Return value**

| Type | Description |
| --- | --- |
| number | Current audio loopback output volume, ranging from [0.0, 1.0]. |

**Example**

```
let volume = audioLoopback.getVolume();
console.info(`Current loopback volume is ${volume}.`);
```

#### on('statusChange')20+

on(type: 'statusChange', callback: Callback<AudioLoopbackStatus>): void

Subscribes to the audio loopback status change event, which is triggered when the status of the audio loopback is changed. This API uses an asynchronous callback to return the result.

**System capability**: SystemCapability.Multimedia.Audio.Capturer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The event **'statusChange'** is triggered when the status of the audio loopback is changed. |
| callback | Callback<[AudioLoopbackStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioloopbackstatus20)> | Yes | Callback used to return the audio loopback status. |

**Error codes**

For details about the error codes, see [Audio Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-audio).

| ID | Error Message |
| --- | --- |
| 6800101 | Parameter verification failed. |

**Example**

```
audioLoopback.on('statusChange', (status: audio.AudioLoopbackStatus) => {
  if (status == audio.AudioLoopbackStatus.UNAVAILABLE_DEVICE) {
    console.info('audio loopback status is: UNAVAILABLE_DEVICE');
  } else if (status == audio.AudioLoopbackStatus.UNAVAILABLE_SCENE) {
    console.info('audio loopback status is: UNAVAILABLE_SCENE');
  } else if (status == audio.AudioLoopbackStatus.AVAILABLE_IDLE) {
    console.info('audio loopback status is: AVAILABLE_IDLE');
  } else if (status == audio.AudioLoopbackStatus.AVAILABLE_RUNNING) {
    console.info('audio loopback status is: AVAILABLE_RUNNING');
  }
});
```

#### off('statusChange')20+

off(type: 'statusChange', callback?: Callback<AudioLoopbackStatus>): void

Unsubscribes from the audio loopback status change event.

**System capability**: SystemCapability.Multimedia.Audio.Capturer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event callback type. The supported event is 'statusChange'. |
| callback | Callback<[AudioLoopbackStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioloopbackstatus20)> | No | Callback used to return the audio loopback status. |

**Error codes**

For details about the error codes, see [Audio Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-audio).

| ID | Error Message |
| --- | --- |
| 6800101 | Parameter verification failed. |

**Example**

```
// Cancel all subscriptions to the event.
audioLoopback.off('statusChange');

// For the same event, if the callback parameter passed to the off API is the same as that passed to the on API, the off API cancels the subscription registered with the specified callback parameter.
let statusChangeCallback = (status: audio.AudioLoopbackStatus) => {
  if (status == audio.AudioLoopbackStatus.UNAVAILABLE_DEVICE) {
    console.info('audio loopback status is: UNAVAILABLE_DEVICE');
  } else if (status == audio.AudioLoopbackStatus.UNAVAILABLE_SCENE) {
    console.info('audio loopback status is: UNAVAILABLE_SCENE');
  } else if (status == audio.AudioLoopbackStatus.AVAILABLE_IDLE) {
    console.info('audio loopback status is: AVAILABLE_IDLE');
  } else if (status == audio.AudioLoopbackStatus.AVAILABLE_RUNNING) {
    console.info('audio loopback status is: AVAILABLE_RUNNING');
  }
};

audioLoopback.on('statusChange', statusChangeCallback);

audioLoopback.off('statusChange', statusChangeCallback);
```

#### getSupportedDevicePairs

getSupportedDevicePairs(): Array<AudioDevicePair>

Obtains the audio input/output device pairs that support loopback under the current device connection state.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Audio.Capturer

**Return value**

| Type | Description |
| --- | --- |
| Array<[AudioDevicePair](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#audiodevicepair)> | Array of audio input/output devices that support loopback. If no available input/output device pair exists, an empty array is returned. |

**Example**

```
let supportedPairs = audioLoopback.getSupportedDevicePairs();
if (supportedPairs.length === 0) {
  console.info('No supported loopback device pair found.');
}
```

#### getPreferredDevicePair

getPreferredDevicePair(): AudioDevicePair | null

Obtains the system-recommended audio input/output device pair for loopback under the current device connection state.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Audio.Capturer

**Return value**

| Type | Description |
| --- | --- |
| [AudioDevicePair](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#audiodevicepair) \| null | System-recommended audio input/output device pair. If no available input/output device pair exists, null is returned. |

**Example**

```
let preferredPair = audioLoopback.getPreferredDevicePair();
if (preferredPair === null) {
  console.info('No preferred loopback device pair found.');
}
```

#### enable20+

enable(enable: boolean): Promise<boolean>

Enables or disables audio loopback. This API uses a promise to return the result.

**System capability**: SystemCapability.Multimedia.Audio.Capturer

**Required permissions**: ohos.permission.MICROPHONE

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| enable | boolean | Mandatory | Whether to enable the audio loopback device. The value **true** indicates yes, and **false** indicates no. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result, indicating whether the API call is successful. **true** is successful, **false** otherwise. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Audio Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-audio).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 6800101 | Parameter verification failed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

audioLoopback.enable(true).then((isSuccess) => {
  if (isSuccess) {
    console.info('audio loopback enable success');
  } else {
    console.info('audio loopback enable fail');
  }
}).catch((err: BusinessError) => {
  console.error(`ERROR: ${err}`);
});
```

#### setReverbPreset21+

setReverbPreset(preset: AudioLoopbackReverbPreset): boolean

Sets the reverb mode for audio loopback.

**System capability**: SystemCapability.Multimedia.Audio.Capturer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| preset | [AudioLoopbackReverbPreset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioloopbackreverbpreset21) | Yes | Reverb mode. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Setting result. **true** if successful, **false** otherwise. |

**Error codes**

For details about the error codes, see [Audio Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-audio).

| ID | Error Message |
| --- | --- |
| 6800101 | Parameter verification failed. |

**Example**

```
  audioLoopback.setReverbPreset(audio.AudioLoopbackReverbPreset.THEATER);
```

#### getReverbPreset21+

getReverbPreset(): AudioLoopbackReverbPreset

Obtains the reverb mode of audio loopback.

**System capability**: SystemCapability.Multimedia.Audio.Capturer

**Return value**

| Type | Description |
| --- | --- |
| [AudioLoopbackReverbPreset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioloopbackreverbpreset21) | Reverb mode. If no reverb mode has been set, the default reverb mode is **THEATER**. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
try {
  let reverbPreset = audioLoopback.getReverbPreset();
} catch (err) {
  console.error(`getReverbPreset:ERROR: ${err}`);
}
```

#### setEqualizerPreset21+

setEqualizerPreset(preset: AudioLoopbackEqualizerPreset): boolean

Sets the equalizer type for audio loopback.

**System capability**: SystemCapability.Multimedia.Audio.Capturer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| preset | [AudioLoopbackEqualizerPreset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioloopbackequalizerpreset21) | Yes | Equalizer type. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Setting result. **true** if successful, **false** otherwise. |

**Error codes**

For details about the error codes, see [Audio Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-audio).

| ID | Error Message |
| --- | --- |
| 6800101 | Parameter verification failed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
try {
  audioLoopback.setEqualizerPreset(audio.AudioLoopbackEqualizerPreset.FULL);
} catch (err) {
  console.error(`setEqualizerPreset :ERROR: ${err}`);
}
```

#### getEqualizerPreset21+

getEqualizerPreset(): AudioLoopbackEqualizerPreset

Obtains the equalizer type of audio loopback.

**System capability**: SystemCapability.Multimedia.Audio.Capturer

**Return value**

| Type | Description |
| --- | --- |
| [AudioLoopbackEqualizerPreset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioloopbackequalizerpreset21) | Equalizer type. If no equalizer type has been set, the default equalizer type is **FULL**. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
try {
  let equalizerPreset = audioLoopback.getEqualizerPreset();
} catch (err) {
  console.error(`getEqualizerPreset:ERROR: ${err}`);
}
```
