---
title: "Unicast Live Streaming Based on Media Capabilities"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-hmos-live-stream-solution
fileName: bpta-hmos-live-stream-solution
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > Entertainment"
updated: "2026-11-23 13:52:35"
---
# Unicast Live Streaming Based on Media Capabilities

#### Overview

Live streaming is a popular media technology application, with unicast being a common scenario within this field. After a host (streamer) records a video, the cloud server distributes the video to each end user (viewer) in point-to-point mode. Typical scenarios include e-commerce live streaming, entertainment live streaming, education live streaming, and outdoor live streaming.

This section presents a streamlined solution for media live streaming systems, leveraging core platform capabilities to support high-quality audio and video processing—including capture, encoding, decoding, and playback—across multiple formats. It focuses on streamer-side media handling and viewer-side playback with audio-video synchronization, enabling developers to implement HD capture, efficient encoding, and smooth viewing experiences. Protocols for live stream push/pull, as well as cloud server transcoding and distribution, are not covered. The following diagram illustrates the complete end-to-end architecture.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/_08VSgZQSSi05B50oYYV1g/en-us_image_0000002795564780.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=8FACCC4337A4B35D758FAA313943381B02DC4463FAB4D16D75E1997D22E11F4E)

#### Streamer-Side Solution

The streamer-side solution leverages the system's [Audio Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-kit), [Camera Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-kit), [AVCodec Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avcodec-kit), and [ArkGraphics 2D](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkgraphics-2d) capabilities to enable HD recording, audio playback, audio/video encoding, and texture rendering.

#### Streamer-Side Architecture

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/EDEMxFJ7QP-gOZFZvOol0A/en-us_image_0000002795564784.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=66417D35640954E9902AC259A8DD8449F8E5C96DFA15948FB4F1958CC7ECBF55)

The preceding figure shows the streamer-side architecture. The live streaming system is divided into four logical layers: cloud, app, system, and hardware. This section focuses on how the app SDK layer interacts with underlying media capabilities to build core audio and video streaming features. The app SDK layer provides foundational technology for the app service layer and is typically divided into the audio SDK and video SDK.

1. The audio SDK includes modules for audio capture, processing, encoding, and playback.
  - Audio capture handles input such as streamer voice and background music.
  - Audio processing applies enhancements of audio data before encoding like acoustic echo cancellation (AEC), automatic noise suppression (ANS), and automatic gain control (AGC).
  - Audio transmission supports two scenarios: decoding and local playback (e.g., background music through speakers), and encoding with stream push for cloud distribution to remote viewers.
2. The video SDK manages the full video pipeline, including capture, processing, encoding, transmission, and display. These modules work together to deliver robust video capabilities for upper-layer services.
  - Video capture collects raw video data via the camera.
  - Video processing applies effects such as beautification, filters, and watermarks.
  - Video encoding compresses video using standards like H.264 and H.265.
  - Video stream push transmits encoded video using protocols like RTMP and WebRTC, ensuring stable delivery.
  - Video preview displays video during local preview or co-hosting, with multi-resolution adaptation for device screens.

The media system provides core audio and video capabilities to the app SDKs and efficiently interfaces with device hardware, including microphones, speakers, codec chips, cameras, displays, and GPUs.

#### Live Audio Capture

To enhance live audio processing efficiency, it is recommended to use the native-side [OHAudio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio) API within the live SDK. When capturing audio, specify the appropriate recording stream type using [OH_AudioStream_SourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_sourcetype), based on your service requirements. Common stream types include:

1. Common recording (AUDIOSTREAM_SOURCE_TYPE_MIC): Supports 48 kHz dual-channel HD audio but does not include 3A features such as AEC.
2. Voice call (AUDIOSTREAM_SOURCE_TYPE_VOICE_COMMUNICATION): Offers 3A capabilities (AEC, ANS, AGC) but limits sampling to 16 kHz.
3. Live recording (AUDIOSTREAM_SOURCE_TYPE_LIVE): Introduced in API 20, this high-fidelity stream type is optimized for live streaming. It supports 48 kHz sampling and AEC, ensuring high-definition audio and clear communication during co-hosting. Using this stream type consistently across unicast and co-hosting scenarios helps avoid complexity from switching stream types.

The following table outlines the key differences between these recording stream types.

| **Recording Stream Type** | **MIC** (Common Recording) | **VOIP** (Voice Call) | **LIVE** (Live Recording) |
| --- | --- | --- | --- |
| Description | HD recording in media mode (48 kHz)No noise reduction or echo cancellation algorithms | Low-latency recording in voice chat modeAudio 3A algorithms (16 kHz) | High-fidelity recording in live streaming modeHigh-fidelity AEC (48 kHz) |
| Advantages | HD recording, lossless recording of human voices, ambient sounds, and local sounds | Echo cancellation and noise reduction | High-fidelity echo cancellation |
| Restrictions | No echo cancellation or noise reduction | Low audio bandwidth | Unable to record downlink audio played on the local device |
| Application Scenario | Recording during live unicast (not voice chat) | Live co-hosting, voice chat, and meeting | HD live co-hosting and online musical training |

When the app accesses the **AUDIOSTREAM_SOURCE_TYPE_LIVE** recording stream type and no peripherals are connected, the device microphone is used for sound pickup and provides 48 kHz echo cancellation. When wired or Bluetooth earphones are connected, the microphone of the earphones is used for sound pickup. The specific sound pickup specifications depend on the microphone capabilities of the earphones.

Not all products support the high-fidelity AEC. Before using the **AUDIOSTREAM_SOURCE_TYPE_LIVE** recording stream type, it is recommended to check device compatibility by calling [OH_AudioStreamManager_IsAcousticEchoCancelerSupported()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-stream-manager-h#oh_audiostreammanager_isacousticechocancelersupported).

The following figure shows the audio capture development process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/I-ygQ0tnTLefkXu1FO4hPA/en-us_image_0000002824004815.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=6152A5554C8AC102B68AF475BE9FDD390EC6CCA585A5BA417D164BD17235CD57)

For details about the audio capture development, see [(Recommended) Using OHAudio for Audio Recording (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-ohaudio-for-recording). The key code for using AEC of the **AUDIOSTREAM_SOURCE_TYPE_LIVE** type is as follows:

```
if (sampleInfo.audioInfo.isOpenEchoCancel) {
    // Echo cancellation (audio pickup path): Setting the audio stream type to
    // AUDIOSTREAM_SOURCE_TYPE_VOICE_COMMUNICATION or AUDIOSTREAM_SOURCE_TYPE_LIVE (live streaming scenario) enables
    // built-in echo cancellation.
    OH_AudioStream_SourceType sourceType = AUDIOSTREAM_SOURCE_TYPE_VOICE_COMMUNICATION;
    OH_AudioStreamManager *streamManager = nullptr;
    if (ApiCompat_OH_AudioManager_GetAudioStreamManager.IsAvailable() &&
        ApiCompat_OH_AudioStreamManager_IsAcousticEchoCancelerSupported.IsAvailable()) {
        // Logic for handling higher API versions: Pass input parameters directly, fully consistent with native
        // calling method
        int result = ApiCompat_OH_AudioManager_GetAudioStreamManager(&streamManager);
        (void)result;
        bool isSupportAec = false;
        (void)ApiCompat_OH_AudioStreamManager_IsAcousticEchoCancelerSupported(
            streamManager, AUDIOSTREAM_SOURCE_TYPE_LIVE, &isSupportAec);
        if (isSupportAec) {
            sourceType = AUDIOSTREAM_SOURCE_TYPE_LIVE;
            SAMPLE_LOGI("high api:%{public}d version, audio stream source set to live type",
                        ohos::compatibility::GetSystemApiVersion());
        } else {
            sourceType = AUDIOSTREAM_SOURCE_TYPE_VOICE_COMMUNICATION;
            SAMPLE_LOGI("high api:%{public}d version, audio stream source set to voip type",
                        ohos::compatibility::GetSystemApiVersion());
        }
    } else {
        // Logic for handling lower API versions
        sourceType = AUDIOSTREAM_SOURCE_TYPE_VOICE_COMMUNICATION;
        SAMPLE_LOGI("low api:%{public}d version, audio stream source set to voip type",
                    ohos::compatibility::GetSystemApiVersion());
    }
    OH_AudioStreamBuilder_SetCapturerInfo(builder_, sourceType);
}
```

#### Live Audio Encoding

The system provides efficient audio encoding capabilities. You can call the [APIs](https://developer.huawei.com/consumer/en/doc/harmonyos-references/native__avcodec__audiocodec_8h) of AVCodec Kit on the native side to complete audio encoding tasks (for details about the APIs, see [native_avcodec_audiocodec.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-audiocodec-h)). PCM data can be from any source. For example, you can use a microphone to record audio data or import edited PCM data. After audio encoding, you can output streams in the desired format and encapsulate the streams into a target file. For details about the supported encoding capabilities, see [Audio Encoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avcodec-support-formats#audio-encoding).

Audio encoding includes creating an encoder, setting encoding parameters (such as the sampling rate, bit rate, and number of audio channels), and starting, refreshing, resetting, and destroying the encoder. During app development, you must call the APIs in the defined sequence. Otherwise, an exception or undefined behavior may occur. For details about audio encoding development, see [Audio Encoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-encoding).

Depending on the live streaming service type, it is recommended to use the AAC encoding format for unicast scenarios and the OPUS encoding format for low-latency real-time communication.

#### Live Audio Playback

When the streamer needs to play background music or sound effects, the system's audio demuxing, decoding, and playback capabilities are required. The basic process is: audio file → demultiplexing → decoding → playback. The app can call the **OH_AVDemuxer** API (see [Media Data Demultiplexing](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-video-demuxer)) and **AudioCodec** API (see [Audio Decoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-decoding)) in AVCodec Kit in sequence to perform demultiplexing and decoding, respectively. Then, call the **OH_AudioRenderer** API (see [(Recommended) Using OHAudio for Audio Playback (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-ohaudio-for-playback)) in Audio Kit for rendering and playing. You must configure the audio playback stream type ([StreamUsage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#streamusage)) for **OH_AudioRenderer**. For live streaming scenarios, it is recommended to use the **STREAM_USAGE_MUSIC** stream type to ensure broader compatibility and optimal sound effect playback. The development process is as follows:

**(1) Audio file -> Demultiplexing -> Audio decoding**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/BT2b2JvPQIS1shfW2Bn-qg/en-us_image_0000002824004821.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=91FCEA7D41DE69BFFB8AF0136B795A7BAA29AC8A21D89FE9B70770E2FB67AFD3)

**(2) Audio decoding -> Playback**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/pcFnSps2T7evsNH6JIUR1Q/en-us_image_0000002823964829.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD232529FF8C5A0E03AAF4668294FC9ED23CC41D2FE4E91A6C954DEC6DCFD090)

The streamer may use the local device's speaker or headset to listen to audio files. If the audio files are provided by the app, they must be encoded and transmitted by the app for streaming, allowing the audience to hear the audio content in sync with the streamer.

When the streamer listens through the device's speaker and the recording stream type is set to **AUDIOSTREAM_SOURCE_TYPE_LIVE** (as recommended in live audio capture), downlink audio playback is suppressed by the echo cancellation algorithm. As a result, only the streamer's voice is captured, and viewers hear both the voice and the audio transmitted via encoding and streaming. If the streamer uses a wired or Bluetooth headset, echo pickup does not occur, ensuring clean audio capture without suppression.

#### Live Audio Focus Management

In live streaming, apps often need to handle audio interruptions that affect captured audio. The system supports four policies: Stop, Pause, Duck, and Mix. Typically, apps should focus on managing Stop and Pause interruptions.

When processing audio interruption events, the app needs to proactively listen to **InterruptHint** in the audio focus event [OH_AudioCapturer_OnInterruptEvent()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiocapturer-callbacks-struct#oh_audiocapturer_oninterruptevent)/[OH_AudioRenderer_OnInterruptEvent()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiorenderer-callbacks-struct#oh_audiorenderer_oninterruptevent). The recommended handling method is as follows:

- INTERRUPT_HINT_STOP: Live audio permanently loses focus. Earlier audio does not resume after the interrupting audio ends. The app should prompt the user via the UI to manually resume audio capture or playback.
- INTERRUPT_HINT_PAUSE: Live audio temporarily loses focus. The app should display a UI message indicating that capture or playback is paused. Upon receiving the INTERRUPT_HINT_RESUME flag, the app should restart recording or playback using the start method.

For details about the principles and solutions to audio focus conflicts, see [Audio Focus Management](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-audio-focus-management). The key code is as follows:

```
// Customize the audio interrupt event function
static int32_t AudioCapturerOnInterruptEvent(OH_AudioCapturer *capturer, [[maybe_unused]]void* userData,
    OH_AudioInterrupt_ForceType type, OH_AudioInterrupt_Hint hint)
{
    if ((type == AUDIOSTREAM_INTERRUPT_SHARE) && (hint == AUDIOSTREAM_INTERRUPT_HINT_RESUME)) {
        OH_AudioCapturer_Start(capturer);
    }
    return 0;
}
```

```
// Customize the audio interrupt event function
static int32_t OnRenderInterruptEvent(OH_AudioRenderer *renderer, [[maybe_unused]]void *userData, 
    OH_AudioInterrupt_ForceType type, OH_AudioInterrupt_Hint hint)
{
    if ((type == AUDIOSTREAM_INTERRUPT_SHARE) && (hint == AUDIOSTREAM_INTERRUPT_HINT_RESUME)) {
        OH_AudioRenderer_Start(renderer);
    }
    return 0;
}
```

#### Live SDR Video Capture

**(1) SDR Video Capture**

In live video capture scenarios, it is recommended that the app capture only the first preview stream to minimize power consumption and latency. Additionally, for SDR live video, setting the color space to BT709_LIMIT enhances compatibility across a wider range of devices. The following figure illustrates the camera video capture process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/-377ySnOSoeRpPPMIKcDmw/en-us_image_0000002795404842.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B07932F7FEC8B1C088D7A3784C9475C015140CBD5C4F08B7CCCB62F5503B5A1)

For details about the camera video capture development, see [Video Recording Practices (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-recording-case). The key code for configuring the color space is as follows:

```
// Set the color space
setColorSpaceBeforeCommitConfig(session: camera.VideoSession, isHdr: number): void {
  let colorSpace: colorSpaceManager.ColorSpace =
    isHdr ? colorSpaceManager.ColorSpace.BT2020_HLG_LIMIT : colorSpaceManager.ColorSpace.BT709_LIMIT;
  let colorSpaces: colorSpaceManager.ColorSpace[] = this.getSupportedColorSpaces(session);
  let isSupportedColorSpaces = colorSpaces.indexOf(colorSpace) >= 0;
  if (isSupportedColorSpaces) {
    Logger.info(TAG, `setColorSpace: ${colorSpace}`);
    try {
      session.setColorSpace(colorSpace);
    } catch (error) {
      Logger.error(TAG, `setColorSpace fail ${error}`)
    }
    let activeColorSpace: colorSpaceManager.ColorSpace;
    try {
      activeColorSpace = session.getActiveColorSpace();
      if (activeColorSpace != colorSpace) {
        Logger.error(TAG, `activeColorSpace: ${activeColorSpace}, but wait: ${colorSpace}`);
      }
      Logger.info(TAG, `activeColorSpace: ${activeColorSpace}`);
    } catch (error) {
      Logger.error(TAG, `getActiveColorSpace fail ${error}`);
    }
  } else {
    Logger.info(TAG, `colorSpace: ${colorSpace} is not support`);
  }
}
```

**(2) SDR Video Processing**

To process video, create a **NativeImage** instance, obtain its **SurfaceId**, and set a frame availability listener to serve as the image carrier for camera data (e.g., beautification, filters). Bind the **NativeImage** to an external OpenGL texture and associate it with camera input. The system handles video data transfer, allowing you to focus on implementing **shader** algorithms. The following figure shows the process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/Iw3WAkq0TOCUsfA6Nr8zWg/en-us_image_0000002795564786.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=12804A5B8EB3D68FE0CF1F91F31B8D0756C3BD2BF633401C5538E2FDA1E2799D)

The key code is as follows:

```
bool RenderThread::CreateNativeImage()
{
    nativeImage_ = OH_NativeImage_Create(-1, GL_TEXTURE_EXTERNAL_OES);
    if (nativeImage_ == nullptr) {
        OH_LOG_Print(LOG_APP, LOG_ERROR, LOG_PRINT_DOMAIN, "RenderThread", "OH_NativeImage_Create failed.");
        return false;
    }
    int ret = 0;
    {
        std::lock_guard<std::mutex> lock(nativeImageSurfaceIdMutex_);
        nativeImageWindow_ = OH_NativeImage_AcquireNativeWindow(nativeImage_);
        ret = OH_NativeImage_GetSurfaceId(nativeImage_, &nativeImageSurfaceId_);
    }
    if (ret != 0) {
        OH_LOG_Print(LOG_APP, LOG_ERROR, LOG_PRINT_DOMAIN, "RenderThread",
            "OH_NativeImage_GetSurfaceId failed, ret is %{public}d.", ret);
        return false;
    }

    nativeImageFrameAvailableListener_.context = this;
    nativeImageFrameAvailableListener_.onFrameAvailable = &RenderThread::OnNativeImageFrameAvailable;
    ret = OH_NativeImage_SetOnFrameAvailableListener(nativeImage_, nativeImageFrameAvailableListener_);
    if (ret != 0) {
        OH_LOG_Print(LOG_APP, LOG_ERROR, LOG_PRINT_DOMAIN, "RenderThread",
                     "OH_NativeImage_SetOnFrameAvailableListener failed, ret is %{public}d.", ret);
        return false;
    }

    return true;
}
```

**(3) Color Space Configuration**

In the SDR live broadcast scenario, the color space for rendering and display must be set to **BT709_LIMIT** during video encoding and display, which is the same as that during camera capture. The key code is as follows:

```
// SDR set BT709
int32_t ret = OH_NativeWindow_SetColorSpace(nativeWindow_, OH_COLORSPACE_BT709_LIMIT);
```

**(4) Using the System Ultra Chroma Camera**

The system-level Ultra Chroma Camera algorithm is now fully open to ecosystem apps. Third-party apps can capture high-definition images with standard primary colors using the standard recording session and preview stream interfaces, achieving color fidelity on par with the system camera. To maximize camera hardware capabilities and deliver a premium shooting experience, it is recommended that apps integrate features such as auto-focus, telephoto, and macro. This capability is available only on Huawei devices that support the Ultra Chroma Camera, and adaptation depends on specific device configurations. For implementation details, see [Preview (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-preview).

#### Live HDR Vivid Video Capture

HDR Vivid is a dynamic HDR video standard certified by UWA. It enables live streaming with a wider color gamut, finer detail, and enhanced contrast between light and dark areas. The system supports HDR Vivid video capture, encoding, decoding, and display. Apps can use system-provided APIs and integrate with cloud services to achieve end-to-end HDR Vivid live streaming. For implementation details, see [HDR Vivid Video Playback and Recording](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdr-vivid-video-play-recording). In live streaming scenarios, preview streams should be used instead of recording streams.

**(1) HDR Vivid Video Capture**

- Set the data format to CAMERA_FORMAT_YCRCB_P010. Use OH_CameraManager_GetSupportedCameraOutputCapabilityWithSceneMode() in NORMAL_VIDEO mode to retrieve all supported output specifications for the target camera. The returned cameraOutputCapability includes a profile array, where each profile contains width, height (corresponding to the resolution), and format attributes. Filter profiles that meet both of the following conditions:
  1. Resolution: The width and height attributes match the requirements of your service scenario (e.g., based on screen size or recording quality).
  2. Data format: The format attribute is CAMERA_FORMAT_YCRCB_P010, ensuring compatibility with downstream processing.

- Next, set the capture color space to OH_COLORSPACE_BT2020_HLG_LIMIT. Call OH_CaptureSession_GetSupportedColorSpaces() to retrieve the supported configurations for the current Camera_CaptureSession. Traverse the supportedColorSpaces list to locate OH_COLORSPACE_BT2020_HLG_LIMIT, and apply it using OH_CaptureSession_SetActiveColorSpace().

**(2) HDR Vivid Video Processing**

- Configure the OpenGL environment for 10-bit YUV format. Create an EGL configuration attribute array with YUV-specific parameters, and use eglChooseConfig to filter for compatible configurations from the EGL display.
- To acquire texture data, call OH_NativeImage_AcquireNativeWindowBuffer() to obtain a NativeBuffer from the NativeImage object. This buffer serves as the source for OpenGL texture input.
- For 10-bit YUV processing, bind the texture via FrameBuffer. Link the NativeBuffer to an OpenGL texture using EGLImage, then bind it to the FrameBuffer for rendering and processing.

**(3) Dynamic Metadata Reuse Solution**

If no post-processing is needed for camera output, HDR Vivid dynamic metadata can be passed directly from the camera to the encoder. The steps are as follows:

- Obtain metadata and color space: Use OH_NativeBuffer_GetColorSpace() to read the color space of the current frame from the input NativeBuffer. Then, call OH_NativeBuffer_GetMetadataValue() to extract the three core metadata types required by HDR Vivid: metadata type, static metadata, and dynamic metadata.
- Set metadata and color space: Write the retrieved color space and HDR Vivid metadata to the output NativeBuffer using the appropriate setter functions. Ensure the operations follow the order: color space → metadata, to prevent configuration errors due to dependency issues.
  If dynamic metadata needs to be regenerated after the camera output content is adjusted, see [Video Dynamic Metadata Generation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/generate-video-dynamic-metadata).

#### Live Video Encoding

**(1) Common Video Encoding**

The data transfer performance of the **Surface** mode is better than that of the **Buffer** mode. Therefore, you are advised to use video encoding in [Surface mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-encoding#surface-mode) in live streaming scenarios. The system supports common video encoding formats, such as H.264 and H.265. If you want to encode HDR Vivid videos, set **MimeType** to **H.265** (**OH_AVCODEC_MIMETYPE_VIDEO_HEVC**). For details about how to configure video encoding parameters, see [Video Encoding Configurations for Typical Scenarios](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-encoding-configuration-typical-scenarios).

**(2) ROI Encoding**

ROI (Region of Interest) encoding allows you to adjust video quality between ROI and non-ROI areas. When bandwidth or bitrate is limited, this technique improves quality in key regions (e.g., faces) while reducing it elsewhere to maintain balance.

You can define ROI coordinates manually or use face detection from the beautification module to identify and mark the face area as ROI for each video frame. Alternatively, leverage the camera's built-in face detection capability—if supported—to obtain ROI data. For implementation details, see [ROI Video Encoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-encoding-roi).

```
// Static callback function: Used to handle encoder requests for input parameters
static void OnNeedInputParameter(OH_AVCodec *codec, uint32_t index, OH_AVFormat *parameter, void *userData)
{
    // Retrieve CodecUserRoi instance from user data
    VideoEncoder::CodecUserRoi* roiUserData = static_cast<VideoEncoder::CodecUserRoi*>(userData);
    if (!roiUserData || !roiUserData->vencoder) {
        SAMPLE_LOGE("Invalid user data in OnNeedInputParameter");
        OH_VideoEncoder_PushInputParameter(codec, index);
        return;
    }

    VideoEncoder* encoder = roiUserData->vencoder;
    FaceIntInfo faceInfo = encoder->GetLatestFaceInfo();
    std::string roiInfo;

    // If valid face information is available, use the face region as the ROI
    if (faceInfo.valid) {
        int32_t left = faceInfo.topLeftX;
        int32_t top = faceInfo.topLeftY;
        int32_t right = faceInfo.topLeftX + faceInfo.width;
        int32_t bottom = faceInfo.topLeftY + faceInfo.height;

        // Construct ROI information string, lowering the QP value in facial regions to enhance image quality
        char roiBuffer[100];
        int len = snprintf(roiBuffer, sizeof(roiBuffer), "%d,%d-%d,%d=-4", left, top, right, bottom);
        if (len > 0 && len < static_cast<int>(sizeof(roiBuffer))) {
            roiInfo = std::string(roiBuffer, len);
        } else {
            SAMPLE_LOGE("Failed to format ROI string, buffer size: %zu", sizeof(roiBuffer));
        }
#if ONLY_TEST_ROI_INFO
        SAMPLE_LOGI("HMOS_LiveStream: ROI face  timestamp: %{public}d, ROI: %{public}s",
            faceInfo.timestamp, roiBuffer);
#endif
    } else {
        // If no face information is available, do not set any ROI, allowing the encoder to use global default
        // parameters
        SAMPLE_LOGI("No valid face info, no ROI set.");
    }

    // Set ROI parameters
    const char* roiKey = ApiCompat_OH_MD_KEY_VIDEO_ENCODER_ROI_PARAMS;
    OH_AVFormat_SetStringValue(parameter, roiKey, roiInfo.c_str());
    OH_VideoEncoder_PushInputParameter(codec, index);
}
```

#### Live Streaming System Pressure Feedback

Live streaming is a high-load scenario where system performance directly impacts battery life, heat generation, and overall user experience. To help optimize performance and power consumption, the system offers a pressure feedback monitoring mechanism. Apps can use the [on('systemPressureLevelChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-videosession#onsystempressurelevelchange20) API to monitor system pressure in real time and adjust workloads accordingly. For example, when pressure levels are high, the app can proactively reduce its processing load to maintain stability and efficiency.

```
systemPressureLevelChangeCallback(err: BusinessError, systemPressureLevel: camera.SystemPressureLevel): void {
  if (err !== undefined && err.code !== 0) {
    Logger.error(TAG, `Callback Error, errorCode: ${err.code}`);
    return;
  }
  Logger.info(TAG, `systemPressureLevel: ${systemPressureLevel}`);
}

registerSystemPressureLevelChangeCallback(videoSession: camera.VideoSession): void {
  if (deviceInfo.sdkApiVersion >= 20) {
    videoSession.on('systemPressureLevelChange', this.systemPressureLevelChangeCallback);
  }
}
```

#### FAQs for Development on the Streaming Side

**(1) What is the focus policy of high-fidelity audio capture?**

The focus priority of **AUDIOSTREAM_SOURCE_TYPE_LIVE** is the same as **AUDIOSTREAM_SOURCE_TYPE_MIC**, but lower than **AUDIOSTREAM_SOURCE_TYPE_VOICE_COMMUNICATION**. When a voice chat starts, live audio capture is interrupted, and the app receives a system notification via [OH_AudioCapturer_OnInterruptEvent()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiocapturer-callbacks-struct#oh_audiocapturer_oninterruptevent). For security reasons, voice chat recording cannot run concurrently with other recording streams. Upon interruption, prompt the user via UI to manually resume live audio capture after the voice chat ends.

**(2) Can high-fidelity audio capture record sound from the device speaker?**

No. Audio played through the speaker is suppressed by the echo cancellation algorithm. To capture speaker output during high-fidelity recording, enable system-level recording (see [Using AVScreenCaptureRecorder to Record Screens and Write Them to Files (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-avscreencapture-arkts)) in your workflow.

**(3) How to handle preview rotation and camera switching across various device states, including normal and folded modes on mobile phones, large foldables, wide foldables, triple-foldables, and tablets?**

Device diversity poses challenges for camera adaptation. Because of the substantial differences in screen sizes, camera lenses, folding designs, and system features across various devices, the development of camera interfaces often faces compatibility challenges that can affect the overall user experience.

The system provides guidance on cross-device camera interface adaptation (see [Cross-Device Camera Interface Adaptation](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-camera)), including selecting camera devices, setting preview aspect ratios, adjusting rotation angles, and handling semi-folded states to ensure a consistent experience across devices.

**(4) How do I keep services alive when the live streaming page goes to the background?**

When the live streaming page is backgrounded, audio and video capture should stop to protect privacy. However, the service must remain active to resume streaming when foregrounded.

In this scenario, it is recommended to send a placeholder image indicating that the streamer is temporarily away when the live streaming page moves to the background. This image informs the audience that audio and video capture are paused. To keep the service alive, the app should apply for a [continuous task (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/continuous-task) and continuously send the placeholder image to meet system traffic monitoring requirements, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/JSDQPASYQQ26q7xse2NxRw/en-us_image_0000002795404836.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=2CB32BB8CA783AAE15E1AB5D46B7F90AAC9ADEA9627764E703E613D907359936)

**(5) How do I manage camera lifecycle when switching tabs on the same page?**

Live streaming apps often require switching between different camera services on the same page. For instance, the middle tab may use the camera to capture and publish content, while the right tab initiates a camera preview. In such cases, careful lifecycle management of the camera is essential.

The system treats the camera as a singleton—only one instance can run per page. When switching tabs, any previously created camera resources must be released immediately to avoid conflicts. Additionally, after returning from the background, the camera must be re-initialized, as all resources are reclaimed during backgrounding. Failure to do so will prevent the preview from displaying properly.

**(6) Should beautification run in a separate thread?**

Yes. Beautification processing is time-consuming and may block the main thread. It is recommended to run beautification and frame callbacks ([OH_NativeImage_UpdateSurfaceImage()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-image-h#oh_nativeimage_updatesurfaceimage)) in separate threads to ensure smooth performance.

#### Viewer-Side Solution

#### Streaming Media

The system offers the AVPlayer interface for building live streaming and VOD features, enabling end-to-end media playback. Development involves creating an AVPlayer, configuring the playback source and window, setting parameters (e.g., volume, speed, scaling), managing playback controls (play, pause, seek, stop), and handling resource reset and cleanup. For details, see [Using AVPlayer to Play Streaming Media (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/streaming-media-playback-development-guide).

#### AV Synchronization

On the viewer side, audio rendering typically lags behind video hardware display. To achieve proper AV synchronization, it is recommended that the app retrieve the actual audio rendering timestamp and adjust the video frame delivery accordingly.

Use the latest [OH_AudioRenderer_GetAudioTimestampInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiorenderer-h#oh_audiorenderer_getaudiotimestampinfo) API to obtain accurate audio stream timestamps. This interface supports variable playback speeds and offers more comprehensive data than [OH_AudioRenderer_GetTimestamp()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiorenderer-h#oh_audiorenderer_gettimestamp). For details, see [A/V Synchronization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-video-synchronization).

- Before audio playback, the return values of timestamp and framePosition are both 0. To prevent issues such as frame freezing, video frames are directly displayed without synchronization. Once the actual audio rendering timestamp is available, delay is calculated by comparing the video frame PTS with the audio playback position.
- After framePosition and timestamp have stabilized in their progression, do not frequently call OH_AudioRenderer_GetAudioTimestampInfo. It is recommended that the API be called every 200 ms or every minute to prevent power consumption increase.

#### Viewer-Side Development Scenario Issues

**How do I prevent memory leaks of the player?**

Memory leaks often result from improper release of native-layer resources, particularly when NativeWindow APIs (e.g., reference/unreference, creation/destruction) are not used in pairs.

Ensure that resource allocating and releasing APIs in the Native code are correctly paired, mainly including **OH_NativeWindow_NativeObjectReference()**/**OH_NativeWindow_NativeObjectUnreference()**, and **OH_NativeWindow_NativeWindowFromSurfaceId()**/**OH_NativeWindow_DestroyNativeWindow()**. Incorporate resource management logic into code reviews, maintain consistent lifecycles, add logging at key points, and conduct thorough testing to confirm complete resource release. Additionally, assign meaningful component IDs to XComponent to help quickly trace potential leaks.

#### Typical Live Streaming Scenarios

#### E-commerce

**(1) Scenario Overview**

In recent years, live e-commerce has become a powerful tool for merchants to showcase products and engage consumers. Through multi-angle live video, streamers can try on clothing, demonstrate makeup, and highlight product features in real time—boosting consumer understanding and trust. This immersive "watch-and-buy" experience meets shopping needs, encourages real-time interaction, and transforms viewer enthusiasm into strong purchasing intent, making it a key use case for live streaming.

**(2) Key Challenges**

1. Environmental factors such as lighting and camera equipment can lead to issues like color distortion and undetected product defects, contributing to high return rates and reduced revenue.
2. During clothing or makeup demonstrations, hosts often move frequently or require close-up detail shots. Slow autofocus and motion blur can disrupt product visibility and diminish the viewer's immersive experience.

**(3) Solutions**

1. Ultra Chroma Camera for accurate color reproduction
  Ultra Chroma Camera captures richer spectral data—1.5 million spectral resolution across nine channels—significantly improving color fidelity and reducing discrepancies between on-screen visuals and real products.
2. HDR Vivid video live streaming
  HDR Vivid mode preserves highlight and shadow details, delivering vibrant, true-to-life visuals. High-definition resolution ensures that the streamer, background, and product details remain sharp and immersive, enhancing the overall viewing experience.
3. ROI encoding for enhanced focus areas
  ROI encoding sharpens image quality in key display zones. This allows the streamer to emphasize product features more effectively, reinforcing product value and improving consumer comprehension during live introductions.

#### Entertainment

**(1) Scenario Overview**

Entertainment live streaming has evolved from early chat rooms into a dynamic, multi-functional ecosystem that offers engaging experiences for everyday viewers. Features like bullet comments, virtual gifting, and cross-mic PKs not only enhance interactivity but also generate additional economic value. In this space, audio quality and host appearance are key to audience retention—making high-fidelity sound capture, HD co-hosting, and facial beautification essential components.

**(2) Key Challenges**

1. Singing and dancing performances require clear sound pickup. External noise and device interference must be minimized to preserve the host's original voice.
2. Viewers often focus on the streamer's appearance. Ensuring sharp image quality in the core visual area is critical.

**(3) Solutions**

1. High-fidelity audio capture
  The system's advanced audio collection ensures sound is captured as close to the original as possible. With high-fidelity echo cancellation via **AUDIOSTREAM_SOURCE_TYPE_LIVE**, streamers can deliver clear vocals and accompaniment during cross-mic PKs.
2. ROI encoding
  ROI encoding allocates more bitrate to the streamer's face for enhanced clarity, while reducing bitrate for less important areas like the background. This approach improves overall stream quality and conserves bandwidth.

#### Outdoors

**(1) Scenario Overview**

Outdoor live streaming breaks away from traditional indoor setups, offering audiences a more immersive and authentic viewing experience. With diverse outdoor environments, streamers must adapt to varying conditions—such as backlight, intense sunlight, and low-light night scenes—to maintain visual clarity. Device stability also becomes critical, especially during outdoor live streaming.

**(2) Key Challenges**

Outdoor conditions like backlight, harsh sunlight, and darkness can compromise image quality. Maintaining accurate color and visibility is essential for viewer satisfaction.

Prolonged outdoor streaming can lead to overheating, reduced screen brightness, and dropped frames. Managing power consumption is vital to ensure smooth and sustained performance.

**(3) Solutions**

1. Ultra Chroma Camera for realistic visuals
  The Ultra Chroma Camera captures rich spectral detail, delivering lifelike outdoor scenes and enhancing viewer immersion.
2. System pressure feedback for power optimization
  Integrate the system pressure feedback API to monitor device load and dynamically adjust power usage. This helps prevent overheating and ensures consistent streaming quality during long outdoor sessions.

#### Sample Code

- Live Streaming Based on the HarmonyOS Media Subsystem
