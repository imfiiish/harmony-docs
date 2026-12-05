---
title: "image_processing_types.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-types-h
fileName: capi-image-processing-types-h
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Header Files"
updated: "2026-12-02 11:54:35"
---
# image_processing_types.h

#### Overview

The file declares the image processing types.

**File to include**: <multimedia/video_processing_engine/image_processing_types.h>

**Library**: libimage_processing.so

**System capability**: SystemCapability.Multimedia.VideoProcessingEngine

**Since**: 13

**Related module**: [ImageProcessing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-imageprocessing)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [ImageProcessing_ColorSpaceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-imageprocessing-imageprocessing-colorspaceinfo) | ImageProcessing_ColorSpaceInfo | Describes the color space information, which is used in Color Space Conversion (CSC) capability query. |
| [OH_ImageProcessing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-imageprocessing-oh-imageprocessing) | OH_ImageProcessing | Provides the declaration of the OH_ImageProcessing struct. To use it, first declare a null pointer of OH_ImageProcessing, and then initialize it by calling [OH_ImageProcessing_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_create). This function creates an image processing instance. Multiple instances can be created for different image processing tasks. |
| [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmapnative) | OH_PixelmapNative | Provides the declaration of the OH_PixelmapNative struct. |
| [OH_AVFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-avformat) | OH_AVFormat | Provides the declaration of the OH_AVFormat struct. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [ImageDetailEnhancer_QualityLevel](#imagedetailenhancer_qualitylevel) | ImageDetailEnhancer_QualityLevel | Enumerates the quality levels, which are used for detail enhancement. Corresponding key: IMAGE_DETAIL_ENHANCER_PARAMETER_KEY_QUALITY_LEVEL. |
| [ImageProcessing_ErrorCode](#imageprocessing_errorcode) | ImageProcessing_ErrorCode | Enumerates the error codes used in image processing. |

#### Variables

| Name | Description |
| --- | --- |
| const int32_t IMAGE_PROCESSING_TYPE_COLOR_SPACE_CONVERSION | Used to create an image processing instance for CSC. CSC includes conversion from single-layer HDR images to SDR images, conversion between SDR images, and conversion from SDR images to single-layer HDR images. Some capabilities are supported by vendors. Use [OH_ImageProcessing_IsColorSpaceConversionSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_iscolorspaceconversionsupported) to check whether a conversion can be performed between single-layer images. **Since**: 13 **Reference**: [OH_ImageProcessing_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_create) |
| const int32_t IMAGE_PROCESSING_TYPE_COMPOSITION | Used to create an image processing instance for converting a dual-layer HDR image into a single-layer HDR image. The instance provides the capability of converting dual-layer HDR images into single-layer HDR images. Some capabilities are supported by vendors. Use [OH_ImageProcessing_IsCompositionSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_iscompositionsupported) to check whether the conversion from a dual-layer HDR image into a single-layer HDR image is supported. **Since**: 13 **Reference**: [OH_ImageProcessing_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_create) |
| const int32_t IMAGE_PROCESSING_TYPE_DECOMPOSITION | Used to create an image processing instance for converting a single-layer HDR image into a dual-layer HDR image. The instance provides the capability of converting single-layer HDR images into dual-layer HDR images. Some capabilities are supported by vendors. Use [OH_ImageProcessing_IsDecompositionSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_isdecompositionsupported) to check whether the conversion from a single-layer HDR image into a dual-layer HDR image is supported. **Since**: 13 **Reference**: [OH_ImageProcessing_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_create) |
| const int32_t IMAGE_PROCESSING_TYPE_METADATA_GENERATION | Used to create an image processing instance for metadata generation. This variable generates the HDR Vivid metadata of a single-layer HDR image. Some capabilities are supported by vendors. If the capability is not supported, [OH_ImageProcessing_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_create) returns [IMAGE_PROCESSING_ERROR_UNSUPPORTED_PROCESSING](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-types-h#imageprocessing_errorcode). **Since**: 13 **Reference**: [OH_ImageProcessing_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_create) |
| const int32_t IMAGE_PROCESSING_TYPE_DETAIL_ENHANCER | Used to create an image processing instance for detail enhancement. This variable scales or resizes the image based on the specified image quality, or only enhances the image details to render the image without changing the resolution. **Since**: 13 **Reference**: [OH_ImageProcessing_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_create) |
| const char * IMAGE_DETAIL_ENHANCER_PARAMETER_KEY_QUALITY_LEVEL | Used to set the quality level for image detail enhancement. Use [ImageDetailEnhancer_QualityLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-types-h#imagedetailenhancer_qualitylevel) to obtain the quality level. Use [OH_ImageProcessing_SetParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_setparameter) to set the quality level. Use [OH_ImageProcessing_GetParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_getparameter) to obtain the quality level in use. **Since**: 13 |

#### Enum Description

#### ImageDetailEnhancer_QualityLevel

```
enum ImageDetailEnhancer_QualityLevel
```

**Description**

Enumerates the quality levels, which are used for detail enhancement.

Corresponding key: IMAGE_DETAIL_ENHANCER_PARAMETER_KEY_QUALITY_LEVEL.

**Since**: 13

| Enum Item | Description |
| --- | --- |
| IMAGE_DETAIL_ENHANCER_QUALITY_LEVEL_NONE | No detail enhancement. Supported input resolution (in px): [32, 3000] for width; [32, 3000] for height Supported output resolution (in px): [32, 3000] for width; [32, 3000] for height |
| IMAGE_DETAIL_ENHANCER_QUALITY_LEVEL_LOW | Low-quality detail enhancement, which features fast speed. This is the default value. Supported input resolution (in px): [32, 3000] for width; [32, 3000] for height Supported output resolution (in px): [32, 3000] for width; [32, 3000] for height |
| IMAGE_DETAIL_ENHANCER_QUALITY_LEVEL_MEDIUM | Medium-quality detail enhancement, which features moderate speed. Supported input resolution (in px): [32, 3000] for width; [32, 3000] for height Supported output resolution (in px): [32, 3000] for width; [32, 3000] for height |
| IMAGE_DETAIL_ENHANCER_QUALITY_LEVEL_HIGH | High-quality detail enhancement, which features slow speed. Supported input resolution (in px) in API version 13 to 22: [512, 2000] for width; [512, 2000] for height Supported output resolution (in px) in API version 13 to 22: [512, 2000] for width; [512, 2000] for height Supported input resolution (in px) in API version 23 and later: [180, 2000] for width; [180, 2000] for height Supported output resolution (in px) in API version 23 and later: [512, 2000] for width; [512, 2000] for height |

**See also**

[OH_ImageProcessing_SetParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_setparameter), [OH_ImageProcessing_GetParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_getparameter)

#### ImageProcessing_ErrorCode

```
enum ImageProcessing_ErrorCode
```

**Description**

Enumerates the error codes used in image processing.

**Since**: 13

| Enum Item | Description |
| --- | --- |
| IMAGE_PROCESSING_SUCCESS | The operation is successful. |
| IMAGE_PROCESSING_ERROR_INVALID_PARAMETER = 401 | An input parameter is invalid. This error code is returned in the following cases: 1. The input or output buffer is either invalid or empty. 2. The provided parameter is invalid or missing. 3. The type is invalid. For example, the type passed in the creation function does not exist. |
| IMAGE_PROCESSING_ERROR_UNKNOWN = 29200001 | An unknown error occurs. For example, the GPU computing or memcpy fails. |
| IMAGE_PROCESSING_ERROR_INITIALIZE_FAILED | The global environment, for example, the GPU environment, fails to be initialized. |
| IMAGE_PROCESSING_ERROR_CREATE_FAILED | Creating the image processing instance fails. For example, the total number of instances exceeds the upper limit. |
| IMAGE_PROCESSING_ERROR_PROCESS_FAILED | The processing fails. For example, the processing times out. |
| IMAGE_PROCESSING_ERROR_UNSUPPORTED_PROCESSING | The processing type is not supported. You can call OH_ImageProcessing_IsXXXSupported to check whether a specific processing type is supported. |
| IMAGE_PROCESSING_ERROR_OPERATION_NOT_PERMITTED | The operation is not allowed. For example, the function is called in an incorrect running state. |
| IMAGE_PROCESSING_ERROR_NO_MEMORY | Insufficient memory. |
| IMAGE_PROCESSING_ERROR_INVALID_INSTANCE | The image processing instance is invalid, for example, a null instance. |
| IMAGE_PROCESSING_ERROR_INVALID_VALUE | The input value is invalid. This error code is returned in the following cases: 1. The input or output image buffer is invalid. For example, the width (height) of the image buffer is too large or the color space is incorrect. 2. The parameter is invalid. For example, the parameter does not contain valid information, such as invalid quality level for detail enhancement. |
