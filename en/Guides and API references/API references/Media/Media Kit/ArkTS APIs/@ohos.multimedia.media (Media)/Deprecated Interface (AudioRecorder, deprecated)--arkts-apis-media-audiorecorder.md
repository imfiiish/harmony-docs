---
title: "Deprecated Interface (AudioRecorder, deprecated)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-audiorecorder
fileName: arkts-apis-media-audiorecorder
lang: en
section: "Guides and API references > API references > Media > Media Kit > ArkTS APIs > @ohos.multimedia.media (Media)"
updated: "2026-12-02 11:54:33"
---
# Deprecated Interface (AudioRecorder, deprecated)

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [AVRecorder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder) instead.

**AudioRecorder** is a class for audio recording management. It provides APIs to record audio. It supports operations such as preparing, starting, pausing, resuming, stopping, releasing, and resetting audio recording. The APIs of this class are applicable to scenarios where audio needs to be recorded, such as voice notes, call recording, and music recording. Before calling any API in **AudioRecorder**, you must use [createAudioRecorder()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-f#mediacreateaudiorecorderdeprecated) to create an **AudioRecorder** instance.

#### Modules to Import

```
import { media } from '@kit.MediaKit';
```

#### prepare(deprecated)

prepare(config: AudioRecorderConfig): void

Prepares for recording. This method can be used to initialize recording resources (including the encoder, sampling rate, and number of audio channels) based on the input configuration parameters.

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [AVRecorder.prepare](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#prepare9) instead.

**Required permissions:** ohos.permission.MICROPHONE

**System capability**: SystemCapability.Multimedia.Media.AudioRecorder

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| config | [AudioRecorderConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#audiorecorderconfigdeprecated) | Yes | Audio recording parameters, including the audio output URI, encoding format, sample rate, audio channel count, and output format. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 201 | permission denied. Applicable versions: 12+ |

**Example**

```
let audioRecorderConfig: media.AudioRecorderConfig = {
  audioEncoder : media.AudioEncoder.AAC_LC,
  audioEncodeBitRate : 64000,
  audioSampleRate : 44100,
  numberOfChannels : 2,
  format : media.AudioOutputFormat.AAC_ADTS,
  uri : 'fd://1', // The file descriptor is obtained through fs.open(). The file must be created by the caller and granted with proper permissions.
  location : { latitude : 30, longitude : 130},
};
audioRecorder.on('prepare', () => {    // Set the 'prepare' event callback.
  console.info('prepare called');
});
audioRecorder.prepare(audioRecorderConfig);
```

#### start(deprecated)

start(): void

Starts recording. This API can be called only after the **prepare()** API is called.

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [AVRecorder.start](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#start9) instead.

**System capability**: SystemCapability.Multimedia.Media.AudioRecorder

**Example**

```
audioRecorder.on('start', () => {    // Set the 'start' event callback.
  console.info('audio recorder start called');
});
audioRecorder.start();
```

#### pause(deprecated)

pause():void

Pauses recording. This API can be called only after the **start()** API is called.

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [AVRecorder.pause](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#pause9) instead.

**System capability**: SystemCapability.Multimedia.Media.AudioRecorder

**Example**

```
audioRecorder.on('pause', () => {    // Set the 'pause' event callback.
  console.info('audio recorder pause called');
});
audioRecorder.pause();
```

#### resume(deprecated)

resume():void

Resumes recording. This API can be called only after the **pause()** API is called.

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [AVRecorder.resume](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#resume9) instead.

**System capability**: SystemCapability.Multimedia.Media.AudioRecorder

**Example**

```
audioRecorder.on('resume', () => {    // Set the 'resume' event callback.
  console.info('audio recorder resume called');
});
audioRecorder.resume();
```

#### stop(deprecated)

stop(): void

Stops recording and saves the recorded audio data to a file. This API can be called only after the **start()** API is called.

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [AVRecorder.stop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#stop9) instead.

**System capability**: SystemCapability.Multimedia.Media.AudioRecorder

**Example**

```
audioRecorder.on('stop', () => {    // Set the 'stop' event callback.
  console.info('audio recorder stop called');
});
audioRecorder.stop();
```

#### release(deprecated)

release(): void

Releases recording resources. After the resources are released, other recording methods cannot be called.

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [AVRecorder.release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#release9) instead.

**System capability**: SystemCapability.Multimedia.Media.AudioRecorder

**Example**

```
audioRecorder.on('release', () => {    // Set the 'release' event callback.
  console.info('audio recorder release called');
});
audioRecorder.release();
audioRecorder = undefined;
```

#### reset(deprecated)

reset(): void

Resets recording.

Before resetting audio recording, you must call **stop()** to stop recording. After audio recording is reset, you must call **prepare()** to set the recording configurations for another recording.

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [AVRecorder.reset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#reset9) instead.

**System capability**: SystemCapability.Multimedia.Media.AudioRecorder

**Example**

```
audioRecorder.on('reset', () => {    // Set the 'reset' event callback.
  console.info('audio recorder reset called');
});
audioRecorder.reset();
```

#### on('prepare' | 'start' | 'pause' | 'resume' | 'stop' | 'release' | 'reset')(deprecated)

on(type: 'prepare' | 'start' | 'pause' | 'resume' | 'stop' | 'release' | 'reset', callback: () => void): void

Subscribes to the audio recording events.

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [AVRecorder.on('stateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#onstatechange9) instead.

**System capability**: SystemCapability.Multimedia.Media.AudioRecorder

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The following events are supported: 'prepare', 'start', 'pause', 'resume', 'stop', 'release', and 'reset'. - 'prepare': triggered when the **prepare()** API is called and the audio recording parameters are set. - 'start': triggered when the **start()** API is called and audio recording starts. - 'pause': triggered when the **pause()** API is called and audio recording is paused. - 'resume': triggered when the **resume()** API is called and audio recording is resumed. - 'stop': triggered when the **stop()** API is called and audio recording stops. - 'release': triggered when the **release()** API is called and the recording resources are released. - 'reset': triggered when the **reset()** API is called and audio recording is reset. |
| callback | ()=>void | Yes | Callback invoked when the event is triggered. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

let audioRecorder: media.AudioRecorder = media.createAudioRecorder(); // Create an AudioRecorder instance.
let audioRecorderConfig: media.AudioRecorderConfig = {
  audioEncoder : media.AudioEncoder.AAC_LC,
  audioEncodeBitRate : 64000,
  audioSampleRate : 44100,
  numberOfChannels : 2,
  format : media.AudioOutputFormat.AAC_ADTS,
  uri : 'fd://xx',  // The file descriptor is obtained through fs.open(). The file must be created by the caller and granted with proper permissions.
  location : { latitude : 30, longitude : 130}
};
audioRecorder.on('error', (error: BusinessError) => {  // Set the 'error' event callback.
  console.error(`audio error called, error code: ${error.code}, message: ${error.message}`);
});
audioRecorder.on('prepare', () => {  // Set the 'prepare' event callback.
  console.info('prepare called');
  audioRecorder.start();  // // Start recording and trigger the 'start' event callback.
});
audioRecorder.on('start', () => {  // Set the 'start' event callback.
  console.info('audio recorder start called');
});
audioRecorder.on('pause', () => {  // Set the 'pause' event callback.
  console.info('audio recorder pause called');
});
audioRecorder.on('resume', () => {  // Set the 'resume' event callback.
  console.info('audio recorder resume called');
});
audioRecorder.on('stop', () => {  // Set the 'stop' event callback.
  console.info('audio recorder stop called');
});
audioRecorder.on('release', () => {  // Set the 'release' event callback.
  console.info('audio recorder release called');
});
audioRecorder.on('reset', () => {  // Set the 'reset' event callback.
  console.info('audio recorder reset called');
});
audioRecorder.prepare(audioRecorderConfig)  // Set recording parameters and trigger the 'prepare' event callback.
```

#### on('error')(deprecated)

on(type: 'error', callback: ErrorCallback): void

Subscribes to the audio recording error event. After an error event is received, you must handle the error, release resources, and exit the current recording.

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [AVRecorder.on('error')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#onerror9) instead.

**System capability**: SystemCapability.Multimedia.Media.AudioRecorder

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'error'** in this case. This event is triggered when an error occurs during audio recording. |
| callback | [ErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#errorcallback) | Yes | Callback invoked when the event is triggered. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

let audioRecorderConfig: media.AudioRecorderConfig = {
  audioEncoder : media.AudioEncoder.AAC_LC,
  audioEncodeBitRate : 22050,
  audioSampleRate : 22050,
  numberOfChannels : 2,
  format : media.AudioOutputFormat.AAC_ADTS,
  uri : 'fd://xx',  // The file descriptor is obtained through fs.open(). The file must be created by the caller and granted with proper permissions.
  location : { latitude : 30, longitude : 130}
};
audioRecorder.on('error', (error: BusinessError) => {  // Set the 'error' event callback.
  console.error(`audio error called, error code: ${error.code}, message: ${error.message}`);
});
audioRecorder.prepare(audioRecorderConfig);  // Set an invalid parameter in prepare and trigger the 'error' event callback.
```
