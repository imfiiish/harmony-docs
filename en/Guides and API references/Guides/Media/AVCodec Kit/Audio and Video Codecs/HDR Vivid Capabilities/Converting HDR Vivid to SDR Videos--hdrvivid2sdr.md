---
title: "Converting HDR Vivid to SDR Videos"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdrvivid2sdr
fileName: hdrvivid2sdr
lang: en
section: "Guides and API references > Guides > Media > AVCodec Kit > Audio and Video Codecs > HDR Vivid Capabilities"
updated: "2026-12-02 11:48:02"
---
# Converting HDR Vivid to SDR Videos

When sharing or editing an HDR Vivid video, you can call the AVCodec capability to convert the video to the SDR format.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/aXXPUrApQnS41CNj7n5q7Q/en-us_image_0000002800269944.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=529139A92B0B1526EC17DC117B3DC3613E1094EB71DE52EA28FDDBB7FB7E7D2E)

#### Constraints

1. This feature is available only for hardware decoders.
2. This feature is supported only in surface mode. For details about the output differences between the surface mode and buffer mode, see [Video Decoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-decoding).
3. When this feature is enabled, the stream resolution cannot be changed, and the error code [AV_ERR_UNSUPPORT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-averrors-h#oh_averrcode) is reported through the callback function **OH_AVCodecOnError()** .
4. After **OH_VideoDecoder_Configure** is successfully called and before **OH_VideoDecoder_Start** is called, you must call **OH_VideoDecoder_Prepare**.
5. If **OH_VideoDecoder_Reset** is called to reset the decoder to the initial state, you must call **OH_VideoDecoder_Configure**, **OH_VideoDecoder_Prepare**, and **OH_VideoDecoder_SetSurface** again.
6. You can configure **OH_MD_KEY_VIDEO_DECODER_OUTPUT_COLOR_SPACE** to output SDR images after decoding. Currently, only HDR Vivid streams can be input, and only OH_COLORSPACE_BT709_LIMIT streams can be output.

#### Linking the Dynamic Libraries in the CMake Script

```
target_link_libraries(sample PUBLIC libnative_media_avsource.so)
target_link_libraries(sample PUBLIC libnative_media_vdec.so)
target_link_libraries(sample PUBLIC libnative_media_core.so)
```

The word **sample** in the preceding code snippet is only an example. Use the actual project directory name.

#### How to Develop

1. Add the header files.
  ```
  #include <multimedia/player_framework/native_avcodec_videodecoder.h>
  #include <multimedia/player_framework/native_avcapability.h>
  #include <multimedia/player_framework/native_avcodec_base.h>
  #include <multimedia/player_framework/native_avformat.h>
  #include <multimedia/player_framework/native_avbuffer.h>
  #include <fstream>
  ```
2. Add the header files and the file to parse by referring to [HDR Vivid Video Playback](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdr-vivid-video-player), and check whether the video format is HDR Vivid.
  If the video format is not HDR Vivid, decode the video by referring to [Video Decoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-decoding).
  If the video format is HDR Vivid, proceed to the next step.
  If the input source is not HDR Vivid, the error code [AV_ERR_VIDEO_UNSUPPORTED_COLOR_SPACE_CONVERSION](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-averrors-h#oh_averrcode) is reported through the callback function [OH_AVCodecOnError()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-base-h#oh_avcodeconerror).
3. Create a decoder instance.
  Query the decoder capabilities supported by the system and create a hardware decoder based on the query result.
  In the code snippet below, the following variables are used:
  - videoDec: pointer to the video decoder instance.
  - capability: pointer to the decoder's capability.
  - OH_AVCODEC_MIMETYPE_VIDEO_HEVC: HEVC video codec.
  ```
  // 3.1 Obtain the HEVC decoder capability of the specified hardware.
  OH_AVCapability *capability = OH_AVCodec_GetCapabilityByCategory(OH_AVCODEC_MIMETYPE_VIDEO_HEVC, false, HARDWARE);
  if (capability == nullptr){
   // Handle exceptions.
  }
  // 3.2 Obtain the name of an HEVC hardware decoder.
  const char *name = OH_AVCapability_GetName(capability);
  // 3.3 Create an HEVC hardware decoder instance.
  OH_AVCodec *videoDec = OH_VideoDecoder_CreateByName(name);
  ```
  Currently, this feature is available only for hardware decoders. Therefore, you must create a decoder by name.
4. Call **OH_VideoDecoder_RegisterCallback()** to set callback functions.
  For details, see "Step 3: Configure the asynchronous callback function" in [Decoding an HDR Vivid Video](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdr-vivid-video-player#decoding-an-hdr-vivid-video).
5. Call **OH_VideoDecoder_Configure()** to configure the decoder.
  The video frame width, video frame height, and video pixel format must be configured, and the output format must be SDR. The following is an example:
  - **DEFAULT_WIDTH**: 320 pixels
  - **DEFAULT_HEIGHT**: 240 pixels
  - **DEFAULT_PIXELFORMAT**: **AV_PIXEL_FORMAT_NV12** (the pixel format of the YUV file is NV12)
    ```
    // Video frame width.
    int32_t width = 320;
    // Video frame height.
    int32_t height = 240;
    // Video pixel format.
    constexpr OH_AVPixelFormat DEFAULT_PIXELFORMAT = AV_PIXEL_FORMAT_NV12;
    OH_AVFormat *format = OH_AVFormat_Create();
    // 5.1 Configure the video width, height, and pixel format.
    OH_AVFormat_SetIntValue(format, OH_MD_KEY_WIDTH, width);
    OH_AVFormat_SetIntValue(format, OH_MD_KEY_HEIGHT, height);
    OH_AVFormat_SetIntValue(format, OH_MD_KEY_PIXEL_FORMAT, DEFAULT_PIXELFORMAT);
    // 5.2 Specify the SDR output format.
    OH_AVFormat_SetIntValue(format, OH_MD_KEY_VIDEO_DECODER_OUTPUT_COLOR_SPACE, OH_COLORSPACE_BT709_LIMIT);
    // 5.3 Configure the decoder.
    int32_t ret = OH_VideoDecoder_Configure(videoDec, format);
    if (ret != AV_ERR_OK) {
        // Handle exceptions.
    }
    OH_AVFormat_Destroy(format);
    ```
  You can configure **OH_MD_KEY_VIDEO_DECODER_OUTPUT_COLOR_SPACE** to output SDR images after decoding. Currently, only HDR Vivid streams can be input, and only OH_COLORSPACE_BT709_LIMIT streams can be output.
6. For details about the subsequent steps, see [Video Decoding in Surface Mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-decoding#surface-mode).
