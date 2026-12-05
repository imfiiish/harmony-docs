---
title: "Decoded Video Playback Control in Surface Mode"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-decoding-play-remote
fileName: video-decoding-play-remote
lang: en
section: "Guides and API references > Guides > Media > AVCodec Kit > Audio and Video Codec Development Practices"
updated: "2026-12-02 11:47:31"
---
# Decoded Video Playback Control in Surface Mode

#### Overview

When developing apps such as movies, conferences, and live broadcast, you usually need to use the video decoding capability to implement high-performance playback and video processing.

In this document, the video playback control is implemented by using the decoding capability in [surface mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-decoding#surface-mode). In surface mode, [NativeWindow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativewindow) is used to transfer output data during video decoding and directly connect to the **XComponent** component to implement video playback. Compared with the [buffer mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-decoding#buffer-mode), you do not need to connect the decoded video data to the playback component. For details, see [Video Decoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-decoding).

Before reading this document, you are advised to understand related knowledge about [audio and video encoding and decoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-video-codec). In addition, it is recommended that the SDK version in the IDE environment be 6.0.2\ (22) or later.

This document covers the following content:

- Video Playback: Decodes a video in surface mode and plays it.
- Full-Screen Playback: Plays a video in full screen on the device.
- Pause and Resume: Pauses or resumes video playback.
- Seeking to the Playback Position: Seeks to another progress during video playback.
- Loop: Plays the same video cyclically.
- Playback at Speed: Adjusts the video playback speed.
- Switching Videos for Playback: Switches to another video during playback.

#### Video Playback

#### Scenario

Video decoding and playback is to restore the compressed data in a video file to a visible image through decoding and render the image for display. Video decoding is commonly used for high definition (HD) playback and low-latency playback. It is also the basis for video editing and playback (such as adding filters and watermarks), real-time scrolling comment overlay, and advanced color processing. Compared with using AVPlayer for playback ([Basic Playback Controls with AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-avplayer-basic-control)), decoding and playback support more video formats and image processing capabilities.

#### How to Implement

The video decoding and playback in surface mode are implemented by calling the capabilities of the AVCodec module. The process of demuxing a video file and decoding video and audio data for display and playback is as follows:

1. After a video is selected and played, use the video file to initialize the demuxer.
2. Obtains **NativeWindow** returned in the **OnSurfaceCreate** callback during XComponent initialization.
3. Initialize the decoder, set parameters such as **NativeWindow**, and start the decoder.
4. Create the decoding input and output child threads to start the decoding and playback process.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/h8UAzrtHR_25B9VgzmfbJg/en-us_image_0000002800110008.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=56D65D6DC333F15A73753016957A36A7A4C4655E0B90ECA894C1D35078711EEF)
5. The input child thread obtains the available AVBuffer by using the **OnNeedInputBuffer** asynchronous callback function in [OH_AVCodecCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-codecbase-oh-avcodeccallback), reads video data from the demuxer, and submits the data to the decoder. In this way, the video data to be decoded is input to the decoder.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/xciHZYH1QLW4hLPn_VSbOQ/en-us_image_0000002828549903.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=649E037F92E7FC7F0A1E4E3B574AA27118DD0BD0896B32CCDB2D76880569013E)
6. The decoding output child thread obtains the decoded frame data through **OnNeedOutputBuffer**, performs [audio and video synchronization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-video-synchronization), and instructs the decoder to complete rendering on the surface.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/XuAhGKnJSneh-leToBgnxQ/en-us_image_0000002828669831.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1615347A23A80160B9425C87F3928D20F94D69FF7137FF7E52416448CA55658)

#### How to Develop

1. Create decoding resources such as the demuxer and decoder.
  ```
  int32_t Player::Init(SampleInfo &info)
  {
      // ...
      // Create decode sources pointer.
      videoDecoder_ = std::make_unique<VideoDecoder>();
      audioDecoder_ = std::make_unique<AudioDecoder>();
      demuxer_ = std::make_unique<Demuxer>();
  
      // Create demuxer by video info.
      int32_t ret = demuxer_->Create(videoInfo_);
      CHECK_AND_RETURN_RET_LOG(ret == MEDIA_ERR_OK, ret, "Create demuxer failed");
      // Create and Configure audio ande video decoder.
      ret = CreateAudioDecoder();
      CHECK_AND_RETURN_RET_LOG(ret == MEDIA_ERR_OK, ret, "Create audio decoder failed");
      ret = CreateVideoDecoder();
      CHECK_AND_RETURN_RET_LOG(ret == MEDIA_ERR_OK, ret, "Create video decoder failed");
      // ...
  }
  ```
2. Set decoding parameters based on video information. The following uses video parameters as an example.
  ```
  int32_t Player::CreateVideoDecoder()
  {
      // Create decoder by system mime.
      int32_t ret = videoDecoder_->Create(videoInfo_.videoInfo.videoCodecMime);
      CHECK_AND_RETURN_RET_LOG(ret == MEDIA_ERR_OK, MEDIA_ERR_ERROR, "Create video decoder failed, mime:%{public}s",
                               videoInfo_.videoInfo.videoCodecMime.c_str());
      videoDecContext_ = new CodecUserData;
      // Configure nativeWindow and video info to decoder.
      videoInfo_.videoInfo.window = XComponentManager::GetInstance()->nativeWindow_;
      ret = videoDecoder_->Config(videoInfo_, videoDecContext_);
      CHECK_AND_RETURN_RET_LOG(ret == MEDIA_ERR_OK, ret, "Video Decoder config failed");
      return MEDIA_ERR_OK;
  }
  ```
3. Start the decoder, create decoding input and output child threads, and start to decode the video.
  ```
  int32_t Player::Start()
  {
      // ...
      if (videoDecContext_) {
          // Start the video decoder.
          ret = videoDecoder_->Start();
          CHECK_AND_RETURN_RET_LOG(ret == MEDIA_ERR_OK, ret, "Video Decoder start failed");
          // Set start state.
          isStarted_ = true;
          isPause_ = false;
          // Create video decode input and output sub thread.
          videoDecInputThread_ = std::make_unique<std::thread>(&Player::VideoDecInputThread, this);
          videoDecOutputThread_ = std::make_unique<std::thread>(&Player::VideoDecOutputThread, this);
          // ...
      }
      // ...
  }
  ```
4. Use the input child thread to read data from the demuxer and send the data to the decoder for decoding.
  ```
  void Player::VideoDecInputThread()
  {
      while (isDecoding_) {
          // ...
          // Get AVBuffer and maintain the queue.
          CodecBufferInfo bufferInfo = videoDecContext_->inputBufferInfoQueue.front();
          videoDecContext_->inputBufferInfoQueue.pop();
          videoDecContext_->inputFrameCount++;
          // ...
          // read sample from demuxer.
          int32_t ret = demuxer_->ReadSample(demuxer_->GetVideoTrackId(),
                                             reinterpret_cast<OH_AVBuffer *>(bufferInfo.buffer), bufferInfo.attr);
          CHECK_AND_BREAK_LOG(ret == MEDIA_ERR_OK, "ReadSample failed, thread out");
          // ...
          // push the buffer to the decoder.
          ret = videoDecoder_->PushInputBuffer(bufferInfo);
          CHECK_AND_BREAK_LOG(ret == MEDIA_ERR_OK, "Push data failed, thread out");
      }
      MEDIA_LOGI("VideoDecInputThread out.");
  }
  ```
5. Use the output child thread to obtain the decoded frame data from the decoder, processes the data, and sends the data for display.
  ```
  void Player::VideoDecOutputThread()
  {
      videoInfo_.videoInfo.frameInterval = MICROSECOND / videoInfo_.videoInfo.frameRate;
      while (isDecoding_) {
          // ...
  
          CodecBufferInfo bufferInfo = GetBufferInfo();
          // ...
          // Notify the suface to render the data and release it.
          lastPushTime = std::chrono::system_clock::now();
          ret = videoDecoder_->RenderOutputBuffer(bufferInfo.bufferIndex, !dropFrame);
          CHECK_AND_BREAK_LOG(ret == MEDIA_ERR_OK, "Decoder output thread out");
      }
      // ...
  }
  ```
6. Call [OH_VideoDecoder_RenderOutputBufferAtTime()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-videodecoder-h#oh_videodecoder_renderoutputbufferattime) to instruct the decoder to complete rendering on the output surface within the specified time.
  ```
  int32_t VideoDecoder::RenderOutputBuffer(uint32_t bufferIndex, bool render)
  {
      CHECK_AND_RETURN_RET_LOG(decoder_ != nullptr, MEDIA_ERR_ERROR, "Decoder is null");
      int32_t ret = MEDIA_ERR_OK;
      // Check if render.
      if (render) {
          // Get timestamp for render time.
          int64_t renderTimestamp = std::chrono::duration_cast<std::chrono::nanoseconds>(
              std::chrono::high_resolution_clock::now().time_since_epoch()).count();
          // Notify video decode to render by surface.
          ret = OH_VideoDecoder_RenderOutputBufferAtTime(decoder_, bufferIndex, renderTimestamp);
      } else {
          // Free buffer that does not need to be rendered.
          ret = OH_VideoDecoder_FreeOutputBuffer(decoder_, bufferIndex);
      }
      CHECK_AND_RETURN_RET_LOG(ret == AV_ERR_OK, MEDIA_ERR_ERROR, "Render output data failed, RET = %{public}d", ret);
      return MEDIA_ERR_OK;
  }
  ```

#### Full-Screen Playback

#### Scenario

When a video is played in full-screen mode, only the video feed and controls are displayed on the app page, and other components are hidden. Videos are usually displayed in landscape mode, providing immersive playback experience.

#### How to Implement

The full-screen playback is implemented by the UI. The process is as follows:

1. After being switched to the full-screen mode, the app updates the corresponding state variable.
2. The **@Watch** listening method of this state variable sets the window rotation mode and immersive layout based on the current state.
3. The sizes and positions of UI components are adjusted to implement the full-screen layout.
  On the native side, you can use [OH_NativeWindow_NativeWindowSetScalingModeV2()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-external-window-h#oh_nativewindow_nativewindowsetscalingmodev2) to set the image rendering and scaling mode of XComponent. You can set the [OHScalingModeV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-external-window-h#ohscalingmodev2) parameter to scale the image based on the video ratio or scale the image to match the video window size.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/lXQqst1WRFu8nDVeCScFHA/en-us_image_0000002800269946.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDB722A9E3FB2146117EFC774603AA0419F947F3BC5EF5D61E34F114456445FC)

#### How to Develop

1. Define a full-screen state variable and bind a listening method.
  ```
  // The horizontal full-screen playback state flag.
  @Watch('fullScreenSet') @Link isFullScreen: boolean;
  ```
2. After the state variable changes, use the bound listening method to set the window attributes based on the current state.
  ```
  fullScreenSet() {
    // Change window orientation and layout when setting full screen.
    window.getLastWindow(this.getUIContext().getHostContext()).then((topWindow) => {
      topWindow.setPreferredOrientation(this.isFullScreen ?
        window.Orientation.AUTO_ROTATION_LANDSCAPE : window.Orientation.PORTRAIT).catch((error: BusinessError) => {
        hilog.error(DOMAIN, TAG, `Failed to setPreferredOrientation. Cause: ${error.code}, message: ${error.message}`);
      });
      topWindow.setWindowLayoutFullScreen(this.isFullScreen ? true : false).catch((error: BusinessError) => {
        hilog.error(DOMAIN, TAG,
          `Failed to setWindowLayoutFullScreen. Cause: ${error.code}, message: ${error.message}`);
      });
    }).catch((error: BusinessError) => {
      hilog.error(DOMAIN, TAG, `Failed to getLastWindow. Cause: ${error.code}, message: ${error.message}`);
    });
  }
  ```
3. Take the **XComponent** component as an example. The component height is adjusted based on the state variable to implement full-screen playback.
  ```
  XComponent({
    id: 'playerXC',
    type: XComponentType.SURFACE,
    libraryname: 'player'
  })
    .width(WIDTH_SIZE)
    .height(this.isFullScreen ? NORMAL_SIZE : FULL_SIZE)
  ```

#### Pause and Resume

#### Scenario

Pausing and resuming playback are common scenarios in video playback. If you pause playback, the video feed stops changing, and the internal decoder stops decoding data and rendering images. Resuming the playback is to resume the decoding process of the decoder and continue the video playback.

#### How to Implement

Pausing playback is implemented by blocking the input and output child threads. After blocking, the input child thread stops submitting data to the decoder, and the output child thread stops providing video frame data to the surface. In this way, the playback is paused. Resuming the playback is to cancel the blocking state of the input and output child threads to restore the playback state.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/kSzWgj_kRgGLkfGeLLnPww/en-us_image_0000002800110010.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=E03255AB88A80BC1E81D7F46D359FA7234C2AEAC1FB8C9688A59414EA3F74E99)

#### How to Develop

1. Both the decoding input and output child threads perform the condition variable **wait** operation and determine whether the operation is suspended.
  ```
  // Use condition to wait for decoder requests for data.
  std::unique_lock<std::mutex> lock(videoDecContext_->inputMutex);
  videoDecContext_->inputCond.wait(
      lock, [this]() { return !isPause_ && (!isStarted_ || !videoDecContext_->inputBufferInfoQueue.empty()); });
  ```
2. When the playback is paused, the application sets the pause state synchronously and stops the audio playback.
  ```
  int32_t Player::Pause()
  {
      CHECK_AND_RETURN_RET_LOG(isStarted_, MEDIA_ERR_ERROR, "player do not start!");
      // Set pause state.
      isPause_.store(true);
      // if the audio render, pause it.
      if (audioRenderer_) {
          OH_AudioRenderer_Pause(audioRenderer_);
      }
      return MEDIA_ERR_OK;
  }
  ```
3. Resuming playback cancels the pause state, wakes up the child thread waiting on the condition variable, and resumes playing the audio.
  ```
  int32_t Player::Resume()
  {
      CHECK_AND_RETURN_RET_LOG(isStarted_, MEDIA_ERR_ERROR, "player do not start!");
      isPause_.store(false); // Cancel the pause state.
      // Notify the thread to continue work.
      if (videoDecContext_) {
          videoDecContext_->inputCond.notify_all();
          videoDecContext_->outputCond.notify_all();
      }
      if (audioDecContext_) {
          audioDecContext_->inputCond.notify_all();
          audioDecContext_->outputCond.notify_all();
      }
      if (audioRenderer_) {
          OH_AudioRenderer_Start(audioRenderer_); // if need audio to play, continue.
      }
      return MEDIA_ERR_OK;
  }
  ```

#### Seeking to the Playback Position

#### Scenario

Seeking to the playback position refers to the process of seeking to another position on the progress bar during continuous video playback. During the seeking, the decoder clears the current cache data and reads data again at the playback position for decoding.

#### How to Implement

The seeking is implemented by using the seeking feature of the demuxer. The procedure is as follows:

1. Use [OH_AVDemuxer_SeekToTime()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avdemuxer-h#oh_avdemuxer_seektotime) of the demuxer to seek to the previous key frame at a specified time.
  - Key frame (I frame): It is an important part of video encoding. It is a complete image frame and can be decoded independently. In addition to I-frame, there is a forward predictive frame (P-frame) and a bidirectional prediction frame (B-frame).
  - Forward predictive frame (P-frame): An image is generated based on a previous I-frame or P-frame, and a change amount compared with a previous frame is stored.
  - Bidirectional prediction frame (B-frame): A graph is generated by referring to I-frame or P-frame before and after the bidirectional prediction frame, and a change amount compared with a previous frame and a next frame is stored.
2. Block the decoding input and output child threads and suspend decoding.
3. Clear the data to be sent to the decoder and the decoded data to be sent for display.
4. Use [OH_VideoDecoder_Flush()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-videodecoder-h#oh_videodecoder_flush) for video decoding and [OH_AudioCodec_Flush()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-audiocodec-h#oh_audiocodec_flush) for audio decoding to clear the input and output data cached in the encoder.
5. Cancel the blocking of the decoding child thread and decode and play the video again at the specified position.

In addition to seeking to the previous key frame at a specified time, you can also select another seeking mode (for example, seeking to the next key frame). For details, see [OH_AVSeekMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-base-h#oh_avseekmode).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/NQdqCH8LSsGJzE9wapcp2Q/en-us_image_0000002828549905.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D15304895878C19EB3AFA4D34CECB0CAD085A74072DC1C866F6DC02AD235465)

#### How to Develop

1. The demuxer seeks to the previous key frame at a specified time point.
  ```
  int32_t Demuxer::Seek(int64_t position)
  {
      // Select video track.
      int32_t ret = OH_AVDemuxer_SelectTrackByID(demuxer_, videoTrackId_);
      CHECK_AND_RETURN_RET_LOG(ret == AV_ERR_OK, MEDIA_ERR_ERROR, "SelectTrackByID failed");
      MEDIA_LOGI("Seek to %{public}" PRId64, position);
      // Call the system function to seek to destination.
      ret = OH_AVDemuxer_SeekToTime(demuxer_, position, SEEK_MODE_PREVIOUS_SYNC);
      CHECK_AND_RETURN_RET_LOG(ret == AV_ERR_OK, MEDIA_ERR_ERROR, "Seek failed");
      return MEDIA_ERR_OK;
  }
  ```
2. Refresh the decoder, clear the buffer, and then decode and play the video.
  ```
  int32_t Player::Seek(int64_t desTime)
  {
      isReadRenderTime_.store(false);
      // ...
      if (videoDecoder_) {
          // Flush decoder, clear cache.
          videoDecContext_->isFlushing.store(true);
          videoDecContext_->ClearQueue();
          ret = videoDecoder_->Flush(videoDecContext_);
          CHECK_AND_RETURN_RET_LOG(ret == MEDIA_ERR_OK, MEDIA_ERR_ERROR, "video seek video flush failed");
          videoDecContext_->isFlushing.store(false);
          // Restart the decoder.
          ret = videoDecoder_->Start();
          CHECK_AND_RETURN_RET_LOG(ret == MEDIA_ERR_OK, MEDIA_ERR_ERROR, "video seek start videoDecoder failed");
      }
      // ...
  }
  ```
3. After the video decoder is flushed, the PPS/SPS information needs to be transferred again. The first data item read by the demuxer after the seeking operation contains the PPS/SPS information. Therefore, the PPS/SPS information needs to be transferred to the decoder.
  ```
  // read sample from demuxer.
  int32_t ret = demuxer_->ReadSample(demuxer_->GetVideoTrackId(),
                                     reinterpret_cast<OH_AVBuffer *>(bufferInfo.buffer), bufferInfo.attr);
  CHECK_AND_BREAK_LOG(ret == MEDIA_ERR_OK, "ReadSample failed, thread out");
  // ...
  // push the buffer to the decoder.
  ret = videoDecoder_->PushInputBuffer(bufferInfo);
  CHECK_AND_BREAK_LOG(ret == MEDIA_ERR_OK, "Push data failed, thread out");
  ```
  PPS: picture parameter set, containing common encoding parameters of one or more frames.
  SPS: sequence parameter set, containing global information of an entire video sequence. The information remains unchanged during the entire sequence playback, and the decoder needs to use the information for initialization.

#### Loop

#### Scenario

Looping playback indicates that a video is played back to the beginning after the current video is played. In this way, the same video is played continuously.

#### How to Implement

Looping playback starts from the first frame after the last frame is played. The process is as follows:

1. When the OH_AVCodecBufferFlags of the AVBuffer obtained by the input child thread from the demuxer is AVCODEC_BUFFER_FLAGS_EOS, the buffer data is the end frame.
2. Use the demuxer to seek to the first frame, that is, the time point 0.
3. Obtain the first frame data from the demuxer to implement looping playback.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/oLfJ3_LtRGu_y_X-lpxExg/en-us_image_0000002828669833.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B5E418B7FE0488493615E3CD6C645480052BBB5262BC2A95BF4999352001E01)

#### How to Develop

1. After obtaining the video end frame from the demuxer, the decoding input child thread seeks to the first frame for decoding.
  ```
  // read sample from demuxer.
  int32_t ret = demuxer_->ReadSample(demuxer_->GetVideoTrackId(),
                                     reinterpret_cast<OH_AVBuffer *>(bufferInfo.buffer), bufferInfo.attr);
  CHECK_AND_BREAK_LOG(ret == MEDIA_ERR_OK, "ReadSample failed, thread out");
  // Check if the buffer flag include eos.
  if (bufferInfo.attr.flags & AVCODEC_BUFFER_FLAGS_EOS) {
      while (!isAudioWaitSeek_.load()) {
          std::this_thread::sleep_for(std::chrono::microseconds(WAIT_TIME));
      }
      ret = demuxer_->Seek(0); // Seek to the first frame.
      CHECK_AND_BREAK_LOG(ret == MEDIA_ERR_OK, "Loop failed, thread out");
      // Read first frame data from demuxer.
      ret = demuxer_->ReadSample(demuxer_->GetVideoTrackId(), reinterpret_cast<OH_AVBuffer *>(bufferInfo.buffer),
                                 bufferInfo.attr);
      CHECK_AND_BREAK_LOG(ret == MEDIA_ERR_OK, "ReadSample failed, thread out");
  }
  ```
2. After the audio end frame is obtained, wait until the video decoder completes frame deframing and read the first frame again.
  ```
  // Read sample from demuxer.
  int32_t ret = demuxer_->ReadSample(demuxer_->GetAudioTrackId(),
                                     reinterpret_cast<OH_AVBuffer *>(bufferInfo.buffer), bufferInfo.attr);
  CHECK_AND_BREAK_LOG(ret == MEDIA_ERR_OK, "ReadSample failed, thread out");
  // Check if the buffer flag include eos.
  while (bufferInfo.attr.flags & AVCODEC_BUFFER_FLAGS_EOS) {
      // Wait the video thread seek to first frame.
      std::unique_lock<std::mutex> lock(audioDecContext_->endMutex);
      isAudioWaitSeek_.store(true);
      audioDecContext_->endCond.wait(lock);
      int32_t ret = demuxer_->ReadSample(demuxer_->GetAudioTrackId(),
                                         reinterpret_cast<OH_AVBuffer *>(bufferInfo.buffer), bufferInfo.attr);
      CHECK_AND_BREAK_LOG(ret == MEDIA_ERR_OK, "ReadSample failed, thread out");
  }
  isAudioWaitSeek_.store(false);
  ```

#### Playback at Speed

#### Scenario

In the decoding and playing logic, the speed feature is usually implemented based on the rendering logic of the decoding data output module. Compared with the speed feature of the player, the custom solution based on underlying decoding supports more refined speed control (for example, 0.1x speed fine-tuning) to meet different application scenarios.

#### How to Implement

Set the audio playback speed. After the audio frame rendering speed changes, the video frame is traced based on the [audio and video synchronization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-video-synchronization) to achieve playback at speed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/-4Od7lIhQMCHO1QXl36LGQ/en-us_image_0000002800269948.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=96EAEF064BA1E036BA10B1FB19957EAA2E4A6551E274400F652DD6D5F7E39A10)

#### How to Develop

1. Set the audio playback speed and transfer the speed to the video decoding module by assigning a value.
  ```
  void Player::SetSpeed(float speed)
  {
      // ...
      // Set audio play speed.
      OH_AudioRenderer_SetSpeed(audioRenderer_, speed);
      // Set speed value for sub thread.
      speed_ = speed;
      audioDecContext_->speed = speed;
  }
  ```
2. The output child thread performs frame tracing by synchronizing audio and video. For details, see [How to Develop](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-video-synchronization#how-to-develop) in audio and video synchronization.
  ```
  // video buffer is too late, drop it
  if (waitTimeUs < WAIT_TIME_US_THRESHOLD_WARNING) {
      dropFrame = true;
      MEDIA_LOGW("VD buffer is too late");
  } else {
      MEDIA_LOGW("VD buffer is too early waitTimeUs: %{public}ld", waitTimeUs);
      // [0, ), render it with waitTimeUs, max 1s
      // [-40,0), render it
      if (waitTimeUs > WAIT_TIME_US_THRESHOLD) {
          waitTimeUs = WAIT_TIME_US_THRESHOLD;
      }
      // per frame render time reduced by 33ms
      if (waitTimeUs > videoInfo_.videoInfo.frameInterval + PER_SINK_TIME_THRESHOLD) {
          waitTimeUs = videoInfo_.videoInfo.frameInterval + PER_SINK_TIME_THRESHOLD;
          MEDIA_LOGW("VD buffer is too early and reduced 33ms, waitTimeUs: %{public}ld", waitTimeUs);
      }
  }
  if (waitTimeUs > 0) {
      std::this_thread::sleep_for(std::chrono::microseconds(waitTimeUs));
  }
  ```

#### Switching Videos for Playback

#### Scenario

Video switching is a common interaction manner in a video playing scenario. After the video is switched, the decoding process and playback of the current video are ended, and the new video is used for decoding and playback.

#### How to Implement

To switch the video playback, you need to release the decoding resources of the current video and then use the new video for re-initialization. The details are as follows:

1. Set the end state, end the decoding input and output child threads, and stop the decoding for the current video.
2. Release the decoding resources of the current video, including the decoder and demuxer.
3. Use the new video to re-create decoding resources and decoding child threads. For details, see How to Implement in the video playback section.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/cmrRD7JrSDe7ALnWhJyhKA/en-us_image_0000002800110012.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=C316606FADC042F695140CC65D6536AA3D040881726BED093420AF9CFF15DCF3)

#### How to Develop

1. Release resources such as the decoder and child threads of the current video.
  ```
  void Player::Release()
  {
      // ...
      // Notify the sub thread continue and over.
      if (videoDecContext_) {
          videoDecContext_->inputCond.notify_all();
          videoDecContext_->outputCond.notify_all();
      }
      // ...
      ReleaseThread();
      currentRenderTime_.store(0);
      
      if (audioRenderer_ != nullptr) {
          OH_AudioRenderer_Release(audioRenderer_);
          audioRenderer_ = nullptr;
      }
      // Release decode resoure.
      if (demuxer_ != nullptr) {
          demuxer_->Release();
          demuxer_.reset();
      }
      if (videoDecoder_ != nullptr) {
          videoDecoder_->Release();
          videoDecoder_.reset();
      }
      // ...
  }
  ```
2. After the release is complete, create resources based on the new video. For details, see [How to Develop](#how-to-develop) in the video playback section.

#### Sample Code

[Video Playback Control in Surface Mode](https://gitcode.com/HarmonyOS_Samples/DecodePlayControl)
