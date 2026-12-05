---
title: "Screen Recording Based on AVScreenCapture (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avscreencapture-screen-recording-c
fileName: avscreencapture-screen-recording-c
lang: en
section: "Guides and API references > Guides > Media > Media Kit > Media Development (C/C++)"
updated: "2026-12-02 11:47:44"
---
# Screen Recording Based on AVScreenCapture (C/C++)

#### Overview

[AVScreenCapture](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/media-kit-intro#avscreencapture) is a module provided by the system to implement the screen recording feature. It is one of the core capabilities of the media subsystem. **AVScreenCapture** is mainly used in scenarios where screen content needs to be captured, such as online course video recording, video game live streaming, meeting recording, and remote collaboration. **AVScreenCapture** captures audio and video signals and saves screen data by means of encoding. It provides two sets of APIs: one for writing screen recording files and the other for transcoding screen recording streams, which can output information in original stream and file forms. You can also specify parameters such as the encoding format, container format, and file path for recording, and configure full-screen recording, specified window recording, or specified physical screen recording.

- Format of transcoding streams: Consecutive binary data packets (for example, 01001011 01100101...) without boundary marks and without distinguishing data blocks. It exists in the form of an instantaneous state in memory/network transmission, similar to TCP streams in network transmission and real-time video streams from cameras. Its lifecycle includes real-time generation, real-time consumption, and immediate destruction.
- Format of writing files: static storage container, structured storage unit (for example, file header + data area + file tail), with clear boundaries. The start and end positions are marked by the file system. It exists in the form of a persistent entity in a storage medium, and its lifecycle includes creation, writing, closing, and long-term storage.

Original stream

This topic describes the implementation principles and development processes of the following solutions.

- Writing a Screen Recording File Using the AVScreenCapture Module (C/C++)
- Transcoding Screen Recording Streams Using the AVScreenCapture Module (C/C++)

The comparison of the three solutions is as follows.

| Implementation | Advantage | Disadvantage | Application Scenario |
| --- | --- | --- | --- |
| Writing a screen recording file using the **AVScreenCapture** module (C/C++) | - The development logic is simple and the development efficiency is moderate. - Its real-time performance is average, with latency lower than that of the ArkTS method but higher than that of the C/C++ streams transcoding method. - It supports dynamic audio switching. - The CPU usage is low. | - The development logic is complex. You need to master C++/NDK knowledge. - Resources need to be manually released. - It still relies on the system wrapper and only supports the MP4 video format. - It is unable to obtain the original data stream or perform related operations on the data. | This solution is suitable for performance-critical scenarios that require ultra-low latency and high video quality, as well as dynamic audio switching, such as file recording occasions like high-frame-rate game recording and meeting recording. |
| Transcoding screen recording streams using the **AVScreenCapture** module (C/C++) | - It features ultimate performance, strong real-time capability, and extremely low latency. - It allows free control over data and supports custom encoding, multi-source synthesis, frame-by-frame processing, and more. - Resources are optimized, and the memory usage is extremely low. | - The development cost is extremely high. Professional knowledge of audio and video encoding is required. - The risk is relatively high, as it requires self-management of thread and memory safety risks. - This method is prone to encoder fragmentation issues. - Both maintenance and debugging are relatively difficult. | This solution is suitable for professional scenarios that require extremely high real-time performance, multi-source synthesis, and frame-by-frame processing, such as game streaming, remote desktop control, and custom format output. |

For details about ArkTS-based development with simpler development logic, lower code maintenance costs, and higher development efficiency, see [Screen Recording Based on AVScreenCapture (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avscreencapture-screen-recording-arkts).

Before developing screen recording, configure the permissions **ohos.permission.MICROPHONE** and **ohos.permission.KEEP_BACKGROUND_RUNNING** for your app. You can request other permissions as required. For example, if access to the public directory is required, read and write permissions for the public directory should be requested.

For details about audio and video encoding, see [Audio Encoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-encoding) and [Video Encoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-encoding).

#### Writing a Screen Recording File Using the AVScreenCapture Module (C/C++)

#### Scenario

In addition to the APIs on the ArkTS side, the system also provides corresponding C language APIs for implementing the screen recording. This API supports two formats: file and stream. This section mainly introduces the implementation for directly saving files during screen recording, which requires setting the screen recording data type to **OH_CAPTURE_FILE**.

The page effect is the same as that in [Screen Recording Based on AVScreenCapture (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avscreencapture-screen-recording-arkts). The main difference lies in the code. Similarly, in this case, users can start screen recording by tapping the screen recording button. When the user taps the stop button or the stop button in the screen recording capsule in the upper-left corner of the screen, screen recording stops, and the screen recording information is saved to the app sandbox file. Tap the play button to play the recorded video file.

**Demo**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/KfzCpzFgQzquilFvnGSnnQ/en-us_image_0000002828549997.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=11E575D9D4B5AB56FBAC6098409D36BE61E33D6C97BB59656731D60BBD20A8D7)

#### How to Implement

**Call process**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/eS-yrxzNQQeoXGQzh45WQA/en-us_image_0000002828669925.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=5035334A332FE04C7AADFF4C2F698656164784ECAED4C0A837BE76EF4272233B)

When the recording button is tapped, an asynchronous method is called to record the screen. The key process is as follows:

1. When the asynchronous task is scheduled, the file information is obtained to save the screen recording video.
2. Then, the method on the Native side is called, and the file FD and device width and height parameters are transferred to the Native side.
3. On the Native side, an AVScreenCapture instance is created, and the parameters (file FD, device width, and device height) transferred from ArkTS are used to set screen recording parameters. Then the instance is initialized.
4. After the initialization is complete, you need to bind optional callback functions to the instance, such as state change and data processing.
5. After all configurations are complete, the OH_AVScreenCapture_StartScreenRecording() method is called to start screen recording.

When the stop button is tapped, the corresponding Native method is called. By calling the **OH_AVScreenCapture_StopScreenRecording()** method on the Native side, the screen recording is stopped. Then, the control right is returned to the ArkTS side, where the asynchronous method is called to close the file FD.

#### How to Develop

1. Obtain file information and call the method on the Native side to transfer parameters.
  Similar to the preceding solution, first combine the timestamp and app sandbox directory to obtain the file path, and then use the **openSync()** API of the file management module to obtain the file information. The FD of the file is transferred to the Native side to configure the final storage location of the screen recording data. In the following example, the Native method **startScreenCaptureToFile()** is called to transfer the file FD, screen width, and screen height to Native side.
  ```
  // Obtain the saved file information and call the Native method.
  async createVideoFd(): Promise<void> {
    // Combine the file path.
    this.tmpFileNameTwo = systemDateTime.getTime(true) + '.mp4';
    // ...
    this.filepath = this.getUIContext().getHostContext()?.filesDir + '/' + this.tmpFileNameTwo;
    hilog.info(0xFF00, CommonConstants.LOG_TAG, 'filepath uri: %{public}s', this.filepath);
  
    try {
      // Obtain the file information.
      this.file = fileIo.openSync(this.filepath, fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE);
      // ...
  
      // Call the Native method to start recording and transfer the FD, width, and height.
      avScreenCapture.startScreenCaptureToFile(this.file.fd, this.displayInfo.width, this.displayInfo.height);
  
      // ...
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'testTag', `startScreenCaptureToFile fail. code = ${err.code}, message = ${err.message}`);
    }
  }
  ```
  The implementation code for obtaining the screen width and height is consistent with the above content, which is obtained through the ArkTS API. You can also obtain the screen width and height on the native side. For details, see [oh_display_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-display-manager-h).
  ```
  let displayInfo = display.getDefaultDisplaySync();
  ```
2. Create and initialize the **AVScreenCapture** instance.
  First, obtain the parameter information on the ArkTS side to set the screen recording parameters. Then, call **OH_AVScreenCapture_Create()** to create an instance, set recording parameters, and initialize the **AVScreenCapture** instance.
  Create an instance.
  ```
  napi_value CAVScreenCaptureToFile::StartScreenCaptureToFile(napi_env env, napi_callback_info info) {
      size_t argc = 3;
      napi_value args[3] = {nullptr};
      napi_get_cb_info(env, info, &argc, args, nullptr, nullptr);
  
      int32_t outputFd, videoWidth, videoHeight;
      // Obtain the file FD, width, and height.
      napi_get_value_int32(env, args[0], &outputFd);
      napi_get_value_int32(env, args[1], &videoWidth);
      napi_get_value_int32(env, args[2], &videoHeight);
      OH_LOG_INFO(LOG_APP, "File FD is %{public}d", outputFd);
      if (outputFd <= 0) {
          OH_LOG_ERROR(LOG_APP, "FD ERROR: %{public}d", outputFd);
          napi_value res;
          napi_create_int32(env, -1, &res);
          return res;
      }
  
      if (g_avCapture_ != nullptr) {
          StopScreenCaptureRecording(g_avCapture_);
          OH_AVScreenCapture_Release(g_avCapture_);
      }
      // Create an instance.
      g_avCapture_ = OH_AVScreenCapture_Create();
      if (g_avCapture_ == nullptr) {
          OH_LOG_ERROR(LOG_APP, "CAVScreenCaptureToFile create screen capture failed");
      }
  
      // ...
  }
  ```
  Screen recording mode, screen recording stream data type, and screen recording file parameter configuration.
  The file FD information obtained above is also configured here. To directly save screen recordings to a file, set dataType to **OH_CAPTURE_FILE**. When the data type is **OH_CAPTURE_FILE**, the recording file parameters (**recorderInfo**) must be configured, which contains file storage path. Internal recording is used by default when recording files need to be stored. The microphone, which can be dynamically turned on or off, can be used for both internal recording and external recording. The **OH_AVScreenCapture_SetMicrophoneEnabled()** function can be used to dynamically turn on or off the microphone.
  ```
  OH_AVScreenCaptureConfig config_;
  OH_RecorderInfo recorderInfo;
  
  // Convert the file FD to a URL.
  std::string fileUrl = "fd://" + std::to_string(outputFd);
  recorderInfo.url = const_cast<char *>(fileUrl.c_str());
  // File format: MP4
  recorderInfo.fileFormat = OH_ContainerFormatType::CFT_MPEG_4;
  OH_LOG_INFO(LOG_APP, "CAVScreenCaptureToFile ScreenCapture fileUrl %{public}s", fileUrl.c_str());
  
  // Call the function for configuring parameters related to audio and video recording.
  SetConfigAsFile(config_, videoWidth, videoHeight);
  config_.captureMode = OH_CAPTURE_HOME_SCREEN;
  config_.dataType = OH_CAPTURE_FILE;
  config_.recorderInfo = recorderInfo;
      
  // Set the microphone switch.
  bool isMicrophone = true;
  OH_AVScreenCapture_SetMicrophoneEnabled(g_avCapture_, isMicrophone);
  
  OH_AVScreenCapture_SetCanvasRotation(g_avCapture_, true);
  ```
  Configuration of audio and video recording parameters.
  The obtained screen width and height are configured here. Note that the internal recording parameters are mandatory. If both internal and external parameters are set, the parameter settings for internal recording and external recording must be the same.
  ```
  void CAVScreenCaptureToFile::SetConfigAsFile(OH_AVScreenCaptureConfig &config, int32_t videoWidth,
                                               int32_t videoHeight) {
      // Audio configuration.
      OH_AudioCaptureInfo micCapInfo = {.audioSampleRate = 48000, .audioChannels = 2, .audioSource = OH_SOURCE_DEFAULT};
      OH_AudioCaptureInfo innerCapInfo = {.audioSampleRate = 48000, .audioChannels = 2, .audioSource = OH_ALL_PLAYBACK};
      OH_AudioEncInfo audioEncInfo = {.audioBitrate = 96000, .audioCodecformat = OH_AudioCodecFormat::OH_AAC_LC};
      OH_AudioInfo audioInfo = {.micCapInfo = micCapInfo, .innerCapInfo = innerCapInfo, .audioEncInfo = audioEncInfo};
  
      // Video configuration.
      OH_VideoCaptureInfo videoCapInfo = {
          .videoFrameWidth = videoWidth, .videoFrameHeight = videoHeight, .videoSource = OH_VIDEO_SOURCE_SURFACE_RGBA};
      OH_VideoEncInfo videoEncInfo = {
          .videoCodec = OH_VideoCodecFormat::OH_H264, .videoBitrate = 10000000, .videoFrameRate = 30};
      OH_VideoInfo videoInfo = {.videoCapInfo = videoCapInfo, .videoEncInfo = videoEncInfo};
  
      config = {
          .captureMode = OH_CAPTURE_HOME_SCREEN,
          .dataType = OH_ORIGINAL_STREAM,
          .audioInfo = audioInfo,
          .videoInfo = videoInfo,
          .recorderInfo = {},
      };
  }
  ```
  Initializes the **AVScreenCapture** instance based on the configuration.
  ```
  OH_AVSCREEN_CAPTURE_ErrCode result = OH_AVScreenCapture_Init(g_avCapture_, config_);
  ```
3. // Bind callback functions.
  Here, **stateChange** and **error** are set.
  ```
  // Set the callbacks.
  OH_AVScreenCapture_SetErrorCallback(g_avCapture_, OnErrorSaveFile, nullptr);
  OH_AVScreenCapture_SetStateCallback(g_avCapture_, OnStateChangeSaveFile, nullptr);
  ```
  The callbacks are implemented as follows:
  State change callback.
  ```
  void CAVScreenCaptureToFile::OnStateChangeSaveFile(struct OH_AVScreenCapture *capture,
                                                     OH_AVScreenCaptureStateCode stateCode, void *userData) {
      (void)capture;
      switch (stateCode) {
      case OH_SCREEN_CAPTURE_STATE_STARTED: {
          OH_LOG_INFO(LOG_APP, "Screen recording start event");
          break;
      }
  
      case OH_SCREEN_CAPTURE_STATE_CANCELED: {
          OH_LOG_INFO(LOG_APP, "Screen recording cancellation event ");
          StopScreenCaptureRecording(capture);
          break;
      }
      case OH_SCREEN_CAPTURE_STATE_STOPPED_BY_CALL: {
          OH_LOG_INFO(LOG_APP,
                      "Process the event indicating that screen capture is interrupted by a call.");
          break;
      }
      case OH_SCREEN_CAPTURE_STATE_MIC_UNAVAILABLE: {
          OH_LOG_INFO(LOG_APP,
                      // Process the event indicating that the microphone is unavailable during screen capture.");
          break;
      }
      case OH_SCREEN_CAPTURE_STATE_INTERRUPTED_BY_OTHER: {
          OH_LOG_INFO(LOG_APP,
                      "Screen recording is interrupted.");
          break;
      }
      case OH_SCREEN_CAPTURE_STATE_MIC_MUTED_BY_USER: {
          OH_LOG_INFO(LOG_APP,
                      "The user mutes the microphone during screen recording.");
          break;
      }
  
      case OH_SCREEN_CAPTURE_STATE_MIC_UNMUTED_BY_USER: {
          OH_LOG_INFO(LOG_APP,
                      // Process the event indicating that the user unmutes the microphone during screen capture.");
          break;
      }
  
      case OH_SCREEN_CAPTURE_STATE_ENTER_PRIVATE_SCENE: {
          OH_LOG_INFO(LOG_APP,
                      "The app enters the privacy mode during screen recording.");
          std::thread releaseSCInstanceThread(ReleaseSCWorker, capture);
          releaseSCInstanceThread.detach();
          break;
      }
  
      case OH_SCREEN_CAPTURE_STATE_EXIT_PRIVATE_SCENE: {
          OH_LOG_INFO(LOG_APP,
                      "The app exits the privacy mode during screen recording.");
          break;
      }
  
      case OH_SCREEN_CAPTURE_STATE_STOPPED_BY_USER: {
          napi_acquire_threadsafe_function(tsFn);
          napi_call_threadsafe_function(tsFn, nullptr, napi_tsfn_nonblocking);
          napi_release_threadsafe_function(tsFn, napi_tsfn_release);
          tsFn = nullptr;
          OH_LOG_INFO(LOG_APP,
                      "Screen recording is interrupted by the user.");
          std::thread releaseSCInstanceThread(ReleaseSCWorker, capture);
          releaseSCInstanceThread.detach();
          break;
      }
  
      default:
          break;
      }
      
      (void)userData;
  }
  ```
  Error listener callback.
  ```
  void CAVScreenCaptureToFile::OnErrorSaveFile(OH_AVScreenCapture *capture, int32_t errorCode, void *userData) {
      (void)capture;
      OH_LOG_INFO(LOG_APP, "Screen recording error. Error code: %{public}d", errorCode);
      (void)userData;
  }
  ```
4. Use **OH_AVScreenCapture_StartScreenRecording()** to start recording.
  ```
  result = OH_AVScreenCapture_StartScreenRecording(g_avCapture_);
  ```
5. Stop recording by calling **OH_AVScreenCapture_StopScreenRecording()** and release the **ScreenCapture** instance.
  ```
  napi_value CAVScreenCaptureToFile::StopScreenCaptureToFile(napi_env env, napi_callback_info info) {
      // ...
  
          OH_LOG_INFO(LOG_APP, "Stop screen recording");
          result = OH_AVScreenCapture_StopScreenRecording(g_avCapture_);
          if (result != AV_SCREEN_CAPTURE_ERR_BASE) {
              OH_LOG_ERROR(
                  LOG_APP,
                  "Stop screen recording error, result: %{public}d",
                  result);
          } else {
              OH_LOG_INFO(LOG_APP, "Screen recording stopped");
          }
          result = OH_AVScreenCapture_Release(g_avCapture_);
          if (result != AV_SCREEN_CAPTURE_ERR_BASE) {
              OH_LOG_ERROR(LOG_APP, "Failed to release the instance. Error: %{public}d",
                           result);
          } else {
              OH_LOG_INFO(LOG_APP, "Instance released");
          }
          // ...
  }
  ```
  Close the file on the ArkTS side.
  ```
  async releaseFD() {
    if (this.file?.fd != undefined && this.file.fd?.valueOf() > 0) {
      // Close the file.
      try {
        fileIo.close(this.file.fd);
      } catch (error) {
        let err = error as BusinessError;
        hilog.error(0x0000, 'testTag', `close fail. code = ${err.code}, message = ${err.message}`);
      }
    }
  }
  ```

#### Transcoding Screen Recording Streams Using the AVScreenCapture Module (C/C++)

#### Scenario

This section mainly introduces another solution of implementing screen recording via C language APIs, which involves extracting screen recording data into a stream and then synthesizing a video file from this stream. This solution requires configuring the screen recording data type as **OH_ORIGINAL_STREAM**. Its implementation process is relatively complex, involving binding audio and video encoders and using a muxer to process the data.

In this case, the **AVScreenCapture** framework capability is used for screen recording, and the audio stream is recorded by the audio capturer created by **AudioCapturer**. If you need to perform operations on the audio stream, you need to modify the related configuration of **AudioCapturer**.

The page effect implemented in this case is the same as that in the preceding section. Start/stop screen recording by tapping the corresponding button, and you can play the recorded video after recording stops.

**Demo**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/ml5_q5TKS56mPCGx8K8Sjg/en-us_image_0000002800270040.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E378A371093F9AF769A0DA7905C77540CFCF65DC35516DA8A40FB6EC0755679)

#### How to Implement

**Call process**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/h0RucVN4RvuomB7vJSpC2g/en-us_image_0000002800110104.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D15918ED4FB258211BB96C99D0EE40C77CC80F681CE7B6D88C2A502015D23A4)

When the recording button is tapped, an asynchronous method is called to record the screen. The key process is as follows:

1. When the asynchronous task is scheduled, the file information is obtained to save the screen recording video.
2. Then, the method on the Native side is called, and the file FD and device width parameters are transferred to the Native side.
3. The instance corresponding to the audio encoder, video encoder, and muxer is created and bound to the corresponding data processing callback function.
4. Then, configure the audio recording parameters and initialize the audio recording instance (of type OH_AudioCapturer), and simultaneously configure the screen recording parameters and initialize the screen recording instance (of type OH_AVScreenCapture).
5. Finally, audio and video recording is started, and child threads of the audio and video encoder and muxer are created. These child threads are mainly used to process and encapsulate the captured audio and video stream data.

When the stop button is tapped, the corresponding Native method is called. On the Native side, when data writing is complete, child threads are started to release resources related to the audio and video encoder and muxer. When the resources are released, the Native main thread calls the **OH_AVScreenCapture_StopScreenRecording()** method to stop screen recording. Then, the control right is returned to the ArkTS side, where the asynchronous method is called to close the file FD.

#### How to Develop

1. Obtain file information and call the method on the Native side to transfer parameters.
  This step is the same as that in preceding solution. Combine the timestamp and app sandbox directory to obtain the file path, and then obtain the file information. Then, the Native method **startScreenCaptureToStream()** is called and parameters are transferred.
  ```
  // Obtain the saved file information and call the Native method.
  async createVideoFd(): Promise<void> {
    // Combine the file path.
    this.tmpFileNameThree = systemDateTime.getTime(true) + '.mp4';
    // ...
    this.filepath = this.getUIContext().getHostContext()?.filesDir + '/' + this.tmpFileNameThree;
    hilog.info(0xFF00, CommonConstants.LOG_TAG, 'filepath uri: %{public}s', this.filepath);
    try {
      // Obtain the file information.
      this.file = fileIo.openSync(this.filepath, fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE);
  
      // ...
  
      // Call the Native method to start recording and transfer the FD, width, and height.
      avScreenCapture.startScreenCaptureToStream(this.file.fd, this.displayInfo.width, this.displayInfo.height)
  
      // ...
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'testTag', `startScreenCaptureToStream fail. code = ${err.code}, message = ${err.message}`);
    }
  }
  ```
  Obtain the screen width and height through the ArkTS API. For details about how to obtain the screen width and height on the native side, see [oh_display_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-display-manager-h).
  ```
  let displayInfo = display.getDefaultDisplaySync();
  ```
2. Initialize the audio encoder, video encoder, and muxer.
  First, you also need to obtain the parameters on the ArkTS side. This part has been described in the preceding and is not described here. For details, see section about using the **AVScreenCapture** module to record screens and save files.
  In the configuration of audio and video encoders, **sampleInfo** is used to store parameter configuration information, which will be used in the subsequent configuration of audio encoders, video encoders, and muxer.
  ```
  void CAVScreenCaptureToStream::InitConfig(int32_t outputFd, int32_t videoWidth, int32_t videoHeight) {
      sampleInfo_.outputFd = outputFd;
  
      // Configure the video encoder.
      sampleInfo_.videoWidth = videoWidth;
      sampleInfo_.videoHeight = videoHeight;
      sampleInfo_.frameRate = 30;
      sampleInfo_.bitrate = 10000000;
      sampleInfo_.videoCodecMime = "video/avc";
  
      // Configure the audio encoder.
      sampleInfo_.audioCodecMime = OH_AVCODEC_MIMETYPE_AUDIO_AAC;
      sampleInfo_.audioSampleFormat = OH_BitsPerSample::SAMPLE_S16LE;
      sampleInfo_.audioSampleRate = 48000;
      sampleInfo_.audioChannelCount = 2;
      sampleInfo_.audioBitRate = 96000;
      sampleInfo_.audioChannelLayout = OH_AudioChannelLayout::CH_LAYOUT_STEREO;
      sampleInfo_.audioMaxInputSize = sampleInfo_.audioSampleRate * 0.02 * sampleInfo_.audioChannelCount * sizeof(short);
  
      std::lock_guard<std::mutex> lock(mutex_);
  
      // Declare the audio and video encoder, audio capturer, and muxer class objects.
      audioEncoder_ = std::make_unique<AudioEncoder>();
      audioCapturer_ = std::make_unique<AudioCapturer>();
      videoEncoder_ = std::make_unique<VideoEncoder>();
      muxer_ = std::make_unique<Muxer>();
  
      // Create a muxer based on the file FD and initialize it.
      muxer_->Create(sampleInfo_.outputFd);
      muxer_->Config(sampleInfo_);
  
      // Create the audio and video encoder.
      CreateEncoder();
  
      // Initialize the audio capturer object.
      audioCapturer_->AudioCapturerInit(sampleInfo_, audioEncContext_);
      
      // ...
  }
  ```
  Create a muxer object.
  It is necessary to provide the file FD and the output format of the muxer, which is configured as MP4 format here.
  ```
  int32_t Muxer::Create(int32_t fd) {
      muxer_ = OH_AVMuxer_Create(fd, AV_OUTPUT_FORMAT_MPEG_4);
      return 0;
  }
  ```
  Set the configuration items of the muxer.
  Add a video track by calling **OH_AVFormat_CreateVideoFormat()** to create a video format.
  After the configuration is completed, call **OH_AVMuxer_Start()** to start encapsulating audio and video data.
  ```
  int32_t Muxer::Config(SampleInfo &sampleInfo) {
      // Create and add an audio track.
      OH_AVFormat *formatAudio = OH_AVFormat_CreateAudioFormat(sampleInfo.audioCodecMime.data(),
                                                               sampleInfo.audioSampleRate, sampleInfo.audioChannelCount);
      // Set parameters.
      OH_AVFormat_SetIntValue(formatAudio, OH_MD_KEY_PROFILE, AAC_PROFILE_LC);
  
      int32_t ret = OH_AVMuxer_AddTrack(muxer_, &audioTrackId_, formatAudio);
      OH_AVFormat_Destroy(formatAudio);
  
      // Create and add a video track.
      OH_AVFormat *formatVideo =
          OH_AVFormat_CreateVideoFormat(sampleInfo.videoCodecMime.data(), sampleInfo.videoWidth, sampleInfo.videoHeight);
      
      // Set parameters.
      OH_AVFormat_SetDoubleValue(formatVideo, OH_MD_KEY_FRAME_RATE, sampleInfo.frameRate);
      OH_AVFormat_SetIntValue(formatVideo, OH_MD_KEY_WIDTH, sampleInfo.videoWidth);
      OH_AVFormat_SetIntValue(formatVideo, OH_MD_KEY_HEIGHT, sampleInfo.videoHeight);
      OH_AVFormat_SetStringValue(formatVideo, OH_MD_KEY_CODEC_MIME, sampleInfo.videoCodecMime.data());
  
      ret = OH_AVMuxer_AddTrack(muxer_, &videoTrackId_, formatVideo);
      if (ret != AV_ERR_OK) {
          OH_LOG_ERROR(LOG_APP, "AddTrack failed");
      }
      OH_AVFormat_Destroy(formatVideo);
      formatVideo = nullptr;
      return ret;
  }
  ```
  Create an audio encoder.
  Create an audio encoder instance based on a MIME type.
  ```
  // Create an audio encoder.
  int32_t AudioEncoder::Create(const std::string &codecMime) {
      encoder_ = OH_AudioCodec_CreateByMime(codecMime.c_str(), true);
      return 0;
  }
  ```
  Configure the audio encoder.
  Write the configuration information to the **format**, and then configure the encoder by calling **OH_AudioCodec_Configure()**. Next, use the **OH_AudioCodec_RegisterCallback()** method to register the callback function. These callback functions are used to monitor codec operation errors, monitor codec stream changes, monitor codec input data requirements, and monitor output data generated by the codec. Note that the audio encoder does not currently support the callback for monitoring codec stream changes.
  ```
  int32_t AudioEncoder::Config(SampleInfo &sampleInfo, CodecUserData *codecUserData) {
      OH_AVFormat *format = OH_AVFormat_Create();
      if (format == nullptr) {
          OH_LOG_ERROR(LOG_APP, "AVFormat create failed");
      }
  
      // Set parameters.
      OH_AVFormat_SetIntValue(format, OH_MD_KEY_AUDIO_SAMPLE_FORMAT, sampleInfo.audioSampleFormat);
      OH_AVFormat_SetIntValue(format, OH_MD_KEY_AUD_CHANNEL_COUNT, sampleInfo.audioChannelCount);
      OH_AVFormat_SetIntValue(format, OH_MD_KEY_AUD_SAMPLE_RATE, sampleInfo.audioSampleRate);
      OH_AVFormat_SetLongValue(format, OH_MD_KEY_BITRATE, sampleInfo.audioBitRate);
      OH_AVFormat_SetLongValue(format, OH_MD_KEY_CHANNEL_LAYOUT, sampleInfo.audioChannelLayout);
      OH_AVFormat_SetIntValue(format, OH_MD_KEY_MAX_INPUT_SIZE, sampleInfo.audioMaxInputSize);
      int ret = OH_AudioCodec_Configure(encoder_, format);
      if (ret != AV_ERR_OK) {
          OH_LOG_ERROR(LOG_APP, "Config failed, ret: %{public}d", ret);
      }
      OH_AVFormat_Destroy(format);
      format = nullptr;
      
      // Set the audio encoder processing callback.
      OH_AudioCodec_RegisterCallback(encoder_,
                                     {AudioEncoder::OnCodecError, AudioEncoder::OnCodecFormatChange,
                                      AudioEncoder::OnNeedInputBuffer, AudioEncoder::OnNewOutputBuffer},
                                     codecUserData);
      // Prepare internal resources for the encoder. This API must be called after Configure API.
      ret = OH_AudioCodec_Prepare(encoder_);
      if (ret != AV_ERR_OK) {
          OH_LOG_ERROR(LOG_APP, "Prepare failed, ret: %{public}d", ret);
      }
      return 0;
  }
  ```
  Create a video encoder.
  Create a video encoder instance based on a MIME type.
  ```
  void VideoEncoder::Create(const std::string &videoCodecMime) {
      encoder_ = OH_VideoEncoder_CreateByMime(videoCodecMime.c_str());
  }
  ```
  Configure the video encoder.
  Same as the audio encoder configuration, write the configuration information into **format**, and then configure the encoder through the **OH_VideoEncoder_Configure()** API. Next, use the **OH_VideoEncoder_RegisterCallback()** method to register the callback function. These callback functions are used to monitor codec operation errors, monitor codec stream changes, monitor codec input data requirements, and monitor output data generated by the codec.
  ```
  int32_t VideoEncoder::Config(SampleInfo &sampleInfo, CodecUserData *codecUserData) {
      OH_AVFormat *format = OH_AVFormat_Create();
      
      // Set parameters.
      OH_AVFormat_SetIntValue(format, OH_MD_KEY_WIDTH, sampleInfo.videoWidth);
      OH_AVFormat_SetIntValue(format, OH_MD_KEY_HEIGHT, sampleInfo.videoHeight);
      OH_AVFormat_SetDoubleValue(format, OH_MD_KEY_FRAME_RATE, sampleInfo.frameRate);
      OH_AVFormat_SetIntValue(format, OH_MD_KEY_PIXEL_FORMAT, sampleInfo.pixelFormat);
      OH_AVFormat_SetIntValue(format, OH_MD_KEY_VIDEO_ENCODE_BITRATE_MODE, sampleInfo.bitrateMode);
      OH_AVFormat_SetLongValue(format, OH_MD_KEY_BITRATE, sampleInfo.bitrate);
      OH_AVFormat_SetIntValue(format, OH_MD_KEY_PROFILE, sampleInfo.hevcProfile);
  
      int ret = OH_VideoEncoder_Configure(encoder_, format);
      if (ret != AV_ERR_OK) {
          OH_LOG_ERROR(LOG_APP, "Config failed, ret: %{public}d", ret);
      }
      OH_AVFormat_Destroy(format);
      format = nullptr;
  
      // Obtain the Surface based on the video encoder.
      OH_VideoEncoder_GetSurface(encoder_, &sampleInfo.window);
  
      // Set the video encoder processing callback.
      OH_VideoEncoder_RegisterCallback(encoder_,
                                       {VideoEncoder::OnCodecError, VideoEncoder::OnCodecFormatChange,
                                        VideoEncoder::OnNeedInputBuffer, VideoEncoder::OnNewOutputBuffer},
                                       codecUserData);
      // Prepare internal resources for the encoder. This API must be called after Configure API.
      OH_VideoEncoder_Prepare(encoder_);
  
      return 0;
  }
  ```
3. Initialize the audio capturer.
  First, create an audio stream builder, then set the related values, and set callbacks for the input audio stream. The **OnReadData** callback function is used to read audio data. Then, create an audio stream instance based on the audio stream builder through the **OH_AudioStreamBuilder_GenerateCapturer()** method.
  ```
  // Initialize the audio capturer.
  void AudioCapturer::AudioCapturerInit(SampleInfo &sampleInfo, CodecUserData *audioEncContext)
  {
      AudioCapturerRelease();
  
      // Create a builder.
      OH_AudioStream_Type type = AUDIOSTREAM_TYPE_CAPTURER;
      OH_AudioStreamBuilder_Create(&builder_, type);
      // Set parameters and callbacks.
      OH_AudioStreamBuilder_SetSamplingRate(builder_, sampleInfo.audioSampleRate);
      OH_AudioStreamBuilder_SetChannelCount(builder_, sampleInfo.audioChannelCount);
      OH_AudioStreamBuilder_SetSampleFormat(builder_, AUDIOSTREAM_SAMPLE_S16LE);
      OH_AudioStreamBuilder_SetLatencyMode(builder_, AUDIOSTREAM_LATENCY_MODE_NORMAL);
      OH_AudioStreamBuilder_SetEncodingType(builder_, AUDIOSTREAM_ENCODING_TYPE_RAW);
      OH_AudioCapturer_Callbacks callbacks;
      callbacks.OH_AudioCapturer_OnReadData = AudioCapturerOnReadData;
      OH_AudioStreamBuilder_SetCapturerCallback(builder_, callbacks, audioEncContext);
      // Create an OH_AudioCapturer object.
      OH_AudioStreamBuilder_GenerateCapturer(builder_, &audioCapturer_);
  }
  ```
4. Initialize the video capturer.
  Similar to the preceding solution, first create an instance, and then configure related callback functions and parameters. Then, call the **OH_AVScreenCapture_Init()** method to initialize the video capturer.
  ```
  void CAVScreenCaptureToStream::StartScreenCapture(int32_t outputFd, int32_t videoWidth, int32_t videoHeight) {
      // ...
      
      if (g_avCapture != nullptr) {
          StopScreenCaptureRecording(g_avCapture);
      }
  
      // Create an instance.
      g_avCapture = OH_AVScreenCapture_Create();
      if (g_avCapture == nullptr) {
          OH_LOG_ERROR(LOG_APP, "create screen capture failed");
      }
      OH_LOG_INFO(LOG_APP, "ScreenCapture after create sc");
  
      // Set callbacks.
      OH_AVScreenCapture_SetErrorCallback(g_avCapture, OnErrorToStream, nullptr);
      OH_AVScreenCapture_SetStateCallback(g_avCapture, OnSurfaceStateChangeToStream, nullptr);
  
      OH_AVScreenCapture_SetCanvasRotation(g_avCapture, true);
  
      // Initialize configuration.
      OH_AVScreenCaptureConfig config_;
      SetConfigToStream(config_, videoWidth, videoHeight);
      int result = OH_AVScreenCapture_Init(g_avCapture, config_);
      if (result != AV_SCREEN_CAPTURE_ERR_OK) {
          OH_LOG_INFO(LOG_APP, "ScreenCapture OH_AVScreenCapture_Init failed %{public}d", result);
      }
      OH_LOG_INFO(LOG_APP, "ScreenCapture OH_AVScreenCapture_Init %{public}d", result);
  
      // ...
  }
  ```
5. Start screen recording through the **OH_AVScreenCapture_StartScreenCaptureWithSurface()** API.
  Start screen recording in surface mode. Specify surface mode and start screen recording by using the **OH_AVScreenCapture_StartScreenCaptureWithSurface()** method, and start the muxer at the same time.
  ```
  result = OH_AVScreenCapture_StartScreenCaptureWithSurface(g_avCapture, sampleInfo_.window);
  OH_LOG_INFO(LOG_APP, "OH_VideoEncoder_Start Started 2 %{public}d", result);
  if (result != AV_SCREEN_CAPTURE_ERR_OK) {
      OH_LOG_INFO(LOG_APP, "ScreenCapture Started failed %{public}d", result);
      OH_AVScreenCapture_Release(g_avCapture);
  }
  ```
6. Split the child threads for audio and video encoders and the muxer.
  Start the audio and video encoders and the muxer, and separate the data processing child threads of the audio and video encoders and the muxer for data processing. For details about the processing logic, see the sample code.
  ```
  // Enable the muxer.
  int32_t ret = muxer_->Start();
  // Enable the video encoder.
  ret = videoEncoder_->Start();
  
  // ...
  
  // Start the video output thread.
  encOutputThread_ = std::make_unique<std::thread>(&CAVScreenCaptureToStream::EncOutputThread, this);
  if (encOutputThread_ == nullptr) {
      StartRelease();
      return;
  }
  
  if (audioEncContext_) {
      // Enable the audio capturer.
      audioCapturer_->AudioCapturerStart();
  
      // Enable the audio encoder.
      audioEncoder_->Start();
          
      // ...
          
      // Start the audio input and output threads.
      audioEncInputThread_ = std::make_unique<std::thread>(&CAVScreenCaptureToStream::AudioEncInputThread, this);
      audioEncOutputThread_ = std::make_unique<std::thread>(&CAVScreenCaptureToStream::AudioEncOutputThread, this);
      if (audioEncInputThread_ == nullptr || audioEncOutputThread_ == nullptr) {
          StartRelease();
          return;
      }
  
      // Clear the playback cache queue.
      if (audioEncContext_ != nullptr) {
          audioEncContext_->ClearCache();
      }
  }
  ```
7. Stop screen recording and release resources.
  When the data is written, start the child thread to release related resources of the audio and video encoder and the muxer. When resources are released, call the **OH_AVScreenCapture_StopScreenRecording()** method to stop screen recording and release the **ScreenCapture** instance.
  ```
  // Stop screen recording.
  void CAVScreenCaptureToStream::StopScreenCapture() {
      int32_t ret = videoEncoder_->NotifyEndOfStream();
  
      // Wait for data writing.
      std::unique_lock<std::mutex> lock(mutex_);
      doneCond_.wait(lock);
      // Wait for resources release.
      if (releaseThread_ && releaseThread_->joinable()) {
          releaseThread_->join();
          releaseThread_.reset();
      }
      
      // ...
  
          // Stop screen recording.
          ret = OH_AVScreenCapture_StopScreenCapture(g_avCapture);
          if (ret != AV_SCREEN_CAPTURE_ERR_BASE) {
              OH_LOG_ERROR(LOG_APP, "StopScreenCapture OH_AVScreenCapture_StopScreenCapture Result: %{public}d", ret);
          } else {
              OH_LOG_INFO(LOG_APP, "StopScreenCapture OH_AVScreenCapture_StopScreenCapture");
          }
          // Release the instance.
          ret = OH_AVScreenCapture_Release(g_avCapture);
          if (ret != AV_SCREEN_CAPTURE_ERR_BASE) {
              OH_LOG_ERROR(LOG_APP, "StopScreenCapture OH_AVScreenCapture_Release: %{public}d", ret);
          } else {
              OH_LOG_INFO(LOG_APP, "OH_AVScreenCapture_Release success");
          }
          
          // ...
  }
  ```
  Release resources of the audio and video encoder and muxer.
  ```
  // Release the thread.
  void CAVScreenCaptureToStream::Release() {
      std::lock_guard<std::mutex> lock(mutex_);
      isStarted_ = false;
      // Video output thread.
      if (encOutputThread_ && encOutputThread_->joinable()) {
          encOutputThread_->join();
          encOutputThread_.reset();
      }
      // Audio input thread.
      if (audioEncInputThread_ && audioEncInputThread_->joinable()) {
          audioEncContext_->inputCond.notify_all();
          audioEncInputThread_->join();
          audioEncInputThread_.reset();
      }
      // Audio output thread.
      if (audioEncOutputThread_ && audioEncOutputThread_->joinable()) {
          audioEncContext_->outputCond.notify_all();
          audioEncOutputThread_->join();
          audioEncOutputThread_.reset();
      }
      
      // Release the muxer.
      if (muxer_ != nullptr) {
          muxer_->Release();
          muxer_.reset();
          OH_LOG_INFO(LOG_APP, "Muxer release successful");
      }
      // Release the encoder.
      if (videoEncoder_ != nullptr) {
          videoEncoder_->Stop();
          if (sampleInfo_.window != nullptr) {
              OH_NativeWindow_DestroyNativeWindow(sampleInfo_.window);
              sampleInfo_.window = nullptr;
          }
          videoEncoder_->Release();
          videoEncoder_.reset();
          OH_LOG_INFO(LOG_APP, "Video encoder release successful");
      }
      if (audioEncoder_ != nullptr) {
          audioEncoder_->Stop();
          audioEncoder_->Release();
          audioEncoder_.reset();
          OH_LOG_INFO(LOG_APP, "Audio encoder release successful");
      }
      
      // Free resources.
      if (audioCapturer_ != nullptr) {
          audioCapturer_->AudioCapturerRelease();
          audioCapturer_.reset();
          OH_LOG_INFO(LOG_APP, "Audio Capturer release successful");
      }
      if (audioEncContext_ != nullptr) {
          delete audioEncContext_;
          audioEncContext_ = nullptr;
      }
      if (videoEncContext_ != nullptr) {
          delete videoEncContext_;
          videoEncContext_ = nullptr;
      }
      doneCond_.notify_all();
      OH_LOG_INFO(LOG_APP, "Release successful");
  }
  ```
  Close the file on the ArkTS side.
  ```
  async releaseFD() {
    if (this.file?.fd != undefined && this.file.fd?.valueOf() > 0) {
      // Close the file.
      try {
        fileIo.close(this.file.fd);
      } catch (error) {
        let err = error as BusinessError;
        hilog.error(0x0000, 'testTag', `close fail. code = ${err.code}, message = ${err.message}`);
      }
    }
  }
  ```

**AVScreenCapture** cannot dynamically adjust parameters during screen recording. To dynamically adjust parameters, you can configure the encoder.

#### FAQs

#### How Do I Configure Internal and External Audio Recording?

The internal recording and the external recording are two different manners of recording. Internal recording uses the device's internal audio input port to record sound, while external recording records sound through an external microphone or other audio sources connected to the device.

The code for configuring internal and external recording is as follows:

**micCapInfo** corresponds to the external recording configuration, and **innerCapInfo** corresponds to the internal recording configuration.

```
void CAVScreenCaptureToFile::SetConfigAsFile(OH_AVScreenCaptureConfig &config, int32_t videoWidth,
                                             int32_t videoHeight) {
    // Audio configuration.
    OH_AudioCaptureInfo micCapInfo = {.audioSampleRate = 48000, .audioChannels = 2, .audioSource = OH_SOURCE_DEFAULT};
    OH_AudioCaptureInfo innerCapInfo = {.audioSampleRate = 48000, .audioChannels = 2, .audioSource = OH_ALL_PLAYBACK};
    OH_AudioEncInfo audioEncInfo = {.audioBitrate = 96000, .audioCodecformat = OH_AudioCodecFormat::OH_AAC_LC};
    OH_AudioInfo audioInfo = {.micCapInfo = micCapInfo, .innerCapInfo = innerCapInfo, .audioEncInfo = audioEncInfo};

    // Video configuration.
    OH_VideoCaptureInfo videoCapInfo = {
        .videoFrameWidth = videoWidth, .videoFrameHeight = videoHeight, .videoSource = OH_VIDEO_SOURCE_SURFACE_RGBA};
    OH_VideoEncInfo videoEncInfo = {
        .videoCodec = OH_VideoCodecFormat::OH_H264, .videoBitrate = 10000000, .videoFrameRate = 30};
    OH_VideoInfo videoInfo = {.videoCapInfo = videoCapInfo, .videoEncInfo = videoEncInfo};

    config = {
        .captureMode = OH_CAPTURE_HOME_SCREEN,
        .dataType = OH_ORIGINAL_STREAM,
        .audioInfo = audioInfo,
        .videoInfo = videoInfo,
        .recorderInfo = {},
    };
}
```

#### How Do I Reduce the Size of the Recorded File?

This can be achieved by modifying the video compression standard or reducing the frame rate of screen recording.

Do as follows:

- Replace H.264 (AVC) with H.265 (HEVC). The compression efficiency of H.265 (HEVC) is higher.
- Set the maximum frame rate to 30 by calling OH_AVScreenCapture_SetMaxVideoFrameRate() to reduce the recording frame rate.

#### How Do I Record Video or Audio Separately?

During screen recording, the configuration items related to [OH_AVScreenCaptureConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture-oh-avscreencaptureconfig) include the recording mode ([OH_CaptureMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h#oh_capturemode)), data format ([OH_DataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h#oh_datatype)), audio parameters ([OH_AudioInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture-oh-audioinfo)), video parameters ([OH_VideoInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture-oh-videoinfo)), and recording file parameters ([OH_RecorderInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture-oh-recorderinfo)).

These include audio recording parameters and video recording parameters. For audio-only recording, simply configure **OH_AudioInfo**. For video-only recording, simply configure **OH_VideoInfo**.

#### Sample Code

- Screen Recording Based on AVScreenCapture
