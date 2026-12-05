---
title: "Converting HDR Images from Single-Layer to Dual-Layer"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdr-single-to-dual
fileName: hdr-single-to-dual
lang: en
section: "Guides and API references > Guides > Media > Image Kit > Image Development (C/C++) > Image Editing and Processing > Using ImageProcessing to Process Images"
updated: "2026-12-02 11:48:08"
---
# Converting HDR Images from Single-Layer to Dual-Layer

With the [C APIs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-imageprocessing) provided by the ImageProcessing module, you can convert HDR images from single-layer into dual-layer.

A typical usage scenario is image sharing, as shown in the figure below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/JOulL0IJQCa8K9mtMBArcQ/en-us_image_0000002828669897.png?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6273EFA6A4F6F73795714ABC738B772375D80F6F7A9C0F71D628D60AA9E382F)

#### Specifications

**Supported data input formats**

Use the Decompose algorithm, which can convert HDR images from single-layer to dual-layer.

| Input [ColorSpaceName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-color-space-manager-h#colorspacename) | Input [HdrMetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmap_hdrmetadatatype) | Input [PIXEL_FORMAT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#pixel_format) | **Output [ColorSpaceName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-color-space-manager-h#colorspacename)** | **Output** [HdrMetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmap_hdrmetadatatype) | **Output [PIXEL_FORMAT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#pixel_format)** |
| --- | --- | --- | --- | --- | --- |
| BT2020_HLG_LIMIT/BT2020_HLG | HDR_METADATA_TYPE_ALTERNATE | YCBCR_P010, YCRCB_P010, RGBA_1010102 | SRGB_LIMIT/SRGB | HDR_METADATA_TYPE_BASE | RGBA_8888/ BGRA_8888 |
| BT2020_PQ_LIMIT/BT2020_PQ | HDR_METADATA_TYPE_ALTERNATE | YCBCR_P010, YCRCB_P010, RGBA_1010102 | SRGB_LIMIT/SRGB | HDR_METADATA_TYPE_BASE | RGBA_8888/ BGRA_8888 |
| BT2020_HLG_LIMIT/BT2020_HLG | HDR_METADATA_TYPE_NONE | YCBCR_P010, YCRCB_P010, RGBA_1010102 | SRGB_LIMIT/SRGB | HDR_METADATA_TYPE_BASE | RGBA_8888/ BGRA_8888 |
| BT2020_PQ_LIMIT/BT2020_PQ | HDR_METADATA_TYPE_NONE | YCBCR_P010, YCRCB_P010, RGBA_1010102 | SRGB_LIMIT/SRGB | HDR_METADATA_TYPE_BASE | RGBA_8888/ BGRA_8888 |
| BT2020_HLG_LIMIT/BT2020_HLG | HDR_METADATA_TYPE_ALTERNATE | YCBCR_P010, YCRCB_P010, RGBA_1010102 | DISPLAY_P3_LIMIT/DISPLAY_P3 | HDR_METADATA_TYPE_BASE | RGBA_8888/ BGRA_8888 |
| BT2020_PQ_LIMIT/BT2020_PQ | HDR_METADATA_TYPE_ALTERNATE | YCBCR_P010, YCRCB_P010, RGBA_1010102 | DISPLAY_P3_LIMIT/DISPLAY_P3 | HDR_METADATA_TYPE_BASE | RGBA_8888/ BGRA_8888 |
| BT2020_HLG_LIMIT/BT2020_HLG | HDR_METADATA_TYPE_NONE | YCBCR_P010, YCRCB_P010, RGBA_1010102 | DISPLAY_P3_LIMIT/DISPLAY_P3 | HDR_METADATA_TYPE_BASE | RGBA_8888/ BGRA_8888 |
| BT2020_PQ_LIMIT/BT2020_PQ | HDR_METADATA_TYPE_NONE | YCBCR_P010, YCRCB_P010, RGBA_1010102 | DISPLAY_P3_LIMIT/DISPLAY_P3 | HDR_METADATA_TYPE_BASE | RGBA_8888/ BGRA_8888 |
| BT2020_HLG_LIMIT/BT2020_HLG | HDR_METADATA_TYPE_ALTERNATE | YCBCR_P010, YCRCB_P010, RGBA_1010102 | SRGB_LIMIT/SRGB | HDR_METADATA_TYPE_NONE | RGBA_8888/ BGRA_8888 |
| BT2020_PQ_LIMIT/BT2020_PQ | HDR_METADATA_TYPE_ALTERNATE | YCBCR_P010, YCRCB_P010, RGBA_1010102 | SRGB_LIMIT/SRGB | HDR_METADATA_TYPE_NONE | RGBA_8888/ BGRA_8888 |
| BT2020_HLG_LIMIT/BT2020_HLG | HDR_METADATA_TYPE_NONE | YCBCR_P010, YCRCB_P010, RGBA_1010102 | SRGB_LIMIT/SRGB | HDR_METADATA_TYPE_NONE | RGBA_8888/ BGRA_8888 |
| BT2020_PQ_LIMIT/BT2020_PQ | HDR_METADATA_TYPE_NONE | YCBCR_P010, YCRCB_P010, RGBA_1010102 | SRGB_LIMIT/SRGB | HDR_METADATA_TYPE_NONE | RGBA_8888/ BGRA_8888 |
| BT2020_HLG_LIMIT/BT2020_HLG | HDR_METADATA_TYPE_ALTERNATE | YCBCR_P010, YCRCB_P010, RGBA_1010102 | DISPLAY_P3_LIMIT/DISPLAY_P3 | HDR_METADATA_TYPE_NONE | RGBA_8888/ BGRA_8888 |
| BT2020_PQ_LIMIT/BT2020_PQ | HDR_METADATA_TYPE_ALTERNATE | YCBCR_P010, YCRCB_P010, RGBA_1010102 | DISPLAY_P3_LIMIT/DISPLAY_P3 | HDR_METADATA_TYPE_NONE | RGBA_8888/ BGRA_8888 |
| BT2020_HLG_LIMIT/BT2020_HLG | HDR_METADATA_TYPE_NONE | YCBCR_P010, YCRCB_P010, RGBA_1010102 | DISPLAY_P3_LIMIT/DISPLAY_P3 | HDR_METADATA_TYPE_NONE | RGBA_8888/ BGRA_8888 |
| BT2020_PQ_LIMIT/BT2020_PQ | HDR_METADATA_TYPE_NONE | YCBCR_P010, YCRCB_P010, RGBA_1010102 | DISPLAY_P3_LIMIT/DISPLAY_P3 | HDR_METADATA_TYPE_NONE | RGBA_8888/ BGRA_8888 |

**Supported resolution specifications**

| Minimum Resolution (Unit: Pixel) | Maximum Resolution (Unit: Pixel) |
| --- | --- |
| 32*32 | 8880*8880 |

**Memory specifications:**

The memory type for the **PixelMap** object to be processed must be the [DMA memory](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-allocator-type#memory-types).

#### Development Guidelines

For details, see [sample code](https://gitcode.com/HarmonyOS_Samples/DocsSample_MultiMedia/tree/master/UsingImageProcessingToProcessImages).

#### Linking the Dynamic Libraries in the CMake Script

```
add_library(entry SHARED napi_init.cpp ImageProcessing/ImageProcessing.cpp)
target_link_libraries(entry PUBLIC ${BASE_LIBRARY})
```

#### Procedure on the ArkTS Side

1. Obtain a 10-bit PixelMap from the decoder.
  ```
  const photoSelectOptions = new photoAccessHelper.PhotoSelectOptions();
  photoSelectOptions.MIMEType = photoAccessHelper.PhotoViewMIMETypes.IMAGE_TYPE;
  photoSelectOptions.maxSelectNumber = 1;
  const photoViewPicker = new photoAccessHelper.PhotoViewPicker();
  photoViewPicker.select(photoSelectOptions)
    .then((photoSelectResult: photoAccessHelper.PhotoSelectResult) => {
      let fd = fileIo.openSync(photoSelectResult.photoUris[0], fileIo.OpenMode.READ_ONLY);
      const imageSource = image.createImageSource(fd.fd);
      let option: image.DecodingOptions = {};
      option.index = 0;
      option.desiredDynamicRange = image.DecodingDynamicRange.AUTO;
      this.pixelMapSrc = imageSource.createPixelMapSync(option);
      this.getColorSpace();
      this.hasPhoto = true;
    })
  ```
2. Create an 8-bit PixelMap.
  ```
  let dualPixelMap: image.PixelMap = nativePix.createPixelMap(this.inputHeight, this.inputWidth);
  let gainmapPixelMap: image.PixelMap = nativePix.createPixelMap(this.inputHeight, this.inputWidth);
  ```
3. Configure the color framework and metadata.
  ```
  let colorSpaceDISPLAY_P3 : colorSpaceManager.ColorSpaceManager = colorSpaceManager.create(colorSpaceManager.ColorSpace.DISPLAY_P3);
  let colorSpaceBT2020_HLG : colorSpaceManager.ColorSpaceManager = colorSpaceManager.create(colorSpaceManager.ColorSpace.BT2020_HLG);
  sdrpixelMap.setColorSpace(colorSpaceDISPLAY_P3);
  sdrpixelMap.setMetadata(image.HdrMetadataKey.HDR_METADATA_TYPE, image.HdrMetadataType.BASE);
  gainmappixelMap.setColorSpace(colorSpaceDISPLAY_P3);
  gainmappixelMap.setMetadata(image.HdrMetadataKey.HDR_METADATA_TYPE, image.HdrMetadataType.GAINMAP);
  hdrpixelMap.setColorSpace(colorSpaceBT2020_HLG);
  hdrpixelMap.setMetadata(image.HdrMetadataKey.HDR_METADATA_TYPE, image.HdrMetadataType.ALTERNATE);
  ```

#### Procedure on the Native Side

1. Add the header files.
  ```
  #include <multimedia/image_framework/image_mdk_common.h>
  #include <multimedia/image_framework/image_pixel_map_mdk.h>
  #include <multimedia/image_framework/image/pixelmap_native.h>
  #include <multimedia/video_processing_engine/image_processing.h>
  #include <multimedia/video_processing_engine/image_processing_types.h>
  #include <native_color_space_manager/native_color_space_manager.h>
  ```
2. (Optional) Initialize the environment.
  This is usually executed on the initial use within a process to preemptively handle certain time-consuming operations.
  ```
  ImageProcessing_ErrorCode ret =  OH_ImageProcessing_InitializeEnvironment();
  ```
3. (Optional) Check for capability support. Perform this operation before using the corresponding capability.
  ```
  // Input format.
  ImageProcessing_ColorSpaceInfo SRC_INFO;
  ImageProcessing_ColorSpaceInfo DST_GAIN_INFO;
  ImageProcessing_ColorSpaceInfo DST_INFO;
  SRC_INFO.colorSpace = BT2020_HLG;
  SRC_INFO.metadataType = HDR_METADATA_TYPE_ALTERNATE;
  SRC_INFO.pixelFormat = PIXEL_FORMAT_RGBA_1010102;
  DST_INFO.colorSpace = DISPLAY_P3;
  DST_INFO.metadataType = HDR_METADATA_TYPE_BASE;
  DST_INFO.pixelFormat = PIXEL_FORMAT_RGBA_8888;
  DST_GAIN_INFO.colorSpace = DISPLAY_P3;
  DST_GAIN_INFO.metadataType = HDR_METADATA_TYPE_GAINMAP;
  DST_GAIN_INFO.pixelFormat = PIXEL_FORMAT_RGBA_8888;
  // Capability query.
  bool flag = OH_ImageProcessing_IsDecompositionSupported(&SRC_INFO, &DST_INFO, &DST_GAIN_INFO);
  ```
4. Create an 8-bit PixelMap.
  ```
  napi_value ImageProcessing::CreatePixelMap(napi_env env, napi_callback_info info)
  {
      napi_value udfVar = nullptr;
      napi_value pixelMap = nullptr;
      napi_value thisVar = nullptr;
      napi_value argValue[2] = {0};
      size_t argCount = 2;
      size_t count = 2;
      if (napi_get_cb_info(env, info, &argCount, argValue, &thisVar, nullptr) != napi_ok || argCount < count ||
          argValue[0] == nullptr || argValue[1] == nullptr) {
          return nullptr;
      }
      int32_t width = 0;
      int32_t height = 0;
      napi_get_value_int32(env, argValue[1], &width);
      napi_get_value_int32(env, argValue[0], &height);
      struct OhosPixelMapCreateOps createOps;
      createOps.width = width;
      createOps.height = height;
      int32_t rgba8888 = 3;
      createOps.pixelFormat = rgba8888;
      createOps.alphaType = 0;
  
      size_t bufferSize = createOps.width * createOps.height * 4;
      void *buff = malloc(bufferSize);
      int32_t res = OH_PixelMap_CreatePixelMapWithStride(env, createOps, (uint8_t *)buff, bufferSize, createOps.width * 4,
          &pixelMap);
      free(buff);
      OH_LOG_Print(LOG_APP, LOG_INFO, LOG_PRINT_DOMAIN, "createPixelMap",
          "OH_PixelMap_CreatePixelMapWithStride %{public}d", res);
      if (res != IMAGE_RESULT_SUCCESS || pixelMap == nullptr) {
          return udfVar;
      }
      return pixelMap;
  }
  ```
5. Convert the ArkTS PixelMap to a C++ PixelMap.
  ```
  OH_PixelmapNative* sdr = nullptr;
  OH_PixelmapNative_ConvertPixelmapNativeFromNapi(env, argValue[0], &sdr);
  OH_PixelmapNative* gainmap = nullptr;
  OH_PixelmapNative_ConvertPixelmapNativeFromNapi(env, argValue[1], &gainmap);
  OH_PixelmapNative* hdr = nullptr;
  OH_PixelmapNative_ConvertPixelmapNativeFromNapi(env, argValue[2], &hdr);
  ```
6. Create a module for converting HDR images from single-layer to double-layer.
  The application may create such a module by using the image processing engine. In the code snippet below, the following variables are used:
  - instance: image processing module instance.
  - IMAGE_PROCESSING_TYPE_DECOMPOSITION: conversion from single-layer HDR images to double-layer HDR images.
  - IMAGE_PROCESSING_SUCCESS: expected return value.
  ```
  OH_ImageProcessing* instance = nullptr;
  ret = OH_ImageProcessing_Create(&instance, IMAGE_PROCESSING_TYPE_DECOMPOSITION);
  ```
7. Execute the algorithm.
  ```
  ret = OH_ImageProcessing_Decompose(instance, hdr, sdr, gainmap);
  ```
8. Destroy the image processing instance.
  ```
  ret = OH_ImageProcessing_Destroy(instance);
  instance = nullptr;
  ```
9. Deinitialize the environment.
  ```
  ret = OH_ImageProcessing_DeinitializeEnvironment();
  ```

#### Complete Sample Code

ArkTS sample code:

- Sample code of decompose.ets

C++ sample code:

- [Sample code of CMakeLists.txt](https://gitcode.com/HarmonyOS_Samples/DocsSample_MultiMedia/blob/master/UsingImageProcessingToProcessImages/entry/src/main/cpp/CMakeLists.txt)
- [Sample code of ImageProcessing.h](https://gitcode.com/HarmonyOS_Samples/DocsSample_MultiMedia/blob/master/UsingImageProcessingToProcessImages/entry/src/main/cpp/ImageProcessing/ImageProcessing.h)
- [Sample code of ImageProcessing.cpp](https://gitcode.com/HarmonyOS_Samples/DocsSample_MultiMedia/blob/master/UsingImageProcessingToProcessImages/entry/src/main/cpp/ImageProcessing/ImageProcessing.cpp)
