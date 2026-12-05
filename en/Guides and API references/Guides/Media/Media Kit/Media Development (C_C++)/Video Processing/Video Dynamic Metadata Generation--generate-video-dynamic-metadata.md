---
title: "Video Dynamic Metadata Generation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/generate-video-dynamic-metadata
fileName: generate-video-dynamic-metadata
lang: en
section: "Guides and API references > Guides > Media > Media Kit > Media Development (C/C++) > Video Processing"
updated: "2026-12-02 11:48:02"
---
# Video Dynamic Metadata Generation

With the [C APIs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-videoprocessing) provided by the VideoProcessing module, you can generate HDR Vivid dynamic metadata.

A typical usage scenario is video editing, as shown in the figure below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/_CvwmcltTGy6pDWViUe3sQ/en-us_image_0000002828669923.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=F91D42BBD4574207A346CAB368B5F19B8D503CC14AB607F333C0A3717EE104E1)

#### Specifications

The following data input format combinations are supported:

- Format combination 1
  | Parameter | Data Input Format |
  | --- | --- |
  | [ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_colorspace) | OH_COLORSPACE_BT2020_PQ_LIMIT |
  | [MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_metadatatype) | OH_VIDEO_HDR_VIVID |
  | pixelFormat | NATIVEBUFFER_PIXEL_FMT_YCBCR_P010, NATIVEBUFFER_PIXEL_FMT_YCRCB_P010, NATIVEBUFFER_PIXEL_FMT_RGBA_1010102 |
- Format combination 2
  | Parameter | Data Input Format |
  | --- | --- |
  | [ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_colorspace) | OH_COLORSPACE_BT2020_HLG_LIMIT |
  | [MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_metadatatype) | OH_VIDEO_HDR_VIVID |
  | pixelFormat | NATIVEBUFFER_PIXEL_FMT_YCBCR_P010, NATIVEBUFFER_PIXEL_FMT_YCRCB_P010, NATIVEBUFFER_PIXEL_FMT_RGBA_1010102 |
- Format combination 3
  | Parameter | Data Input Format |
  | --- | --- |
  | [ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_colorspace) | OH_COLORSPACE_BT2020_HLG_LIMIT |
  | [MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_metadatatype) | OH_VIDEO_HDR_HLG |
  | pixelFormat | NATIVEBUFFER_PIXEL_FMT_YCBCR_P010, NATIVEBUFFER_PIXEL_FMT_YCRCB_P010, NATIVEBUFFER_PIXEL_FMT_RGBA_1010102 |
- Format combination 4
  | Parameter | Data Input Format |
  | --- | --- |
  | [ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_colorspace) | OH_COLORSPACE_BT2020_PQ_LIMIT |
  | [MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_metadatatype) | OH_VIDEO_HDR_HDR10 |
  | pixelFormat | NATIVEBUFFER_PIXEL_FMT_YCBCR_P010, NATIVEBUFFER_PIXEL_FMT_YCRCB_P010, NATIVEBUFFER_PIXEL_FMT_RGBA_1010102 |

**Supported resolution specifications**

| Minimum Resolution (Unit: Pixel) | Maximum Resolution (Unit: Pixel) |
| --- | --- |
| 32*32 | 8192*8192 |

#### Constraints

1. To ensure the conversion efficiency, you are advised to carry out a maximum of five conversion tasks concurrently.
2. Only dynamic metadata of the OH_VIDEO_HDR_VIVID type can be generated. After conversion, **metadataType** is changed to OH_VIDEO_HDR_VIVID.
3. Do not directly call video processing APIs or perform other time-consuming operations in the video processing callback function. Instead, call them in the thread of the application.

#### Development Guidelines

For details, see [sample code](https://gitcode.com/HarmonyOS_Samples/VideoProcessing).

#### Linking the Dynamic Libraries in the CMake Script

```
target_link_libraries(sample PUBLIC libvideo_processing.so)
```

#### How to Develop

1. Add the header files.
  ```
  #include <multimedia/video_processing_engine/video_processing.h>
  #include <multimedia/video_processing_engine/video_processing_types.h>
  #include <native_window/external_window.h>
  #include <native_buffer/native_buffer.h>
  #include <ace/xcomponent/native_interface_xcomponent.h>
  #include <multimedia/player_framework/native_avformat.h>
  ```
2. (Optional) Initialize the environment.
  This is usually executed on the initial use within a process to preemptively handle certain time-consuming operations.
  ```
  OH_VideoProcessing_InitializeEnvironment();
  ```
3. (Optional) Check for capability support. Perform this operation before using the corresponding capability.
  ```
  // Input format.
  VideoProcessing_ColorSpaceInfo videoInfo;
  videoInfo.metadataType = OH_VIDEO_HDR_HDR10;
  videoInfo.colorSpace = OH_COLORSPACE_BT2020_PQ_LIMIT;
  videoInfo.pixelFormat = NATIVEBUFFER_PIXEL_FMT_YCBCR_P010;
  
  // Check whether the input format can be converted to the HDR Vivid metadata type.
  bool isSupport = OH_VideoProcessing_IsMetadataGenerationSupported(&videoInfo);
  ```
4. Create a dynamic metadata generation module.
  The application may create a dynamic metadata generation module by using a video processing engine type. In the code snippet below, the following variables are used:
  - videoProcessor: dynamic metadata generation module instance.
  - VIDEO_PROCESSING_TYPE_METADATA_GENERATION: dynamic metadata generation type.
  - VIDEO_PROCESSING_SUCCESS: expected return value.
  ```
  // Create a dynamic metadata generation module instance by specifying the video processing engine type.
  OH_VideoProcessing* videoProcessor = nullptr;
  VideoProcessing_ErrorCode ret = OH_VideoProcessing_Create(&videoProcessor, VIDEO_PROCESSING_TYPE_METADATA_GENERATION);
  ```
5. Configure the asynchronous callback function.
  ```
  // Declare the callback function (userData is the user data passed during callback registration, for example, this pointer.)
  void OnError(OH_VideoProcessing* videoProcessor, VideoProcessing_ErrorCode error, void* userData);
  void OnState(OH_VideoProcessing* videoProcessor, VideoProcessing_State state, void* userData);
  void OnNewOutputBuffer(OH_VideoProcessing* videoProcessor, uint32_t index, void* userData);
  
  // Create a callback instance.
  VideoProcessing_Callback* callback = nullptr;
  ret = OH_VideoProcessingCallback_Create(&callback);
  // Bind the callback function.
  OH_VideoProcessingCallback_BindOnError(callback, OnError);
  OH_VideoProcessingCallback_BindOnState(callback, OnState);
  OH_VideoProcessingCallback_BindOnNewOutputBuffer(callback, OnNewOutputBuffer);
  // Register the callback function.
  ret = OH_VideoProcessing_RegisterCallback(videoProcessor, callback, this);
  ```
6. (Optional) From API version 22, the mode for generating dynamic video metadata can be configured. Currently, two modes are supported: contrast and brightness. If no mode is configured, the contrast mode is used by default.
  ```
  // Create a format instance.
  OH_AVFormat* parameter = OH_AVFormat_Create();
  // Specify the brightness mode.
  OH_AVFormat_SetIntValue(parameter, VIDEO_METADATA_GENERATOR_STYLE_CONTROL, VIDEO_METADATA_GENERATOR_BRIGHT_MODE);
  // Set parameters.
  OH_VideoProcessing_SetParameter(videoProcessor, parameter);
  ```
7. Obtain a surface.
  ```
  // Obtain an input surface.
  OHNativeWindow *inWindow = nullptr;
  ret = OH_VideoProcessing_GetSurface(videoProcessor, &inWindow);
  ```
8. Set the surface.
  You can obtain an **OHNativeWindow** instance from the **XComponent**. For details, see [Native Window Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-window-guidelines).
  **windowOut** in **SetSurface** of the video processing engine is obtained from the [OnSurfaceCreatedCB](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-window-guidelines) callback function of the **XComponent**. Parameters such as the metadata type, data format, and color space need to be set for **windowOut**.
  ```
  // Set the metadata type, data format, and color space.
  uint8_t metadataType = OH_VIDEO_HDR_HLG;
  OH_NativeWindow_SetMetadataValue(windowOut, OH_HDR_METADATA_TYPE, sizeof(uint8_t),
  (uint8_t *)&metadataType);
  OH_NativeBuffer_Format format = NATIVEBUFFER_PIXEL_FMT_YCBCR_P010;
  OH_NativeWindow_NativeWindowHandleOpt(windowOut, SET_FORMAT, format);
  OH_NativeBuffer_ColorSpace colorSpace = OH_COLORSPACE_BT2020_HLG_LIMIT;
  OH_NativeWindow_SetColorSpace(windowOut, colorSpace);
  // Set the output surface.
  VideoProcessing_ErrorCode ret = OH_VideoProcessing_SetSurface(videoProcessor, windowOut);
  ```
9. Call [OH_VideoProcessing_Start()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-video-processing-h#oh_videoprocessing_start) to start dynamic metadata generation.
  ```
  // Start dynamic metadata generation and conversion.
  ret = OH_VideoProcessing_Start(videoProcessor);
  ```
10. Call [OH_VideoProcessing_Stop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-video-processing-h#oh_videoprocessing_stop) to stop dynamic metadata generation.
  ```
  // Stop dynamic metadata generation.
  ret = OH_VideoProcessing_Stop(videoProcessor);
  ```
11. Release the video processing instance.
  ```
  OH_VideoProcessingCallback_Destroy(callback);
  callback = nullptr;
  OH_VideoProcessing_Destroy(videoProcessor);
  videoProcessor = nullptr;
  ```
12. Release the video processing resources.
  ```
  OH_VideoProcessing_DeinitializeEnvironment();
  ```
