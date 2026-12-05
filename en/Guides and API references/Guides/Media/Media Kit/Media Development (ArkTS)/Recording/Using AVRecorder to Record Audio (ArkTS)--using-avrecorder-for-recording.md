---
title: "Using AVRecorder to Record Audio (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-avrecorder-for-recording
fileName: using-avrecorder-for-recording
lang: en
section: "Guides and API references > Guides > Media > Media Kit > Media Development (ArkTS) > Recording"
updated: "2026-12-02 11:47:55"
---
# Using AVRecorder to Record Audio (ArkTS)

In this topic, you will learn how to use [AVRecorder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/media-kit-intro#avrecorder) to develop audio recording functionalities including starting, pausing, resuming, and stopping recording.

During application development, you can use the **state** property of AVRecorder to obtain its current state or use [on('stateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#onstatechange9) to listen for state change events. During development, you must strictly comply with the state machine requirements. For example, you can call the [pause](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#pause9-1) API only in the **started** state and call the [resume](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#resume9-1) API only in the **paused** state.

**Figure 1** Recording state transition

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/_ZdeMKsqR8CjYIt2jh-utQ/en-us_image_0000002800110080.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=800C6F6AFD65DC2DE73C737C6C1B352E4D8B483AA6A3E71CD539B11409E33A5D)

For details about the states, see [AVRecorderState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#avrecorderstate9).

#### Requesting Permissions

Before your development, request the following permissions for your application.

- To use the microphone, request the ohos.permission.MICROPHONE permission. For details about how to request user authorization, see [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization).
- To read and save audio files, preferentially use [AudioViewPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-picker#audioviewpicker).

To clone, back up, or synchronize audio files in users' public directory, request the ohos.permission.READ_AUDIO and ohos.permission.WRITE_AUDIO permissions for reading and writing audio files. For details, see [Requesting Restricted Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions-in-acl), which can be used only after being approved by AppGallery Connect (AGC). To prevent the application release request from being rejected, you are advised to use alternative solutions such as Pickers and components preferentially. Restricted permissions are granted only when the [related conditions are met](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions#ohospermissionread_audio)..

#### Precautions for Developing Audio Recording Applications

- If continuous recording or background recording is required, the application must request a continuous task to prevent it from being suspended. For details, see [Continuous Task](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/continuous-task).
- The application must start recording when it runs in the foreground. It can switch to the background after the recording is started. Recording cannot be started in the background.
- When recording audio, the app must use an appropriate recording stream type. For details, refer to [Choosing the Right Recording Stream Type](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-right-sourcetype-for-recording).
- To switch the input device route when recording audio, see [Switching Audio Input Devices](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-input-device-switcher).

#### How to Develop

For details about the APIs, see [AVRecorder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder).

1. Create an AVRecorder instance. The AVRecorder is in the **idle** state.
  Perform the subsequent operations after the AVRecorder completes value assignment.
  ```
  this.avRecorder = await media.createAVRecorder();
  ```
2. Set the events to listen for.
  | Event Type | Description |
  | --- | --- |
  | stateChange | Mandatory; used to listen for changes of the **state** property of the AVRecorder. |
  | error | Mandatory; used to listen for AVRecorder errors. |
  ```
  this.avRecorder?.on('stateChange', (state: media.AVRecorderState, reason: media.StateChangeReason) => {
    console.info(`AVRecorder state is changed to ${state}, reason: ${reason}`);
    // You can add the action to be performed after the state is switched.
    onStateChanged(state, reason);
  });
  this.avRecorder?.on('error', (error: BusinessError) => {
    console.error(`Error occurred in avRecorder, error code: ${error.code}, message: ${error.message}`);
  });
  ```
3. Set audio recording parameters and call [prepare](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#prepare9-1) to enter the **prepared** state.
  Observe the following when configuring parameters:
  - Before configuring parameters, ensure that the required permissions have been requested. For details, see [Requesting Permissions](#requesting-permissions).
  - In the config parameter of the prepare API, set only audio-related configuration parameters, as shown in the sample code.
    If you only need to record audio, do not set video-related configuration parameters. If you need to record video, refer to [Using AVRecorder to Record Videos (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-recording). Setting video-related parameters directly will cause errors in subsequent steps.
  - Use the supported [recording specifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/media-kit-intro#supported-formats). For details about specific recording parameter configuration, see [AVRecorderProfile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#avrecorderprofile9).
  - The output URL for recording (that is, url in avRecorderConfig in the sample) must be in the format of fd://xx (fd number). You need to use basic file operation APIs ([ohos.file.fs of Core File Kit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs)) to implement app file access. For details about how to obtain the URL, see [Accessing Application Files (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-file-access).
  - For the audio codec format (audioCodec) and container format (fileFormat) configured in the sample, see [AVRecorderProfile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#avrecorderprofile9).
  ```
  public async prepareAudioRecorder(context: common.Context): Promise<void> {
    let path: string = context.filesDir + '/audio_example.m4a';
    let file: fileIo.File = await fileIo.open(path, fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE);
    this.fileFd = file.fd;
  
    let avRecorderConfig: media.AVRecorderConfig = {
      audioSourceType: media.AudioSourceType.AUDIO_SOURCE_TYPE_MIC, // Audio source type.
      profile: {
        audioBitrate: 112000, // Audio bitrate.
        audioChannels: 2, // Audio channel count.
        audioCodec: media.CodecMimeType.AUDIO_AAC, // Audio encoding format.
        audioSampleRate: this.audioSampleRate, // Audio sample rate.
        fileFormat: media.ContainerFormatType.CFT_MPEG_4A // Container format.
      } as media.AVRecorderProfile,
      url: 'fd://' + file.fd.toString()
    };
  
    try {
      if (this.avRecorder?.state === 'idle' || this.avRecorder?.state === 'stopped') {
        await this.avRecorder?.prepare(avRecorderConfig);
      }
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to prepare avRecorder, error code: ${err.code}, message: ${err.message}`);
      await this.closeFd();
    }
  }
  ```
4. Call [start](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#start9-1) to start recording and enter the **started** state.
  ```
  await this.avRecorder?.start();
  ```
5. Call [pause](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#pause9-1) to pause recording and enter the **paused** state.
  ```
  await this.avRecorder?.pause();
  ```
6. Call [resume](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#resume9-1) to resume recording and enter the **started** state again.
  ```
  await this.avRecorder?.resume();
  ```
7. Call [stop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#stop9-1) to stop recording and enter the **stopped** state.
  ```
  await this.avRecorder?.stop();
  await this.closeFd();
  ```
8. Call [reset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#reset9-1) to reset resources. The AVRecorder enters the **idle** state and recording parameters can be configured again.
  ```
  await this.avRecorder?.reset();
  ```
9. Call [release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#release9-1) to release the instance, enter the **released** state, and exit recording.
  ```
  await this.avRecorder?.release();
  ```

#### Complete Sample Code

Refer to the sample code below to complete the process of starting, pausing, resuming, and stopping recording.

Before using the sample code, you need to apply for the ohos.permission.MICROPHONE microphone permission. For details about how to request user authorization, see [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization).

```
import { BusinessError } from '@kit.BasicServicesKit';
import { media } from '@kit.MediaKit';
import { fileIo } from '@kit.CoreFileKit';
import { common } from '@kit.AbilityKit';
import { Resolution } from './CommonTypes';

export default class AVRecorderService {
  private avRecorder: media.AVRecorder | undefined = undefined;
  private fileFd: number | undefined = undefined;

  private audioSampleRate: number = 48000;
  private videoSourceType: media.VideoSourceType = media.VideoSourceType.VIDEO_SOURCE_TYPE_SURFACE_YUV;
  private videoResolution: Resolution = { frameWidth: 1920, frameHeight: 1080 } as Resolution;

  public async createRecorder(): Promise<void> {
    await this.releaseRecorder();
    try {
      this.avRecorder = await media.createAVRecorder();
    } catch (err) {
      let error: BusinessError = err as BusinessError;
      console.error(`Failed to create avRecorder, error code: ${error.code}, message: ${error.message}`);
    }
  }
  
  public setCallback(onStateChanged: media.OnAVRecorderStateChangeHandler): void {
    if (this.avRecorder) {
      console.info('setCallback');
    }
    this.avRecorder?.on('stateChange', (state: media.AVRecorderState, reason: media.StateChangeReason) => {
      console.info(`AVRecorder state is changed to ${state}, reason: ${reason}`);
      // Users can add actions to be performed after the state switch here.
      onStateChanged(state, reason);
    });
    this.avRecorder?.on('error', (error: BusinessError) => {
      console.error(`Error occurred in avRecorder, error code: ${error.code}, message: ${error.message}`);
    });
  }

  // ...

  public async prepareAudioRecorder(context: common.Context): Promise<void> {
    let path: string = context.filesDir + '/audio_example.m4a';
    let file: fileIo.File = await fileIo.open(path, fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE);
    this.fileFd = file.fd;

    let avRecorderConfig: media.AVRecorderConfig = {
      audioSourceType: media.AudioSourceType.AUDIO_SOURCE_TYPE_MIC, // Audio source type.
      profile: {
        audioBitrate: 112000, // Audio bitrate.
        audioChannels: 2, // Number of audio channels.
        audioCodec: media.CodecMimeType.AUDIO_AAC, // Audio encoding format.
        audioSampleRate: this.audioSampleRate, // Audio sample rate.
        fileFormat: media.ContainerFormatType.CFT_MPEG_4A // Container format.
      } as media.AVRecorderProfile,
      url: 'fd://' + file.fd.toString()
    };
  
    try {
      if (this.avRecorder?.state === 'idle' || this.avRecorder?.state === 'stopped') {
        await this.avRecorder?.prepare(avRecorderConfig);
      }
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to prepare avRecorder, error code: ${err.code}, message: ${err.message}`);
      await this.closeFd();
    }
  }

  // ...

  public async startRecorder(): Promise<void> {
    try {
      if (this.avRecorder?.state === 'prepared') {
        await this.avRecorder?.start();
      }
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to start avRecorder, error code: ${err.code}, message: ${err.message}`);
    }
  }

  public async pauseRecorder(): Promise<void> {
    try {
      if (this.avRecorder?.state === 'started') {
        await this.avRecorder?.pause();
      }
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to pause avRecorder, error code: ${err.code}, message: ${err.message}`);
    }
  }

  public async resumeRecorder(): Promise<void> {
    try {
      if (this.avRecorder?.state === 'paused') {
        await this.avRecorder?.resume();
      }
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to resume avRecorder, error code: ${err.code}, message: ${err.message}`);
    }
  }

  public async stopRecorder(): Promise<void> {
    try {
      if (this.avRecorder?.state === 'started' || this.avRecorder?.state === 'paused') {
        await this.avRecorder?.stop();
        await this.closeFd();
      }
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to stop avRecorder, error code: ${err.code}, message: ${err.message}`);
      await this.closeFd();
    }
  }
  
  public async resetRecorder(): Promise<void> {
    try {
      await this.avRecorder?.reset();
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to reset avRecorder, error code: ${err.code}, message: ${err.message}`);
    }
  }

  public async releaseRecorder(): Promise<void> {
    try {
      this.avRecorder?.off('stateChange');
      this.avRecorder?.off('error');
      await this.avRecorder?.release();
      this.avRecorder = undefined;
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to release avRecorder, error code: ${err.code}, message: ${err.message}`);
    }
  }

  public async closeFd(): Promise<void> {
    try {
      if (this.fileFd) {
        await fileIo.close(this.fileFd!);
        this.fileFd = undefined;
      }
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to close fd, error code: ${err.code}, message: ${err.message}`);
    }
  }
}
```
