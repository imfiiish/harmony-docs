---
title: "HDR Vivid Video Playback and Recording"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdr-vivid-video-play-recording
fileName: hdr-vivid-video-play-recording
lang: en
section: "Guides and API references > Guides > Media > AVCodec Kit > Audio and Video Codec Development Practices"
updated: "2026-12-02 11:47:40"
---
# HDR Vivid Video Playback and Recording

#### Overview

HDR Vivid is a high dynamic range video technology standard. It aims to provide richer colors, higher brightness, and deeper contrast, bringing a more realistic visual experience to viewers. Compared with traditional standard dynamic range (SDR) videos, HDR Vivid videos can display a wider brightness range and more delicate color gradations, making the picture more vivid and realistic. It is affected by factors such as brightness, contrast, color depth, and color gamut. It is an image processing technology that improves image brightness and contrast. The technical features and advantages are as follows:

- High Dynamic Range: With a wider color gamut and higher dynamic range, HDR Vivid enables images to contain more details and color gradations. Compared with traditional SDR, the highlight brightness of HDR Vivid is 40 times that of SDR. It can simultaneously display deeper black and brighter white, making details in both bright and dark areas of the image clearer.
- Rich Color: HDR Vivid supports 10-bit/12-bit color depth, enabling smoother color transitions and more delicate color performance. Its color gamut coverage is increased by 70% compared with the BT.709 standard. A larger color gamut indicates more colors that can be displayed. HDR Vivid can thus present more authentic colors, providing users with a richer visual experience.
- Intelligent Optimization: As a dynamic HDR standard, HDR Vivid can dynamically optimize image brightness, contrast and color frame by frame according to the display hardware and video scene. HDR Vivid uses dynamic metadata and an intelligent mapping engine to map the master color volume to the display device. This mapping enables the creator's intent to be retained on different display devices and presents the optimal image quality, resolving the loss of color information and brightness details that occurs in traditional production and display processes.

This document provides the following scenarios based on different system capabilities:

- HDR Vivid Video Playback Using AVPlayer
- HDR Vivid Video Playback Using AVCodec
- HDR Vivid Video Recording Using AVRecorder
- HDR Vivid Video Recording Using AVCodec

#### HDR Vivid Video Playback Using AVPlayer

#### How to Implement

[AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) provides comprehensive and integrated playback capabilities. The application only needs to provide the streaming media source and does not need to parse or decode data.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/74TGK2IaTFicWvYfXV9cOQ/en-us_image_0000002800269954.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=35A7C28EA2DFDF81DFF2A483912CFC1C2ADB78681FEB54174E9873A9EDCB0AE5)

#### How to Develop

For details, see [Basic Playback Controls with AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-avplayer-basic-control).

#### HDR Vivid Video Playback Using AVCodec

#### How to Implement

The native APIs for [video decoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-decoding) in the AVCodec module can be used for video decoding. The decoded YUV image data is returned to the application through the callback API, and the application controls the display.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/2UmkTaU9RzGRVpfQ8u9H1Q/en-us_image_0000002800110018.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E6DF1A1A5BE2121468867B446881A71AF3DA8ABF81A0405C7C1F7C579F1B554)

#### How to Develop

Use the system decoder AVCodec. The development procedure is as follows (for details, see [HDR Vivid Video Playback](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdr-vivid-video-player)):

1. Call [OH_VideoDecoder_CreateByMime()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-videodecoder-h#oh_videodecoder_createbymime) to create a decoder instance object in HEVC format. To decode the HDR Vivid video, set **MimeType** to **H265** (that is, *OH_AVCODEC_MIMETYPE_VIDEO_HEVC*).
  ```
  int32_t VideoDecoder::Create(const std::string &videoCodecMime) {
      decoder_ = OH_VideoDecoder_CreateByMime(videoCodecMime.c_str());
      CHECK_AND_RETURN_RET_LOG(decoder_ != nullptr, AVCODEC_SAMPLE_ERR_ERROR, "Create failed");
      return AVCODEC_SAMPLE_ERR_OK;
  }
  ```
2. Call [OH_VideoDecoder_RegisterCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-videodecoder-h#oh_videodecoder_registercallback) to set the callback function.
  ```
  int32_t VideoDecoder::SetCallback(CodecUserData *codecUserData) {
      int32_t ret = AV_ERR_OK;
      ret = OH_VideoDecoder_RegisterCallback(decoder_,
                                             {SampleCallback::OnCodecError, SampleCallback::OnCodecFormatChange,
                                              SampleCallback::OnNeedInputBuffer, SampleCallback::OnNewOutputBuffer},
                                             codecUserData);
      CHECK_AND_RETURN_RET_LOG(ret == AV_ERR_OK, AVCODEC_SAMPLE_ERR_ERROR, "Set callback failed, ret: %{public}d", ret);
  
      return AVCODEC_SAMPLE_ERR_OK;
  }
  ```
3. Call [OH_VideoDecoder_Configure()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-videodecoder-h#oh_videodecoder_configure) to configure the decoder.
  ```
  int32_t VideoDecoder::Configure(const SampleInfo &sampleInfo) {
      // ...
      int ret = OH_VideoDecoder_Configure(decoder_, format);
      // ...
  }
  ```
4. Obtain the **window** parameter from the [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) component, set the surface, and call [OH_VideoDecoder_Prepare()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-videodecoder-h#oh_videodecoder_prepare) to make the decoder ready.
  ```
  int32_t VideoDecoder::Config(const SampleInfo &sampleInfo, CodecUserData *codecUserData) {
      // ...
      if (sampleInfo.window != nullptr) {
          int ret = OH_VideoDecoder_SetSurface(decoder_, sampleInfo.window);
          CHECK_AND_RETURN_RET_LOG(ret == AV_ERR_OK && sampleInfo.window, AVCODEC_SAMPLE_ERR_ERROR,
                                   "Set surface failed, ret: %{public}d", ret);
      }
      
      // ...
  
      {
          int ret = OH_VideoDecoder_Prepare(decoder_);
          CHECK_AND_RETURN_RET_LOG(ret == AV_ERR_OK, AVCODEC_SAMPLE_ERR_ERROR, "Prepare failed, ret: %{public}d", ret);
      }
  
      return AVCODEC_SAMPLE_ERR_OK;
  }
  ```
5. Call [OH_VideoDecoder_Start()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-videodecoder-h#oh_videodecoder_start) to start the decoder.
  ```
  int32_t VideoDecoder::Start() {
      CHECK_AND_RETURN_RET_LOG(decoder_ != nullptr, AVCODEC_SAMPLE_ERR_ERROR, "Decoder is null");
  
      int ret = OH_VideoDecoder_Start(decoder_);
      CHECK_AND_RETURN_RET_LOG(ret == AV_ERR_OK, AVCODEC_SAMPLE_ERR_ERROR, "Start failed, ret: %{public}d", ret);
      return AVCODEC_SAMPLE_ERR_OK;
  }
  ```
6. Call [OH_VideoDecoder_PushInputBuffer()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-videodecoder-h#oh_videodecoder_pushinputbuffer) to write the decoding stream.
  ```
  int32_t VideoDecoder::PushInputBuffer(CodecBufferInfo &info) {
      CHECK_AND_RETURN_RET_LOG(decoder_ != nullptr, AVCODEC_SAMPLE_ERR_ERROR, "Decoder is null");
      int32_t ret = OH_VideoDecoder_PushInputBuffer(decoder_, info.bufferIndex);
      CHECK_AND_RETURN_RET_LOG(ret == AV_ERR_OK, AVCODEC_SAMPLE_ERR_ERROR, "Push input data failed");
      return AVCODEC_SAMPLE_ERR_OK;
  }
  ```
7. Call [OH_VideoDecoder_RenderOutputBuffer()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-videodecoder-h#oh_videodecoder_renderoutputbuffer) to render and release the decoded frame.
  ```
  int32_t VideoDecoder::FreeOutputBuffer(uint32_t bufferIndex, bool render) {
      CHECK_AND_RETURN_RET_LOG(decoder_ != nullptr, AVCODEC_SAMPLE_ERR_ERROR, "Decoder is null");
  
      int32_t ret = AVCODEC_SAMPLE_ERR_OK;
      if (render) {
          ret = OH_VideoDecoder_RenderOutputBuffer(decoder_, bufferIndex);
      } else {
          ret = OH_VideoDecoder_FreeOutputBuffer(decoder_, bufferIndex);
      }
      CHECK_AND_RETURN_RET_LOG(ret == AV_ERR_OK, AVCODEC_SAMPLE_ERR_ERROR, "Free output data failed");
      return AVCODEC_SAMPLE_ERR_OK;
  }
  ```
8. Call [OH_VideoDecoder_Destroy()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-videodecoder-h#oh_videodecoder_destroy) to destroy the decoder instance and release resources.
  ```
  int32_t VideoDecoder::Release() {
      if (decoder_ != nullptr) {
          OH_VideoDecoder_Flush(decoder_);
          OH_VideoDecoder_Stop(decoder_);
          OH_VideoDecoder_Destroy(decoder_);
          decoder_ = nullptr;
      }
      return AVCODEC_SAMPLE_ERR_OK;
  }
  ```

#### HDR Vivid Video Recording Using AVRecorder

#### How to Implement

When an app implements video recording by calling [AVRecorder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/media-kit-intro#avrecorder), it first calls the camera service via the Camera Kit API, captures image data through the video HDI, renders the data to the app for display, and simultaneously sends it to the recording service of AVRecorder. The recording service encodes the image data and encapsulates it into a file to achieve the video recording feature. The flowchart is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/9on7hZWlQKiNqQN4903iWg/en-us_image_0000002828549913.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=35A18A8058E36B1A4588E862847E67DA3D4ACEC6157021BEB837E3B18C2EBE24)

AVRecorder does not support setting the HDR type of AVMetadata audio and video metadata.

The component configuration differences between recording an HDR Vivid video using [Interface (CameraManager)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager)+[Interface (AVRecorder)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder) and recording a common video are as follows:

- AVRecorder
  1. AVRecorder needs to have the isHdr parameter configured to true, and the corresponding encoding format must be video/hevc.
- Camera
  1. When creating a VideoOutput instance, the camera needs to select yuv 10bit profile (CAMERA_FORMAT_YCRCB_P010).
  2. The camera must support the video stabilization feature.
  3. The color space of the camera session needs to be set to BT2020_HLG_LIMIT.

#### How to Develop

For the four differences described above, the following steps can be referred to when developing the video recording feature (for details, see [HDR Vivid Camera Recording (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-hdr-recording)):

1. Call [media.createAVRecorder()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-f#mediacreateavrecorder9) to create an AVRecorder instance.
  ```
  try {
    this.avRecorder = await media.createAVRecorder();
  } catch (error) {
    let err = error as BusinessError;
    Logger.error(TAG, `createAVRecorder call failed. error code: ${err.code}`);
  }
  ```
2. Set the resolution of the preview stream and recording output stream to 16:9, the variable **isHdr** in the [AVRecorderProfile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#avrecorderprofile9) parameter to **True**, and **videoCodec** to **VIDEO_HEVC** to record the HDR Vivid video.
  ```
  let videoSize: camera.Size = {
    width: 1920,
    height: 1080
  }
  
  let videoProfile: undefined | camera.VideoProfile = videoProfilesArray.find((profile: camera.VideoProfile) => {
    return profile.size.width === videoSize.width && profile.size.height === videoSize.height;
  });
  if (!videoProfile) {
    Logger.error(TAG, 'videoProfile is not found');
    return;
  }
  
  let aVRecorderProfile: media.AVRecorderProfile = {
    // ...
    videoCodec: media.CodecMimeType.VIDEO_HEVC,
    // ...
  };
  ```
3. Create a **VideoOutput** instance by calling [createVideoOutput()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#createvideooutput) and select **yuv 10bit profile**.
  ```
  let videoProfile: undefined | camera.VideoProfile = videoProfilesArray.find((profile: camera.VideoProfile) => {
    return profile.size.width === videoSize.width && profile.size.height === videoSize.height &&
      profile.format === camera.CameraFormat.CAMERA_FORMAT_YCRCB_P010;
  });
  
  let previewProfile: undefined | camera.Profile = previewProfilesArray.find((profile: camera.Profile) => {
    return profile.format === camera.CameraFormat.CAMERA_FORMAT_YCRCB_P010 &&
      profile.size.width === videoSize.width && profile.size.height == videoSize.height
  });
  
  // ...
  
  // ...
  
  try {
    await this.avRecorder.prepare(avRecorderConfig);
  } catch (error) {
    let err = error as BusinessError;
    Logger.error(TAG, `prepare call failed. error code: ${err.code}`);
  }
  
  let videoSurfaceId: string | undefined = undefined;
  try {
    videoSurfaceId = await this.avRecorder.getInputSurface();
  } catch (error) {
    let err = error as BusinessError;
    Logger.error(TAG, `getInputSurface call failed. error code: ${err.code}`);
  }
  if (videoSurfaceId === undefined) {
    return;
  }
  
  try {
    this.videoOutput = this.cameraManager.createVideoOutput(videoProfile, videoSurfaceId);
  } catch (error) {
    let err = error as BusinessError;
    Logger.error(TAG, `Failed to create the videoOutput instance. error: ${JSON.stringify(err)}`);
  }
  ```
4. Create and configure a camera session in common recording mode ([Interface (VideoSession)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-videosession)).
  ```
  try {
    this.captureSession = this.cameraManager.createSession(camera.SceneMode.NORMAL_VIDEO) as camera.VideoSession;
  } catch (error) {
    // ...
  }
  // ...
  
  try {
    this.captureSession.beginConfig();
  } catch (error) {
    // ...
  }
  
  // ...
  
  try {
    await this.captureSession.commitConfig();
  } catch (error) {
    // ...
  }
  
  // ...
  
  try {
    await this.captureSession.start();
  } catch (error) {
    let err = error as BusinessError;
    Logger.error(TAG, `captureSession start error: ${JSON.stringify(err)}`);
  }
  ```
  Set a video stabilization mode.
  ```
  let mode: camera.VideoStabilizationMode = camera.VideoStabilizationMode.AUTO;
  let isSupported: boolean = false;
  try {
    isSupported = this.captureSession.isVideoStabilizationModeSupported(mode);
    Logger.info(TAG, `isVideoStabilizationModeSupported: ${JSON.stringify(isSupported)}`);
  } catch (error) {
    let err = error as BusinessError;
    Logger.error(`The isVideoStabilizationModeSupported call failed. error code: ${err.code}`);
  }
  if (isSupported) {
    try {
      this.captureSession.setVideoStabilizationMode(mode);
      let activeVideoStabilizationMode = this.captureSession.getActiveVideoStabilizationMode();
      Logger.info(`activeVideoStabilizationMode: ${activeVideoStabilizationMode}`);
    } catch (error) {
      let err = error as BusinessError;
      Logger.warn(TAG,
        `setVideoStabilizationMode or getActiveVideoStabilizationMode failed, code=${err.code}, message=${err.message}`);
    }
  } else {
    Logger.error(`videoStabilizationMode: ${mode} is not support`);
  }
  ```
  Set the color space attribute.
  ```
  if (isSupported) {
    let colorSpace: colorSpaceManager.ColorSpace = colorSpaceManager.ColorSpace.BT2020_HLG_LIMIT;
    let colorSpaces: Array<colorSpaceManager.ColorSpace> = [];
    try {
      colorSpaces = this.captureSession.getSupportedColorSpaces();
    } catch (error) {
      let err = error as BusinessError;
      Logger.error(`The getSupportedColorSpaces call failed. error code: ${err.code}`);
    }
    let isSupportedColorSpaces = colorSpaces.indexOf(colorSpace) >= 0;
    if (isSupportedColorSpaces) {
      Logger.info(`setColorSpace: ${colorSpace}`);
      try {
        this.captureSession.setColorSpace(colorSpace);
      } catch (error) {
        let err = error as BusinessError;
        Logger.error(`The setColorSpace call failed, error code: ${err.code}`);
      }
      try {
        let activeColorSpace: colorSpaceManager.ColorSpace = this.captureSession.getActiveColorSpace();
        Logger.info(`activeColorSpace: ${activeColorSpace}`);
      } catch (error) {
        let err = error as BusinessError;
        Logger.error(`getActiveColorSpace failed, code=${err.code}, message=${err.message}`);
      }
    } else {
      Logger.error(`colorSpace: ${colorSpace} is not support`);
    }
  }
  ```
5. Start the video output stream.
  ```
  this.videoOutput.start((err: BusinessError) => {
    if (err) {
      Logger.error(TAG, `Failed to start the video output. error: ${JSON.stringify(err)}`);
      return;
    }
    Logger.info(TAG, 'Callback invoked to indicate the video output start success.');
  });
  ```
6. Start the recorder for recording.
  ```
  async startRecord() {
    if (this.avRecorder) {
      try {
        await this.avRecorder.start();
      } catch (error) {
        let err = error as BusinessError;
        Logger.error(TAG, `avRecorder start error: ${JSON.stringify(err)}`);
      }
    }
  }
  ```

#### HDR Vivid Video Recording Using AVCodec

#### How to Implement

When an app implements video recording by calling AVCodec, it first calls the camera service via the Camera Kit API, captures image data through the video HDI, renders the data to the app for display, and simultaneously sends the data to the encoding module of AVCodec. The encoding module encodes the image data and encapsulates it into a file to achieve the video recording feature. The flowchart is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/aCts3t5vRJiFahGpFBrVeg/en-us_image_0000002828669841.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=241831D9306587BDF8F9D998C6E27ABCA8AEE6E75CDB32D360C0EBC43010387C)

The component configuration differences between recording an HDR Vivid video using [Interface (CameraManager)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager)+AVCodec and recording a common video are as follows:

- AVCodec
  1. The video encoder AVCodec must be in the HEVC format, and the camera bottom layer must be configured with the profile of HEVC_PROFILE_MAIN_10.
  2. The color-related parameter of the AVCodec needs to be set to COLOR_PRIMARY_BT2020.
- Camera
  1. When creating a VideoOutput instance, the camera needs to select yuv 10bit profile.
  2. The camera must support the video stabilization feature, and the color space must be set to BT2020_HLG_LIMIT.

#### How to Develop

For the four differences described above, the following steps can be referred to when developing the HDR Vivid video recording feature by using the Camera and AVCodec (for details, see [HDR Vivid Video Recording](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdr-vivid-video-recorder)):

1. Call [OH_VideoEncoder_CreateByMime()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-videoencoder-h#oh_videoencoder_createbymime) to create and initialize an HEVC video encoder based on the MIME type.
  ```
  int32_t VideoEncoder::Create(const std::string &videoCodecMime) {
      encoder_ = OH_VideoEncoder_CreateByMime(videoCodecMime.c_str());
      CHECK_AND_RETURN_RET_LOG(encoder_ != nullptr, AVCODEC_SAMPLE_ERR_ERROR, "Create failed");
      return AVCODEC_SAMPLE_ERR_OK;
  }
  ```
2. Set HDR Vivid parameters. The video frame width, video frame height, and video color format are optional parameters. The [OH_HEVCProfile()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-base-h#oh_hevcprofile) parameter must be set to **HEVC_PROFILE_MAIN_10**, indicating that the HEVC encoding profile is 10-bit main profile.
  ```
  int32_t VideoEncoder::Configure(const SampleInfo &sampleInfo) {
      // ...
      if (sampleInfo.isHDRVivid) {
          OH_AVFormat_SetIntValue(format, OH_MD_KEY_I_FRAME_INTERVAL, sampleInfo.iFrameInterval);
          OH_AVFormat_SetIntValue(format, OH_MD_KEY_RANGE_FLAG, sampleInfo.rangFlag);
          OH_AVFormat_SetIntValue(format, OH_MD_KEY_COLOR_PRIMARIES, sampleInfo.primary);
          OH_AVFormat_SetIntValue(format, OH_MD_KEY_TRANSFER_CHARACTERISTICS, sampleInfo.transfer);
          OH_AVFormat_SetIntValue(format, OH_MD_KEY_MATRIX_COEFFICIENTS, sampleInfo.matrix);
      }
      // ...
  }
  ```
3. Call [OH_VideoEncoder_Configure()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-videoencoder-h#oh_videoencoder_configure) to configure the encoder.
  ```
  int ret = OH_VideoEncoder_Configure(encoder_, format);
  ```
4. Call [createVideoOutput()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#createvideooutput) on the ArkTS side to create a **VideoOutput** instance and select **yuv 10bit profile**.
  ```
  export function videoProfileCheck(cameraManager: camera.CameraManager,
    cameraData: CameraDataModel): undefined | camera.VideoProfile {
    let cameraDevices = cameraManager.getSupportedCameras();
    // ...
  
    let profiles: camera.CameraOutputCapability =
      cameraManager.getSupportedOutputCapability(cameraDevices[0], camera.SceneMode.NORMAL_VIDEO);
    // ...
  
    let videoProfiles: Array<camera.VideoProfile> = profiles.videoProfiles;
    // ...
  
    let videoProfile: undefined | camera.VideoProfile = videoProfiles.find((profile: camera.VideoProfile) => {
      if (cameraData.isHDRVivid) {
        // ...
          return profile.size.width === cameraData.cameraWidth &&
            profile.size.height === cameraData.cameraHeight &&
            profile.format === camera.CameraFormat.CAMERA_FORMAT_YCBCR_P010 &&
            profile.frameRateRange.min === 1 &&
            profile.frameRateRange.max === 30;
          // ...
      } else {
        // ...
      }
    });
    return videoProfile;
  }
  ```
  ```
  let videoProfile: undefined | camera.VideoProfile = videoProfileCheck(cameraManager, params);
  if (!videoProfile) {
    Logger.error(TAG, 'videoProfile is not found!');
    return;
  }
  
  // ...
  
  encoderVideoOutput = cameraManager.createVideoOutput(videoProfile, params.surfaceId);
  if (encoderVideoOutput === undefined) {
    Logger.error(TAG, 'encoderVideoOutput is undefined');
    return;
  }
  Logger.info(TAG, 'encoderVideoOutput  success');
  ```
5. Set a video stabilization mode.
  ```
  function isVideoStabilizationModeSupported(session: camera.VideoSession, mode: camera.VideoStabilizationMode): boolean {
    let isSupported: boolean = false;
    try {
      isSupported = session.isVideoStabilizationModeSupported(mode);
    } catch (error) {
      let err = error as BusinessError;
      Logger.error(TAG, `The isVideoStabilizationModeSupported call failed. error code: ${err.code}`);
    }
    return isSupported;
  }
  
  function setVideoStabilizationMode(session: camera.VideoSession): boolean {
    let mode: camera.VideoStabilizationMode = camera.VideoStabilizationMode.AUTO;
    let isSupported: boolean = isVideoStabilizationModeSupported(session, mode);
    if (isSupported) {
      Logger.info(TAG, `setVideoStabilizationMode: ${mode}`);
      try {
        session.setVideoStabilizationMode(mode);
        let activeVideoStabilizationMode = session.getActiveVideoStabilizationMode();
        Logger.info(TAG, `activeVideoStabilizationMode: ${activeVideoStabilizationMode}`);
      } catch (error) {
        hilog.error(0x0000, TAG, `setVideoStabilizationMode catch error, code: ${error.code}, message: ${error.message}`);
      }
    } else {
      Logger.info(TAG, `videoStabilizationMode: ${mode} is not support`);
    }
    return isSupported;
  }
  ```
  Set the color space.
  ```
  function getSupportedColorSpaces(session: camera.VideoSession): Array<colorSpaceManager.ColorSpace> {
    let colorSpaces: Array<colorSpaceManager.ColorSpace> = [];
    try {
      colorSpaces = session.getSupportedColorSpaces();
    } catch (error) {
      let err = error as BusinessError;
      Logger.error(TAG, `The getSupportedColorSpaces call failed. error code: ${err.code}`);
    }
    return colorSpaces;
  }
  
  function setColorSpaceBeforeCommitConfig(session: camera.VideoSession, isHdr: number): void {
    try {
      let colorSpace: colorSpaceManager.ColorSpace =
        isHdr ? colorSpaceManager.ColorSpace.BT2020_HLG_LIMIT : colorSpaceManager.ColorSpace.BT709_LIMIT;
      let colorSpaces: Array<colorSpaceManager.ColorSpace> = getSupportedColorSpaces(session);
      let isSupportedColorSpaces = colorSpaces.indexOf(colorSpace) >= 0;
      if (isSupportedColorSpaces) {
        Logger.info(TAG, `setColorSpace: ${colorSpace}`);
        session.setColorSpace(colorSpace);
        let activeColorSpace: colorSpaceManager.ColorSpace = session.getActiveColorSpace();
        Logger.info(TAG, `activeColorSpace: ${activeColorSpace}`);
      } else {
        Logger.info(TAG, `colorSpace: ${colorSpace} is not support`);
      }
    } catch (error) {
      hilog.error(0x0000, TAG, `setColorSpace catch error, code: ${error.code}, message: ${error.message}`);
    }
  }
  ```
6. Create and configure a camera session.
  ```
  let XComponentPreviewProfile: camera.Profile | undefined = previewProfileCameraCheck(cameraManager, params);
  if (XComponentPreviewProfile === undefined) {
    Logger.error(TAG, 'XComponentPreviewProfile is not found');
    return;
  }
  // ...
  
  try {
    videoSession = cameraManager.createSession(camera.SceneMode.NORMAL_VIDEO) as camera.VideoSession;
  } catch (error) {
    let err = error as BusinessError;
    Logger.error(TAG, `Failed to create the session instance. error: ${JSON.stringify(err)}`);
  }
  // ...
  
  try {
    videoSession.beginConfig();
  } catch (error) {
    // ...
  }
  // ...
  try {
    videoSession.addOutput(XComponentPreviewOutput);
  } catch (error) {
    // ...
  }
  
  try {
    videoSession.addOutput(encoderVideoOutput);
  } catch (error) {
    // ...
  }
  
  try {
    await videoSession.commitConfig();
  } catch (error) {
    // ...
  }
  
  if (setVideoStabilizationMode(videoSession)) {
    setColorSpaceBeforeCommitConfig(videoSession, params.isHDRVivid);
  }
  
  try {
    await videoSession.start();
  } catch (error) {
    // ...
  }
  
  encoderVideoOutput.start((err: BusinessError) => {
    // ...
  });
  ```
7. Call [OH_AVMuxer_Create()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avmuxer-h#oh_avmuxer_create) to create an AVMuxer wrapper instance, set the encapsulation format and path, and set HDR Vivid parameters.
  ```
  int32_t Muxer::Create(int32_t fd) {
      muxer_ = OH_AVMuxer_Create(fd, AV_OUTPUT_FORMAT_MPEG_4);
      CHECK_AND_RETURN_RET_LOG(muxer_ != nullptr, AVCODEC_SAMPLE_ERR_ERROR, "Muxer create failed, fd: %{public}d", fd);
      return AVCODEC_SAMPLE_ERR_OK;
  }
  
  int32_t Muxer::Config(SampleInfo &sampleInfo) {
      CHECK_AND_RETURN_RET_LOG(muxer_ != nullptr, AVCODEC_SAMPLE_ERR_ERROR, "Muxer is null");
      
      OH_AVFormat *formatAudio = OH_AVFormat_CreateAudioFormat(sampleInfo.audioCodecMime.data(),
                                                               sampleInfo.audioSampleRate, sampleInfo.audioChannelCount);
      CHECK_AND_RETURN_RET_LOG(formatAudio != nullptr, AVCODEC_SAMPLE_ERR_ERROR, "Create audio format failed");
      OH_AVFormat_SetIntValue(formatAudio, OH_MD_KEY_PROFILE, AAC_PROFILE_LC);
      int32_t ret = OH_AVMuxer_AddTrack(muxer_, &audioTrackId_, formatAudio);
      OH_AVFormat_Destroy(formatAudio);
  
      OH_AVFormat *formatVideo =
          OH_AVFormat_CreateVideoFormat(sampleInfo.videoCodecMime.data(), sampleInfo.videoWidth, sampleInfo.videoHeight);
      CHECK_AND_RETURN_RET_LOG(formatVideo != nullptr, AVCODEC_SAMPLE_ERR_ERROR, "Create video format failed");
  
      OH_AVFormat_SetDoubleValue(formatVideo, OH_MD_KEY_FRAME_RATE, sampleInfo.frameRate);
      OH_AVFormat_SetIntValue(formatVideo, OH_MD_KEY_WIDTH, sampleInfo.videoWidth);
      OH_AVFormat_SetIntValue(formatVideo, OH_MD_KEY_HEIGHT, sampleInfo.videoHeight);
      OH_AVFormat_SetStringValue(formatVideo, OH_MD_KEY_CODEC_MIME, sampleInfo.videoCodecMime.data());
      if (sampleInfo.isHDRVivid) {
          OH_AVFormat_SetIntValue(formatVideo, OH_MD_KEY_VIDEO_IS_HDR_VIVID, 1);
          OH_AVFormat_SetIntValue(formatVideo, OH_MD_KEY_RANGE_FLAG, sampleInfo.rangFlag);
          OH_AVFormat_SetIntValue(formatVideo, OH_MD_KEY_COLOR_PRIMARIES, sampleInfo.primary);
          OH_AVFormat_SetIntValue(formatVideo, OH_MD_KEY_TRANSFER_CHARACTERISTICS, sampleInfo.transfer);
          OH_AVFormat_SetIntValue(formatVideo, OH_MD_KEY_MATRIX_COEFFICIENTS, sampleInfo.matrix);
      }
  
      ret = OH_AVMuxer_AddTrack(muxer_, &videoTrackId_, formatVideo);
      OH_AVFormat_Destroy(formatVideo);
      formatVideo = nullptr;
      OH_AVMuxer_SetRotation(muxer_, CAMERA_ANGLE);
      CHECK_AND_RETURN_RET_LOG(ret == AV_ERR_OK, AVCODEC_SAMPLE_ERR_ERROR, "AddTrack failed");
      return AVCODEC_SAMPLE_ERR_OK;
  }
  ```
8. Call [OH_VideoEncoder_Start()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-videoencoder-h#oh_videoencoder_start) to start the encoder.
  ```
  int32_t VideoEncoder::Start() {
      CHECK_AND_RETURN_RET_LOG(encoder_ != nullptr, AVCODEC_SAMPLE_ERR_ERROR, "Encoder is null");
  
      int ret = OH_VideoEncoder_Start(encoder_);
      CHECK_AND_RETURN_RET_LOG(ret == AV_ERR_OK, AVCODEC_SAMPLE_ERR_ERROR, "Start failed, ret: %{public}d", ret);
      return AVCODEC_SAMPLE_ERR_OK;
  }
  ```

#### FAQs

#### How do I adjust the brightness of an HDR Vivid video?

Solution 1: Use [hdrBrightness()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent#hdrbrightness20) to adjust the brightness of the HDR video played by the component based on the documentation.

Solution 2: Adjust the brightness based on [Brightness Control](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avplayer-long-video#brightness-control) in [Playing a Long Video Using AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avplayer-long-video).

#### How do I determine whether a video of the HDR type before playing it?

You can use **avMetadataExtractor.fetchMetadata()** to obtain the video information **AVMetadata**. In the information, the value of the **hdrType** field is **AV_HDR_TYPE_NONE** or **AV_HDR_TYPE_VIVID** to determine whether the video is of the HDR Vivid type.

#### Sample Code

- Transcoding HDR Vivid Videos into SDR Videos
