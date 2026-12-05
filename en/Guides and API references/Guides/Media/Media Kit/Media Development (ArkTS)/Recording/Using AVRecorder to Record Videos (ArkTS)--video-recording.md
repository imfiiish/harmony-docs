---
title: "Using AVRecorder to Record Videos (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-recording
fileName: video-recording
lang: en
section: "Guides and API references > Guides > Media > Media Kit > Media Development (ArkTS) > Recording"
updated: "2026-12-02 11:48:01"
---
# Using AVRecorder to Record Videos (ArkTS)

You can use the [AVRecorder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/media-kit-intro#avrecorder) to develop the video recording service. The AVRecorder supports audio capture, audio encoding, video encoding, audio encapsulation, and video encapsulation. It is applicable to simple video recording scenarios and can be used to generate local video files directly.

In this topic, you will learn how to use the AVRecorder to complete the process of starting, pausing, resuming, and stopping video recording.

During application development, you can use the **state** property of AVRecorder to obtain its current state or use [on('stateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#onstatechange9) to listen for state change events. During development, you must strictly comply with the state machine requirements. For example, you can call the [pause](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#pause9-1) API only in the **started** state and call the [resume](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#resume9-1) API only in the **paused** state.

**Figure 1** Recording state transition

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/96af9HatQrKiBQ6Y9zX5iA/en-us_image_0000002828549975.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8E052C56728D3633BCCF78C4515F2D2DC10259859E68982183F8B294DC5649D)

For details about the states, see [AVRecorderState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#avrecorderstate9).

#### Requesting Permissions

Before your development, configure the following permissions for your application.

- To use the microphone, request the ohos.permission.MICROPHONE permission. For details about how to request user authorization, see [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization).
- To use the camera for photo capture, request the ohos.permission.CAMERA permission. For details about how to request user authorization, see [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization).
- To read images or videos from Gallery, preferentially use the media library [Picker for access](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-photoviewpicker).
- To save images or videos to Gallery, preferentially use the [security component for storage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-savebutton).

Only when an app needs to clone, back up, or sync image and video files in the user's public directory can it apply for the ohos.permission.READ_IMAGEVIDEO and ohos.permission.WRITE_IMAGEVIDEO permissions to read and write image and video files. For details about how to request permissions, see [Requesting Restricted Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions-in-acl), which can be used only after being approved by AppGallery Connect (AGC). To prevent the application release request from being rejected, you are advised to use alternative solutions such as Pickers and components preferentially. Restricted permissions are granted only when the [related conditions are met](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions#ohospermissionread_imagevideo)..

#### How to Develop

The AVRecorder only processes video data. To complete video recording, it must work with the video data collection module, which transfers the captured video data to the AVRecorder for data processing through the surface. Currently, the mainstream data collection module is the camera module. For details about the implementation, see [Video Recording](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-recording).

For details about how to create and save a file, see [Accessing Application Files](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-file-access). By default, files are saved in the sandbox path of the application. To save them to Gallery, use the [security components](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-savebutton).

For details about the APIs, see [AVRecorder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder).

1. Create an AVRecorder instance. The AVRecorder is in the **idle** state.
  ```
  this.avRecorder = await media.createAVRecorder();
  ```
2. Set the events to listen for.
  | Event Type | Description |
  | --- | --- |
  | stateChange | Mandatory event, listens for changes to the recorder's state attribute. |
  | error | Mandatory event, listens for error information of the recorder. |
  ```
  this.avRecorder?.on('stateChange', (state: media.AVRecorderState, reason: media.StateChangeReason) => {
    console.info(`AVRecorder state is changed to ${state}, reason: ${reason}`);
    // You can add the actions to perform after a state transition here.
    onStateChanged(state, reason);
  });
  this.avRecorder?.on('error', (error: BusinessError) => {
    console.error(`Error occurred in avRecorder, error code: ${error.code}, message: ${error.message}`);
  });
  ```
3. Set video recording parameters and call [prepare](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#prepare9-1) to enter the **prepared** state.

Pay attention to the following points when configuring parameters:

- Before configuring parameters, ensure that the required permissions have been requested. For details, see [Requesting Permissions](#requesting-permissions).
- In the avConfig parameter of the prepare API, set only video-related configuration parameters, as shown in the sample code.
  If audio parameters are added, the system treats it as "audio + video recording."
- Use the supported [recording specifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/media-kit-intro#supported-formats). The video bit rate, resolution, and frame rate are subject to the actual hardware device capabilities.
- The output URL (that is, url in avConfig in the sample) must be in the format of fd://xx (fd number). You need to call basic file operation APIs ([ohos.file.fs in Core File Kit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs)) to implement app file access. For details about how to obtain the URL, see [Accessing Application Files (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-file-access).
- For the file encapsulation format (fileFormat) and video encoding format (videoCodec) configured in the sample, see [AVRecorderProfile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#avrecorderprofile9).

```
public async prepareVideoRecorder(context: common.Context): Promise<void> {
  let path: string = context.filesDir + '/video_example.mp4';
  let file: fileIo.File = await fileIo.open(path, fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE);
  this.fileFd = file.fd;

  let avRecorderConfig: media.AVRecorderConfig = {
    videoSourceType: this.videoSourceType, // Video source type.
    profile: {
      videoBitrate: 3000000, // Video bitrate.
      videoCodec: media.CodecMimeType.VIDEO_AVC, // Video encoding format.
      videoFrameWidth: this.videoResolution.frameWidth, // Video frame width.
      videoFrameHeight: this.videoResolution.frameHeight, // Video frame height.
      videoFrameRate: 30, // Video frame rate.
      fileFormat: media.ContainerFormatType.CFT_MPEG_4 // Container format.
    } as media.AVRecorderProfile,
    metadata: {
      videoOrientation: '90' // Video rotation angle. The default value is 0, which means no rotation. Supported values are 0, 90, 180, and 270.
    } as media.AVMetadata,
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

1. Obtain the surface ID required for video recording.
  Call [getInputSurface](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#getinputsurface9-1). The surface ID in the return value is passed to the video data input source module. which is the camera module in the sample code.
  The video data collection module obtains the surface based on the surface ID and transmits video data to the AVRecorder through the surface. Then the AVRecorder processes the video data.
  ```
  let surfaceId: string | undefined = undefined;
  try {
    surfaceId = await this.avRecorder?.getInputSurface();
  } catch (error) {
    let err = error as BusinessError;
    console.error(`Failed to get input surface, error code: ${err.code}, message: ${err.message}`);
  }
  ```
2. Initialize the video data input source. This step is performed in the video data collection module. For the camera module, you need to create a Camera instance, obtain the camera list, create a camera input stream, and create a video output stream. For details, see [Video Recording](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-recording).
3. Start recording. Start the input source to input video data, for example, by calling **camera.VideoOutput.start** of the camera module. Call [start](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#start9-1). The AVRecorder enters the **started** state.
  ```
  await this.avRecorder?.start();
  ```
4. Call [pause](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#pause9-1) to pause the recording. The AVRecorder enters the **paused** state, and the input source stops inputting data, for example, by calling **camera.VideoOutput.stop** of the camera module.
  ```
  await this.avRecorder?.pause();
  ```
5. Call [resume](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#resume9-1) to resume recording. The AVRecorder enters the **started** state again.
  ```
  await this.avRecorder?.resume();
  ```
6. Call [stop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#stop9-1) to stop recording. The AVRecorder enters the **stopped** state and the camera stops recording.
  ```
  await this.avRecorder?.stop();
  await this.closeFd();
  ```
7. Call [reset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#reset9-1) to reset resources. The AVRecorder enters the **idle** state and recording parameters can be configured again.
  ```
  await this.avRecorder?.reset();
  ```
8. Call [release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#release9-1) to release the instance. The AVRecorder enters the **released** state, exits recording, and releases resources related to the video data input source, such as camera resources.
  ```
  await this.avRecorder?.release();
  ```

#### Complete Sample Code

Refer to the sample code below to complete the process of starting, pausing, resuming, and stopping recording.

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
      // You can add the actions to be performed after the state switch here.
      onStateChanged(state, reason);
    });
    this.avRecorder?.on('error', (error: BusinessError) => {
      console.error(`Error occurred in avRecorder, error code: ${error.code}, message: ${error.message}`);
    });
  }

  // ...

  public async prepareVideoRecorder(context: common.Context): Promise<void> {
    let path: string = context.filesDir + '/video_example.mp4';
    let file: fileIo.File = await fileIo.open(path, fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE);
    this.fileFd = file.fd;

    let avRecorderConfig: media.AVRecorderConfig = {
      videoSourceType: this.videoSourceType, // Video source type.
      profile: {
        videoBitrate: 3000000, // Video bitrate.
        videoCodec: media.CodecMimeType.VIDEO_AVC, // Video encoding format.
        videoFrameWidth: this.videoResolution.frameWidth, // Video frame width.
        videoFrameHeight: this.videoResolution.frameHeight, // Video frame height.
        videoFrameRate: 30, // Video frame rate.
        fileFormat: media.ContainerFormatType.CFT_MPEG_4 // Container format.
      } as media.AVRecorderProfile,
      metadata: {
        videoOrientation: '90' // Video rotation angle. The default value is 0, which means no rotation. Supported values are 0, 90, 180, and 270.
      } as media.AVMetadata,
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

  async getInputSurface(): Promise<string | undefined> {
    let surfaceId: string | undefined = undefined;
    try {
      surfaceId = await this.avRecorder?.getInputSurface();
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to get input surface, error code: ${err.code}, message: ${err.message}`);
    }
    return surfaceId;
  }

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
