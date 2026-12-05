---
title: "Video Color Space Conversion"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-csc
fileName: video-csc
lang: en
section: "Guides and API references > Guides > Media > Media Kit > Media Development (C/C++) > Video Processing"
updated: "2026-12-02 11:48:04"
---
# Video Color Space Conversion

With the [C APIs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-videoprocessing) provided by the VideoProcessing module, you can implement Color Space Conversions (CSCs) of HDR2SDR, HDR2HDR, and SDR2SDR.

A typical usage scenario is video editing and sharing.

- **Video editing**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/XWyXOStNTTK85d2a8rneNw/en-us_image_0000002800270038.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=016126EA0534004F80252B8445A2B1631CCCF0D7E9176A4E2561FFB7649C6DD3)
- **Video sharing**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/dZqHUKJYQZaqDQGF4ByTfA/en-us_image_0000002800110102.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=DED74A97213C4025C20899F140C41660F6B70F1198FBE703326CE8984E08F8D4)

#### Specifications

When the video CSC algorithm is SDR2SDR, the supported format combinations are as follows:

- Format combination 1
  | Parameter | Input | Output |
  | --- | --- | --- |
  | [ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_colorspace) | OH_COLORSPACE_BT601_EBU_LIMIT | OH_COLORSPACE_BT709_LIMIT |
  | [MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_metadatatype) | OH_VIDEO_NONE | OH_VIDEO_NONE |
  | pixelFormat | NATIVEBUFFER_PIXEL_FMT_YCBCR_420_SP, NATIVEBUFFER_PIXEL_FMT_YCRCB_420_SP, NATIVEBUFFER_PIXEL_FMT_RGBA_8888 | NATIVEBUFFER_PIXEL_FMT_YCBCR_420_SP, NATIVEBUFFER_PIXEL_FMT_YCRCB_420_SP, NATIVEBUFFER_PIXEL_FMT_RGBA_8888 |
- Format combination 2
  | Parameter | Input | Output |
  | --- | --- | --- |
  | [ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_colorspace) | OH_COLORSPACE_BT601_SMPTE_C_LIMIT | OH_COLORSPACE_BT709_LIMIT |
  | [MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_metadatatype) | OH_VIDEO_NONE | OH_VIDEO_NONE |
  | pixelFormat | NATIVEBUFFER_PIXEL_FMT_YCBCR_420_SP, NATIVEBUFFER_PIXEL_FMT_YCRCB_420_SP, NATIVEBUFFER_PIXEL_FMT_RGBA_8888 | NATIVEBUFFER_PIXEL_FMT_YCBCR_420_SP, NATIVEBUFFER_PIXEL_FMT_YCRCB_420_SP, NATIVEBUFFER_PIXEL_FMT_RGBA_8888 |

When the video CSC algorithm is HDR2SDR, the supported format combinations are as follows:

- Format combination 1
  | Parameter | Input | Output |
  | --- | --- | --- |
  | [ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_colorspace) | OH_COLORSPACE_BT2020_PQ_LIMIT | OH_COLORSPACE_BT709_LIMIT |
  | [MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_metadatatype) | OH_VIDEO_HDR_VIVID | OH_VIDEO_NONE |
  | pixelFormat | NATIVEBUFFER_PIXEL_FMT_YCBCR_P010, NATIVEBUFFER_PIXEL_FMT_YCRCB_P010, NATIVEBUFFER_PIXEL_FMT_RGBA_1010102 | NATIVEBUFFER_PIXEL_FMT_YCBCR_420_SP, NATIVEBUFFER_PIXEL_FMT_YCRCB_420_SP, NATIVEBUFFER_PIXEL_FMT_RGBA_888 |
- Format combination 2
  | Parameter | Input | Output |
  | --- | --- | --- |
  | [ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_colorspace) | OH_COLORSPACE_BT2020_HLG_LIMIT | OH_COLORSPACE_BT709_LIMIT |
  | [MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_metadatatype) | OH_VIDEO_HDR_VIVID | OH_VIDEO_NONE |
  | pixelFormat | NATIVEBUFFER_PIXEL_FMT_YCBCR_P010, NATIVEBUFFER_PIXEL_FMT_YCRCB_P010, NATIVEBUFFER_PIXEL_FMT_RGBA_1010102 | NATIVEBUFFER_PIXEL_FMT_YCBCR_420_SP, NATIVEBUFFER_PIXEL_FMT_YCRCB_420_SP, NATIVEBUFFER_PIXEL_FMT_RGBA_8888 |
- Format combination 3
  | Parameter | Input | Output |
  | --- | --- | --- |
  | [ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_colorspace) | OH_COLORSPACE_BT2020_HLG_FULL | OH_COLORSPACE_BT709_LIMIT |
  | [MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_metadatatype) | OH_VIDEO_HDR_VIVID | OH_VIDEO_NONE |
  | pixelFormat | NATIVEBUFFER_PIXEL_FMT_YCBCR_P010, NATIVEBUFFER_PIXEL_FMT_YCRCB_P010, NATIVEBUFFER_PIXEL_FMT_RGBA_1010102 | NATIVEBUFFER_PIXEL_FMT_YCBCR_420_SP, NATIVEBUFFER_PIXEL_FMT_YCRCB_420_SP, NATIVEBUFFER_PIXEL_FMT_RGBA_8888 |
- Format combination 4
  | Parameter | Input | Output |
  | --- | --- | --- |
  | [ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_colorspace) | OH_COLORSPACE_BT2020_HLG_FULL | OH_COLORSPACE_P3_FULL |
  | [MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_metadatatype) | OH_VIDEO_HDR_VIVID | OH_VIDEO_NONE |
  | pixelFormat | NATIVEBUFFER_PIXEL_FMT_YCBCR_P010, NATIVEBUFFER_PIXEL_FMT_YCRCB_P010, NATIVEBUFFER_PIXEL_FMT_RGBA_1010102 | NATIVEBUFFER_PIXEL_FMT_YCBCR_420_SP, NATIVEBUFFER_PIXEL_FMT_YCRCB_420_SP, NATIVEBUFFER_PIXEL_FMT_RGBA_8888 |

When the video CSC algorithm is HDR2HDR, the supported format combinations are as follows:

- Format combination 1
  | Parameter | Input | Output |
  | --- | --- | --- |
  | [ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_colorspace) | OH_COLORSPACE_BT2020_PQ_LIMIT | OH_COLORSPACE_BT2020_HLG_LIMIT |
  | [MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_metadatatype) | OH_VIDEO_HDR_VIVID | OH_VIDEO_HDR_VIVID |
  | pixelFormat | NATIVEBUFFER_PIXEL_FMT_YCBCR_P010, NATIVEBUFFER_PIXEL_FMT_YCRCB_P010, NATIVEBUFFER_PIXEL_FMT_RGBA_1010102 | NATIVEBUFFER_PIXEL_FMT_YCBCR_P010, NATIVEBUFFER_PIXEL_FMT_YCRCB_P010, NATIVEBUFFER_PIXEL_FMT_RGBA_1010102 |
- Format combination 2
  | Parameter | Input | Output |
  | --- | --- | --- |
  | [ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_colorspace) | OH_COLORSPACE_BT2020_PQ_LIMIT | OH_COLORSPACE_BT2020_HLG_LIMIT |
  | [MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_metadatatype) | OH_VIDEO_HDR_HDR10 | OH_VIDEO_HDR_HLG |
  | pixelFormat | NATIVEBUFFER_PIXEL_FMT_YCBCR_P010, NATIVEBUFFER_PIXEL_FMT_YCRCB_P010, NATIVEBUFFER_PIXEL_FMT_RGBA_1010102 | NATIVEBUFFER_PIXEL_FMT_YCBCR_P010, NATIVEBUFFER_PIXEL_FMT_YCRCB_P010, NATIVEBUFFER_PIXEL_FMT_RGBA_1010102 |
- Format combination 3
  | Parameter | Input | Output |
  | --- | --- | --- |
  | [ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_colorspace) | OH_COLORSPACE_BT2020_PQ_LIMIT | OH_COLORSPACE_BT2020_HLG_LIMIT |
  | [MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_metadatatype) | OH_VIDEO_HDR_VIVID | OH_VIDEO_HDR_HLG |
  | pixelFormat | NATIVEBUFFER_PIXEL_FMT_YCBCR_P010, NATIVEBUFFER_PIXEL_FMT_YCRCB_P010, NATIVEBUFFER_PIXEL_FMT_RGBA_1010102 | NATIVEBUFFER_PIXEL_FMT_YCBCR_P010, NATIVEBUFFER_PIXEL_FMT_YCRCB_P010, NATIVEBUFFER_PIXEL_FMT_RGBA_1010102 |
- Format combination 4
  | Parameter | Input | Output |
  | --- | --- | --- |
  | [ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_colorspace) | OH_COLORSPACE_BT2020_HLG_LIMIT | OH_COLORSPACE_BT2020_PQ_LIMIT |
  | [MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_metadatatype) | OH_VIDEO_HDR_VIVID | OH_VIDEO_HDR_VIVID |
  | pixelFormat | NATIVEBUFFER_PIXEL_FMT_YCBCR_P010, NATIVEBUFFER_PIXEL_FMT_YCRCB_P010, NATIVEBUFFER_PIXEL_FMT_RGBA_1010102 | NATIVEBUFFER_PIXEL_FMT_YCBCR_P010, NATIVEBUFFER_PIXEL_FMT_YCRCB_P010, NATIVEBUFFER_PIXEL_FMT_RGBA_1010102 |

**Supported resolution specifications**

| Minimum Resolution (Unit: Pixel) | Maximum Resolution (Unit: Pixel) |
| --- | --- |
| 32*32 | 8192*8192 |

#### Constraints

1. To ensure the conversion efficiency, you are advised to carry out a maximum of five conversion tasks concurrently.
2. Do not directly call video processing APIs or perform other time-consuming operations in the video processing callback function. Instead, call them in the thread of the application.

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
  ```
2. (Optional) Initialize the environment.
  This is usually executed on the initial use within a process to preemptively handle certain time-consuming operations.
  ```
  OH_VideoProcessing_InitializeEnvironment();
  ```
3. (Optional) Check for capability support. Perform this operation before using the corresponding capability.
  ```
  // Input and output formats.
  VideoProcessing_ColorSpaceInfo inputFormat;
  VideoProcessing_ColorSpaceInfo outputFormat;
  inputFormat.metadataType = OH_VIDEO_HDR_HDR10;
  inputFormat.colorSpace = OH_COLORSPACE_BT2020_PQ_LIMIT;
  inputFormat.pixelFormat = NATIVEBUFFER_PIXEL_FMT_YCBCR_P010;
  outputFormat.metadataType = OH_VIDEO_HDR_HLG;
  outputFormat.colorSpace = OH_COLORSPACE_BT2020_HLG_LIMIT;
  outputFormat.pixelFormat = NATIVEBUFFER_PIXEL_FMT_YCBCR_P010;
  
  // Capability query.
  bool isSupport = OH_VideoProcessing_IsColorSpaceConversionSupported(&inputFormat, &outputFormat);
  ```
4. Create a CSC module.
  The application may create a CSC module by using a video processing engine type. In the code snippet below, the following variables are used:
  - videoProcessor: CSC module instance.
  - VIDEO_PROCESSING_TYPE_COLOR_SPACE_CONVERSION: CSC type
  - VIDEO_PROCESSING_SUCCESS: expected return value.
  ```
  // Create a CSC module instance by specifying the video processing engine type.
  OH_VideoProcessing* videoProcessor = nullptr;
  VideoProcessing_ErrorCode ret = OH_VideoProcessing_Create(&videoProcessor, VIDEO_PROCESSING_TYPE_COLOR_SPACE_CONVERSION);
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
6. Obtain a surface.
  ```
  // Obtain an input surface.
  OHNativeWindow *inWindow = nullptr;
  ret = OH_VideoProcessing_GetSurface(videoProcessor, &inWindow);
  ```
7. Set the surface.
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
8. Call [OH_VideoProcessing_Start()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-video-processing-h#oh_videoprocessing_start) to start CSC.
  ```
  // Start CSC.
  ret = OH_VideoProcessing_Start(videoProcessor);
  ```
9. Call [OH_VideoProcessing_Stop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-video-processing-h#oh_videoprocessing_stop) to stop CSC.
  ```
  // Stop CSC.
  ret = OH_VideoProcessing_Stop(videoProcessor);
  ```
10. Release the video processing instance.
  ```
  OH_VideoProcessingCallback_Destroy(callback);
  callback = nullptr;
  OH_VideoProcessing_Destroy(videoProcessor);
  videoProcessor = nullptr;
  ```
11. Release the video processing resources.
  ```
  OH_VideoProcessing_DeinitializeEnvironment();
  ```
