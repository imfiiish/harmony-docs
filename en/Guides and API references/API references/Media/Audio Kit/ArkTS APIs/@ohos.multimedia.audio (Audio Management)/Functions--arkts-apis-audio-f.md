---
title: "Functions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-f
fileName: arkts-apis-audio-f
lang: en
section: "Guides and API references > API references > Media > Audio Kit > ArkTS APIs > @ohos.multimedia.audio (Audio Management)"
updated: "2026-12-02 11:54:00"
---
# Functions

The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { audio } from '@kit.AudioKit';
```

#### audio.getAudioManager

getAudioManager(): AudioManager

Obtains an AudioManager instance.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.Multimedia.Audio.Core

**Return value**

| Type | Description |
| --- | --- |
| [AudioManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiomanager) | AudioManager instance. |

**Example**

```
import { audio } from '@kit.AudioKit';

let audioManager = audio.getAudioManager();
```

#### audio.createAudioRenderer8+

createAudioRenderer(options: AudioRendererOptions, callback: AsyncCallback<AudioRenderer>): void

Creates an audio renderer. This API uses an asynchronous callback to return the result.

**System capability**: SystemCapability.Multimedia.Audio.Renderer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [AudioRendererOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#audiorendereroptions8) | Yes | Renderer configurations. |
| callback | AsyncCallback<[AudioRenderer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer)> | Yes | Callback used to return the result. If the audio renderer is created successfully, **err** is **undefined** and **data** is the AudioRenderer instance created; otherwise, **err** is an error object. |

**Example**

```
import { audio } from '@kit.AudioKit';

let audioStreamInfo: audio.AudioStreamInfo = {
  samplingRate: audio.AudioSamplingRate.SAMPLE_RATE_48000, // Sampling rate.
  channels: audio.AudioChannel.CHANNEL_2, // Channel.
  sampleFormat: audio.AudioSampleFormat.SAMPLE_FORMAT_S16LE, // Sampling format.
  encodingType: audio.AudioEncodingType.ENCODING_TYPE_RAW // Encoding format.
};

let audioRendererInfo: audio.AudioRendererInfo = {
  usage: audio.StreamUsage.STREAM_USAGE_MUSIC, // Audio stream usage type: music. Set this parameter based on the service scenario.
  rendererFlags: 0 // AudioRenderer flag.
};

let audioRendererOptions: audio.AudioRendererOptions = {
  streamInfo: audioStreamInfo,
  rendererInfo: audioRendererInfo
};

let audioRenderer: audio.AudioRenderer;

audio.createAudioRenderer(audioRendererOptions,(err, data) => {
  if (err) {
    console.error(`AudioRenderer Created: Error: ${err}`);
  } else {
    console.info('AudioRenderer Created: SUCCESS');
    audioRenderer = data;
  }
});
```

#### audio.createAudioRenderer8+

createAudioRenderer(options: AudioRendererOptions): Promise<AudioRenderer>

Creates an audio renderer. This API uses a promise to return the result.

**System capability**: SystemCapability.Multimedia.Audio.Renderer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [AudioRendererOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#audiorendereroptions8) | Yes | Renderer configurations. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[AudioRenderer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer)> | Promise used to return the AudioRenderer instance. |

**Example**

```
import { audio } from '@kit.AudioKit';
import { BusinessError } from '@kit.BasicServicesKit';

let audioStreamInfo: audio.AudioStreamInfo = {
  samplingRate: audio.AudioSamplingRate.SAMPLE_RATE_48000, // Sampling rate.
  channels: audio.AudioChannel.CHANNEL_2, // Channel.
  sampleFormat: audio.AudioSampleFormat.SAMPLE_FORMAT_S16LE, // Sampling format.
  encodingType: audio.AudioEncodingType.ENCODING_TYPE_RAW // Encoding format.
};

let audioRendererInfo: audio.AudioRendererInfo = {
  usage: audio.StreamUsage.STREAM_USAGE_MUSIC, // Audio stream usage type: music. Set this parameter based on the service scenario.
  rendererFlags: 0 // AudioRenderer flag.
};

let audioRendererOptions: audio.AudioRendererOptions = {
  streamInfo: audioStreamInfo,
  rendererInfo: audioRendererInfo
};

let audioRenderer: audio.AudioRenderer;

audio.createAudioRenderer(audioRendererOptions).then((data) => {
  audioRenderer = data;
  console.info('AudioFrameworkRenderLog: AudioRenderer Created : SUCCESS');
}).catch((err: BusinessError) => {
  console.error(`AudioFrameworkRenderLog: AudioRenderer Created : ERROR : ${err}`);
});
```

#### audio.createAudioCapturer8+

createAudioCapturer(options: AudioCapturerOptions, callback: AsyncCallback<AudioCapturer>): void

Creates an audio capturer. This API uses an asynchronous callback to return the result.

**System capability**: SystemCapability.Multimedia.Audio.Capturer

**Required permissions**: ohos.permission.MICROPHONE

This permission is required when [SourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#sourcetype8) is set to **SOURCE_TYPE_MIC**, **SOURCE_TYPE_VOICE_RECOGNITION**, **SOURCE_TYPE_VOICE_COMMUNICATION**, **SOURCE_TYPE_VOICE_MESSAGE**, or **SOURCE_TYPE_CAMCORDER**.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [AudioCapturerOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#audiocaptureroptions8) | Yes | Capturer configurations. |
| callback | AsyncCallback<[AudioCapturer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiocapturer)> | Yes | Callback used to return the result. If the audio capturer is created successfully, **err** is **undefined** and data is the **AudioCapturer** object. Otherwise, **err** is an error object. If the operation fails, an error object with one of the following error codes is returned: Error code 6800301: indicates a parameter verification exception, permission verification exception, or system processing exception. For details, see system logs. Error code 6800101: indicates that a mandatory parameter is null or the parameter type is incorrect. |

**Example**

```
import { audio } from '@kit.AudioKit';

let audioStreamInfo: audio.AudioStreamInfo = {
  samplingRate: audio.AudioSamplingRate.SAMPLE_RATE_48000, // Sampling rate.
  channels: audio.AudioChannel.CHANNEL_2, // Channel.
  sampleFormat: audio.AudioSampleFormat.SAMPLE_FORMAT_S16LE, // Sampling format.
  encodingType: audio.AudioEncodingType.ENCODING_TYPE_RAW // Encoding format.
};

let audioCapturerInfo: audio.AudioCapturerInfo = {
  source: audio.SourceType.SOURCE_TYPE_MIC, // Audio source type: microphone. Set this parameter based on the service scenario.
  capturerFlags: 0 // AudioCapturer flag.
};

let audioCapturerOptions: audio.AudioCapturerOptions = {
  streamInfo: audioStreamInfo,
  capturerInfo: audioCapturerInfo
};

let audioCapturer: audio.AudioCapturer;

audio.createAudioCapturer(audioCapturerOptions, (err, data) => {
  if (err) {
    console.error(`AudioCapturer Created : Error: ${err}`);
  } else {
    console.info('AudioCapturer Created : SUCCESS');
    audioCapturer = data;
  }
});
```

#### audio.createAudioCapturer8+

createAudioCapturer(options: AudioCapturerOptions): Promise<AudioCapturer>

Creates an audio capturer. This API uses a promise to return the result.

**System capability**: SystemCapability.Multimedia.Audio.Capturer

**Required permissions**: ohos.permission.MICROPHONE

This permission is required when [SourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#sourcetype8) is set to **SOURCE_TYPE_MIC**, **SOURCE_TYPE_VOICE_RECOGNITION**, **SOURCE_TYPE_VOICE_COMMUNICATION**, **SOURCE_TYPE_VOICE_MESSAGE**, or **SOURCE_TYPE_CAMCORDER**.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [AudioCapturerOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#audiocaptureroptions8) | Yes | Capturer configurations. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[AudioCapturer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiocapturer)> | Promise used to return the result. If the operation is successful, an **AudioCapturer** instance is returned; otherwise, an error object with either of the following error codes is returned: Error code 6800301: indicates a parameter verification exception, permission verification exception, or system processing exception. For details, see system logs. Error code 6800101: indicates that a mandatory parameter is null or the parameter type is incorrect. |

**Example**

```
import { audio } from '@kit.AudioKit';
import { BusinessError } from '@kit.BasicServicesKit';

let audioStreamInfo: audio.AudioStreamInfo = {
  samplingRate: audio.AudioSamplingRate.SAMPLE_RATE_48000, // Sampling rate.
  channels: audio.AudioChannel.CHANNEL_2, // Channel.
  sampleFormat: audio.AudioSampleFormat.SAMPLE_FORMAT_S16LE, // Sampling format.
  encodingType: audio.AudioEncodingType.ENCODING_TYPE_RAW // Encoding format.
};

let audioCapturerInfo: audio.AudioCapturerInfo = {
  source: audio.SourceType.SOURCE_TYPE_MIC, // Audio source type: microphone. Set this parameter based on the service scenario.
  capturerFlags: 0 // AudioCapturer flag.
};

let audioCapturerOptions:audio.AudioCapturerOptions = {
  streamInfo: audioStreamInfo,
  capturerInfo: audioCapturerInfo
};

let audioCapturer: audio.AudioCapturer;

audio.createAudioCapturer(audioCapturerOptions).then((data) => {
  audioCapturer = data;
  console.info('AudioCapturer Created : SUCCESS');
}).catch((err: BusinessError) => {
  console.error(`AudioCapturer Created : ERROR : ${err}`);
});
```

#### audio.createAudioLoopback20+

createAudioLoopback(mode: AudioLoopbackMode): Promise<AudioLoopback>

Creates an AudioLoopback instance. This API uses a promise to return the result.

Before using **createAudioLoopback**, call [isAudioLoopbackSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiostreammanager#isaudioloopbacksupported20) to check whether the system supports the audio loopback mode.

**System capability**: SystemCapability.Multimedia.Audio.Capturer

**Required permissions**: ohos.permission.MICROPHONE

- In API versions 20 to 24, you need to request the required permissions to use this API.
- Since API version 26.0.0, this API can be used directly without requesting permissions.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| mode | [AudioLoopbackMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioloopbackmode20) | Yes | Audio loopback mode. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[AudioLoopback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioloopback)> | Promise used to return the result. If the operation is successful, an AudioLoopback instance is returned; otherwise, an error object is returned. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Audio Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-audio).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. Applicable versions: 20–24 |
| 801 | Unsupported API. Applicable versions: 20–24 |
| 6800101 | Parameter verification failed. |
| 6800104 | Loopback mode is unsupported. |

**Example**

```
import { audio } from '@kit.AudioKit';
import { BusinessError } from '@kit.BasicServicesKit';

let audioLoopback: audio.AudioLoopback;

audio.createAudioLoopback(audio.AudioLoopbackMode.HARDWARE).then((data) => {
  audioLoopback = data;
  console.info('AudioLoopback Created : SUCCESS');
}).catch((err: BusinessError) => {
  console.error(`AudioLoopback Created : ERROR : ${err}`);
});
```
