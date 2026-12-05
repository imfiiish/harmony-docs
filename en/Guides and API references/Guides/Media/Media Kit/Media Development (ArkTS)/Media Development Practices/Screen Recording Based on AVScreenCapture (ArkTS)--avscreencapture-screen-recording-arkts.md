---
title: "Screen Recording Based on AVScreenCapture (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avscreencapture-screen-recording-arkts
fileName: avscreencapture-screen-recording-arkts
lang: en
section: "Guides and API references > Guides > Media > Media Kit > Media Development (ArkTS) > Media Development Practices"
updated: "2026-12-02 11:48:07"
---
# Screen Recording Based on AVScreenCapture (ArkTS)

#### Overview

[AVScreenCapture](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/media-kit-intro#avscreencapture) is a module provided by the system to implement the screen recording feature. It is one of the core capabilities of the media subsystem. This document describes the principles and development process of using the **AVScreenCaptureRecorder** module to write screen recording files in the ArkTS development scenario. For details about underlying data control and better performance, see [Screen Recording Based on AVScreenCapture (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avscreencapture-screen-recording-c).

| Implementation | Advantage | Disadvantage | Application Scenario |
| --- | --- | --- | --- |
| Writing a screen recording file using the **AVScreenCaptureRecorder** module (ArkTS) | - The development logic is simple, the code maintenance cost is low, there is no need to have Native-related knowledge, and the development efficiency is relatively high. - Memory management is relatively secure, with no need for manual resource release, as GC automatically reclaims resources. - It seamlessly integrates with the UI and can update UI elements in real-time. | - Only the file output mode (**OH_CAPTURE_FILE**) is supported, original data streams cannot be obtained. - Its performance is relatively poor in high-load scenarios due to JS runtime limitations. - The real-time performance is poor and is not applicable to latency-sensitive scenarios. - Only MP4 format output is supported. - The CPU usage is high. | This solution is suitable for regular scenarios that prioritize development interaction efficiency and UI interaction but have low requirements for real-time performance, such as file recording scenarios like online courses recording and simple screen recording. |

Before developing screen recording, configure the permissions **ohos.permission.MICROPHONE** and **ohos.permission.KEEP_BACKGROUND_RUNNING** for your app. You can request other permissions as required. For example, if access to the public directory is required, read and write permissions for the public directory should be requested.

For details about audio and video encoding, see [Audio Encoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-encoding) and [Video Encoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-encoding).

#### Scenario

HarmonyOS provides ArkTS APIs for screen recording and audio data collection. However, on the ArkTS side, data streams can only be transferred to other modules as files for playback or processing.

This section uses a case to describe how to implement screen recording and file saving on the ArkTS side In this case, users can start screen recording by tapping the screen recording button, and can switch to background to record the desktop or other app pages. When the user taps the stop button or the stop button in the screen recording capsule in the upper-left corner of the screen, screen recording stops. The screen recording is saved to the app sandbox file. Tap the play button that appears after the screen recording is complete to play the recorded video.

**Demo**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/T-wuOJdtRuqtliNnTzF6Lw/en-us_image_0000002800270034.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=99ADA1EABCD454EEDD49B71C6C137C70A5F67F26B9D2EFF47E0CE85975BC8A8C)

#### How to Implement

**Call process**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/5nyEQSAcSKix7oDvHBKWCg/en-us_image_0000002800110098.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED387BFF3473B5EF2B3E04C0119802E32B61F4B19CD4154B26E1F41C7529905B)

When the recording button is tapped, an asynchronous method is called to record the screen. The key process is as follows:

1. When the asynchronous task is scheduled, the file information is obtained to save the screen recording video.
2. The createAVScreenCaptureRecorder() method is used to create an instance of AVScreenCaptureRecorder.
3. The state change listener function and exception listener function are bound to the instance.
4. Screen recording parameters are set and the instance is initialized based on the parameter settings.
5. After the initialization is complete, the startRecording() method is called to start screen recording.

When tapping the stop button, the system calls an asynchronous method to stop recording. When the asynchronous task is scheduled, the **stopRecording()** method is called to stop screen recording, and then the file FD is closed.

The EventLoop is the core of the ArkTS asynchronous programming model, which is based on a single-thread + task queue architecture. Built on JS/TS, it integrates the UI framework and task scheduling capabilities of HarmonyOS. Its primary role is to manage the execution order of code, handle asynchronous operations (such as network requests, timers, user interactions, and I/O), and update the UI.

#### How to Develop

1. Obtain the file information.
  First, combine the timestamp and app sandbox directory to obtain the file path, and then use the **openSync()** API of the file management module to obtain the file information. Screen recording files are stored in this file.
  Obtain the sandbox path of an app.
  ```
  private filesDir = this.getUIContext().getHostContext()?.filesDir;
  ```
  Combine the file path and obtain the file information.
  ```
  public updateFileFd(filesDir: string) {
    // Obtain the file FD.
    this.fileName = systemDateTime.getTime(true).toString() + '.mp4';
    this.path = filesDir + '/' + this.fileName;
    try {
      this.file = fileIo.openSync(this.path, fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE);
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'testTag', `openSync fail. code = ${err.code}, message = ${err.message}`);
    }
  }
  ```
2. Create an **AVScreenCaptureRecorder** instance and bind the listener function.
  Use the **createAVScreenCaptureRecorder()** API provided by Media Kit to build an instance, and then use the **.on** API to bind an optional callback to the instance. In the following example, two callback events are subscribed: **stateChange** and **error**. An app can subscribe to only one callback event. When the app initiates multiple subscriptions to this event, the last subscription is applied. Subscribed callback events can also be unsubscribed via the **off** API.
  ```
  // Obtain the FD.
  this.updateFileFd(filesDir);
  // Instance.
  try {
    this.screenCapture = await media.createAVScreenCaptureRecorder();
  } catch (error) {
    let err = error as BusinessError;
    hilog.error(0x0000, 'testTag',
      `createAVScreenCaptureRecorder fail. code = ${err.code}, message = ${err.message}`);
  }
  if (this.screenCapture != undefined) {
    hilog.info(0xFF00, CommonConstants.LOG_TAG, 'ScreenCapture has been created successfully.');
  } else {
    hilog.info(0xFF00, CommonConstants.LOG_TAG, 'ScreenCapture creation failed.');
    return;
  }
  
  // Listen to the state change of screen recording.
  this.screenCapture?.on('stateChange', async (infoType: media.AVScreenCaptureStateCode) => {
    switch (infoType) {
      case media.AVScreenCaptureStateCode.SCREENCAPTURE_STATE_STARTED:
        hilog.info(0xFF00, CommonConstants.LOG_TAG, 'Callback received after screen recording starts successfully.');
        break;
      case media.AVScreenCaptureStateCode.SCREENCAPTURE_STATE_CANCELED:
        this.screenCapture?.release();
        this.screenCapture = undefined;
        hilog.info(0xFF00, CommonConstants.LOG_TAG, 'Screen recording is not allowed.');
        break;
      case media.AVScreenCaptureStateCode.SCREENCAPTURE_STATE_STOPPED_BY_USER:
        this.screenCapture?.release();
        this.screenCapture = undefined;
        AppStorage.setOrCreate('isRecordOne', false);
        AppStorage.setOrCreate('fileNameOne', this.fileName);
        hilog.info(0xFF00, CommonConstants.LOG_TAG,
          'The bottom-layer recording stops when the screen recording capsule is used to end screen recording');
        break;
      case media.AVScreenCaptureStateCode.SCREENCAPTURE_STATE_INTERRUPTED_BY_OTHER:
        hilog.info(0xFF00, CommonConstants.LOG_TAG, 'Screen recording stops due to other interruptions.');
        break;
      case media.AVScreenCaptureStateCode.SCREENCAPTURE_STATE_STOPPED_BY_CALL:
        hilog.info(0xFF00, CommonConstants.LOG_TAG, 'Screen recording is interrupted by a call.');
        break;
      case media.AVScreenCaptureStateCode.SCREENCAPTURE_STATE_MIC_UNAVAILABLE:
        hilog.info(0xFF00, CommonConstants.LOG_TAG, 'The screen recording microphone is unavailable.');
        break;
      case media.AVScreenCaptureStateCode.SCREENCAPTURE_STATE_MIC_MUTED_BY_USER:
        hilog.info(0xFF00, CommonConstants.LOG_TAG, 'The screen recording microphone is muted by the user.');
        break;
      case media.AVScreenCaptureStateCode.SCREENCAPTURE_STATE_MIC_UNMUTED_BY_USER:
        hilog.info(0xFF00, CommonConstants.LOG_TAG, 'The screen recording microphone is unmuted by the user.');
        break;
      case media.AVScreenCaptureStateCode.SCREENCAPTURE_STATE_ENTER_PRIVATE_SCENE:
        hilog.info(0xFF00, CommonConstants.LOG_TAG, 'Screen recording enters the privacy scenario.');
        break;
      case media.AVScreenCaptureStateCode.SCREENCAPTURE_STATE_EXIT_PRIVATE_SCENE:
        hilog.info(0xFF00, CommonConstants.LOG_TAG, 'Screen recording exits the privacy scenario.');
        break;
      case media.AVScreenCaptureStateCode.SCREENCAPTURE_STATE_STOPPED_BY_USER_SWITCHES:
        hilog.info(0xFF00, CommonConstants.LOG_TAG, 'The bottom-layer recording will stop when the user account is switched.');
        break;
      default:
        break;
    }
  })
  
  // Listen for exceptions.
  this.screenCapture?.on('error', (err) => {
    hilog.info(0xFF00, CommonConstants.LOG_TAG, 'Handle exception cases.');
  })
  ```
3. Set recording parameters and initialize the **AVScreenCaptureRecorder** object.
  In this example, the **getDefaultDisplaySync()** method is used to obtain the screen width and height. You can also customize the screen width and height. However, note that improper settings may result in black borders appearing on the recorded video screen.
  ```
  let displayInfo = display.getDefaultDisplaySync();
  ```
  The following sets the screen recording parameters. Except for the FD configuration, all others are optional. If the parameter is not set, the default value is used. For details about the default value, see [AVScreenCaptureRecordConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#avscreencapturerecordconfig12).
  ```
  // Set screen recording parameters.
  let captureConfig: media.AVScreenCaptureRecordConfig = {
    // You can set the width and height as required.
    frameWidth: this.displayInfo.width,
    frameHeight: this.displayInfo.height,
    // File descriptor (FD) for writing files
    fd: (this.file as fileIo.File).fd,
    // Optional parameters and their default values
    videoBitrate: 10000000,
    audioSampleRate: 48000,
    audioChannelCount: 2,
    audioBitrate: 96000,
    displayId: 0,
  };
  ```
  Initialize the **screenCapture** instance based on the preceding configuration information.
  ```
  await this.screenCapture?.init(captureConfig);
  ```
4. Call the **startRecording()** API to start recording.
  The **startRecording()** API is used to start screen recording in asynchronous mode. After the screen recording is started, operations on the page are not affected.
  ```
  await this.screenCapture?.startRecording();
  ```
5. Use **stopRecording()** to stop recording and close the file.
  Similarly, the **stopRecording()** API is also an asynchronous API. In the example, the **stopRecording()** API is called to stop recording, and then the **release()** method is called to destroy the instance and release resources.
  ```
  // Stop screen recording.
  public async stopRecording() {
    if (this.screenCapture == undefined) {
      hilog.info(0xFF00, CommonConstants.LOG_TAG, 'ScreenCapture exception.');
      return;
    }
  
    try {
      await this.screenCapture?.stopRecording();
  
      // Call release() to release the instance.
      await this.screenCapture?.release();
  
      // Close the file.
      fileIo.close((this.file as fileIo.File).fd);
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'testTag', `stop fail. code = ${err.code}, message = ${err.message}`);
    }
  }
  ```

In addition to stopping screen recording by actively tapping a button to call **stopRecording()**, you can also stop the recording by tapping the stop button in the screen recording capsule. This solution relies on the callback function. When the user taps the stop button in the screen capture capsule, the **screenCapture** instance triggers the **SCREENCAPTURE_STATE_STOPPED_BY_USER** callback to notify the app that the screen recording has stopped. The app does not need to call the **stopRecording()** API. In the C/C++ method, the corresponding callback is **OH_SCREEN_CAPTURE_STATE_STOPPED_BY_USER**.

#### Sample Code

- Screen Recording Based on AVScreenCapture
