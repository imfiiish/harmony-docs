---
title: "Video Recording (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-recording
fileName: camera-recording
lang: en
section: "Guides and API references > Guides > Media > Camera Kit > Fundamental Capabilities for Camera Application Development (ArkTS)"
updated: "2026-12-02 11:47:43"
---
# Video Recording (ArkTS)

Before developing a camera application, you must [request required permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-preparation).

A camera application invokes and controls a camera device to perform basic operations such as preview, photo capture, and video recording.

Video recording is also one of the most important features of a camera app. Recording is the capture of cyclic frames. For custom recording configurations, refer to step 6 in [Photo Capture](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-shooting) to set parameters such as resolution, flash, focal length, photo quality, and rotation angle.

#### How to Develop

For detailed API descriptions, see [@ohos.multimedia.camera (Camera Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera).

1. Import the media module.
  Creating the SurfaceId for the recording output stream and the recording output data requires the media APIs provided by the system, that is, [@ohos.multimedia.media (Media Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media). The following shows how to import the media APIs.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { camera } from '@kit.CameraKit';
  import { media } from '@kit.MediaKit';
  ```
2. Check whether the camera supports video recording mode.
  Call [getSupportedSceneModes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#getsupportedscenemodes11) to obtain the modes supported by the specified camera and check whether video recording mode is supported.
  ```
  function isCaptureModeSupported(cameraManager: camera.CameraManager, cameraDevice: camera.CameraDevice): boolean
  {
    try {
      let modeArray = cameraManager.getSupportedSceneModes(cameraDevice);
      return modeArray.includes(camera.SceneMode.NORMAL_VIDEO);
    } catch (error) {
      let err = error as BusinessError;
      console.error(`failed to getSupportedSceneModes, err code: ${err.code}`);
      return false;
    }
  }
  ```
3. Create a surface.
  Call createAVRecorder() of the media module to create an [AVRecorder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder) instance, and call [getInputSurface](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#getinputsurface9) of the instance to obtain the surface ID, which is associated with the video output stream to process the stream data.
  ```
  this.avRecorder = await this.createAVRecorder();
  if (this.avRecorder === undefined) {
    Logger.error(TAG, 'Failed to create the avRecorder.');
    return;
  }
  await this.prepareAVRecorder();
  let videoSurfaceId = await this.avRecorder.getInputSurface();
  ```
4. Create a video output stream.
  Obtain the video output streams supported by the current device from **videoProfiles** in [CameraOutputCapability](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#cameraoutputcapability). Then, define video recording parameters and use [createVideoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#createvideooutput) to create a video output stream.
  1. The preview stream and video output stream must have the same aspect ratio of the resolution. For example, the aspect ratio in the code snippet below is 640:480 (which is equal to 4:3), then the aspect ratio of the resolution of the preview stream must also be 4:3. This means that the resolution can be 640:480, 960:720, 1440:1080, or the like.
  2. Before setting the resolution width and height of the preview output stream, call [AVRecorderProfile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#avrecorderprofile9) to obtain the configurable width and height range for video frames.
  3. To obtain the video rotation angle (specified by **rotation**), call [getVideoRotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-videooutput#getvideorotation12) in [VideoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-videooutput).
  4. To configure the frame rate for a video output stream, select a suitable **videoProfile** from **videoProfiles** of [CameraOutputCapability](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#cameraoutputcapability). Ensure that [frameRateRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#frameraterange) of the selected [VideoProfile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#videoprofile) meets your service requirements.
  ```
  createVideoOutputFn(cameraManager: camera.CameraManager, videoProfileObj: camera.VideoProfile,
    surfaceId: string): camera.VideoOutput | undefined {
    let videoOutput: camera.VideoOutput | undefined = undefined;
    try {
      videoOutput = cameraManager.createVideoOutput(videoProfileObj, surfaceId);
      Logger.info(TAG, `createVideoOutputFn success: ${videoOutput}`);
    } catch (error) {
      let err = error as BusinessError;
      Logger.error(TAG, `createVideoOutputFn failed: ${err.code}`);
    }
    return videoOutput;
  }
  ```
5. Start video recording.
  - Before setting the preview stream frame rate, call [getActiveFrameRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-previewoutput#getactiveframerate12) to query the frame rate of the current recording stream.
  - If a frame rate range has been set for the recording stream, the preview stream frame rate must be set to the same range.
  - If a fixed frame rate has been set for the recording stream, the preview stream frame rate must be set to a divisor of the recording frame rate and must also be a fixed frame rate.
  - On some devices, if the front camera recording resolution is set to 3280*2160, the video may appear upside down in recording mode. It is recommended that you call [setVideoStabilizationMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-stabilization#setvideostabilizationmode11) after [commitConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#commitconfig11) to avoid this issue.
  Call [start](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-videooutput#start-1) of the VideoOutput instance to start the video output stream, and then call [start](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#start9) of the AVRecorder instance to start recording.
  ```
  async startVideo(): Promise<void> {
    Logger.info(TAG, 'startVideo is called');
    try {
      await this.videoOutput?.start();
      await this.avRecorder?.start();
      this.isRecording = true;
    } catch (error) {
      let err = error as BusinessError;
      Logger.error(TAG, `startVideo err: ${err.code}`);
    }
    Logger.info(TAG, 'startVideo End of call');
  }
  ```
6. Stop video recording.
  Call [stop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#stop9-1) of the AVRecorder instance to stop recording, and then call [stop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-videooutput#stop-1) of the VideoOutput instance to stop the video output stream.
  ```
  async stopVideo(): Promise<void> {
    Logger.info(TAG, 'stopVideo is called');
    if (!this.isRecording) {
      Logger.info(TAG, 'not in recording');
      return;
    }
    try {
      if (this.avRecorder) {
        await this.avRecorder.stop();
      }
      if (this.videoOutput) {
        await this.videoOutput.stop();
      }
      this.isRecording = false;
    } catch (error) {
      let err = error as BusinessError;
      Logger.error(TAG, `stopVideo err: ${err.code}`);
    }
    Logger.info(TAG, 'stopVideo End of call');
  }
  ```

#### Status Listening

During camera application development, you can listen for the status of the video output stream, including recording start, recording end, and video output errors.

- Register the **'frameStart'** event to listen for recording start events. This event can be registered when a VideoOutput instance is created and is triggered when the bottom layer starts exposure for recording for the first time. The recording is considered to have started when this event is triggered.
  ```
  videoOutput.on('frameStart', (err: BusinessError) => {
    if (err !== undefined && err.code !== 0) {
      return;
    }
    console.info(`Video frame started`);
  });
  ```
- Register the **'frameEnd'** event to listen for recording end events. This event can be registered when a VideoOutput instance is created and is triggered when the last frame of recording ends. The recording stream is considered to have ended when this event is triggered.
  ```
  videoOutput.on('frameEnd', (err: BusinessError) => {
    if (err !== undefined && err.code !== 0) {
      return;
    }
    console.info(`Video frame ended`);
  });
  ```
- Register a fixed error callback to listen for recording output errors. The callback returns the error code corresponding to the error that occurs when the recording output API is used. For details about the error code types, see [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode).
  ```
  videoOutput.on('error', (error: BusinessError) => {
    console.error(`Video output error code: ${error.code}`);
  });
  ```

#### Sample Code

- Video Recording Using Camera Kit and AVRecorder
