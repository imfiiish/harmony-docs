---
title: "Interfaces (Others)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-i
fileName: arkts-apis-image-i
lang: en
section: "Guides and API references > API references > Media > Image Kit > ArkTS APIs > @ohos.multimedia.image (Image Processing)"
updated: "2026-12-02 11:54:39"
---
# Interfaces (Others)

This module provides multiple APIs for image processing, including image area data access, image information query, image decoding and encoding configuration, metadata management, and HDR synthesis. It is applicable to scenarios such as image decoding, encoding, metadata query, and HDR image processing.

The initial APIs of this module are supported since API version 6. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### PositionArea7+

Describes area information in an image.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Image.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| pixels | ArrayBuffer | No | No | Pixel data buffer. |
| offset | number | No | No | Offset for data reading, in bytes. |
| stride | number | No | No | Number of bytes from one row of pixels in memory to the next row of pixels in memory. The unit is bytes. |
| region | [Region](#region8) | No | No | Region information, used for region-based image data read/write. The specified region width plus the X coordinate cannot be greater than the width of the original image. The specified region height plus the Y coordinate cannot be greater than the height of the original image. |

#### ImageInfo

Basic image information.

**System capability**: SystemCapability.Multimedia.Image.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| size | [Size](#size) | No | No | Image size. **Atomic service API**: This API can be used in atomic services since API version 11. **Widget capability**: This API can be used in ArkTS widgets since API version 12. |
| density9+ | number | No | No | Pixel density. This unit is ppi (pixels/inch) **Atomic service API**: This API can be used in atomic services since API version 11. **Widget capability**: This API can be used in ArkTS widgets since API version 12. |
| stride11+ | number | No | No | Stride (row stride), the space occupied by each row of pixels in memory, in bytes. The stride must be greater than or equal to image width × bytes per pixel. **Atomic service API**: This API can be used in atomic services since API version 11. **Widget capability**: This API can be used in ArkTS widgets since API version 12. |
| pixelFormat12+ | [PixelMapFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#pixelmapformat7) | No | No | Pixel format. **Atomic service API**: This API can be used in atomic services since API version 12. **Widget capability**: This API can be used in ArkTS widgets since API version 12. |
| alphaType12+ | [AlphaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#alphatype9) | No | No | Alpha type. **Atomic service API**: This API can be used in atomic services since API version 12. **Widget capability**: This API can be used in ArkTS widgets since API version 12. |
| mimeType12+ | string | No | No | Actual image format (MIME type). The supported formats for image decoding and image encoding are different. Do not directly use the actual image format obtained after decoding as the value of **format** in [PackingOption](#packingoption) during image encoding. You can check the supported format ranges for decoding and encoding using **supportedFormats** in the ImageSource [properties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagesource#properties) and **supportedFormats** in the ImagePacker[properties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagepacker#properties). |
| isHdr12+ | boolean | No | No | Whether the image is an HDR image. The value **true** means an HDR image, and **false** means an SDR image. For [ImageSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagesource), this parameter specifies whether the source image is in HDR format. For [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap), this parameter specifies whether the decoded PixelMap is in HDR format. |

#### Size

Describes the size of an image.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Image.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| height | number | No | No | Height of an image or region. The unit is px. The value is a positive integer. |
| width | number | No | No | Width of an image or area. The unit is px. The value is a positive integer. |

#### HdrComposeOptions23+

Options for HDR image composition.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Image.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| desiredPixelFormat | [PixelMapFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#pixelmapformat7) | No | Yes | Pixel format for image composition. The RGBA_1010102, YCBCR_P010, and YCRCB_P010 formats are supported. |

#### AuxiliaryPictureInfo13+

Describes the auxiliary picture information.

**System capability**: SystemCapability.Multimedia.Image.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| auxiliaryPictureType | [AuxiliaryPictureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#auxiliarypicturetype13) | No | No | Auxiliary picture type. |
| size | [Size](#size) | No | No | Image size. |
| rowStride | number | No | No | Row stride. The unit is bytes. The value must be greater than or equal to the number of bytes occupied by the pixel data per row in the image. If this requirement is not met, data reading exceptions may occur. |
| pixelFormat | [PixelMapFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#pixelmapformat7) | No | No | Pixel format. |
| colorSpace | [colorSpaceManager.ColorSpaceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-colorspacemanager#colorspacemanager) | No | No | Color space. |

#### SourceOptions9+

Defines image source initialization options.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Image.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| sourceDensity | number | No | No | Pixel density of the image resource. This unit is ppi (pixels/inch) If **desiredSize** is not set in [DecodingOptions](#decodingoptions7) and **SourceOptions.sourceDensity** and **DecodingOptions.fitDensity** are not 0, the PixelMap output after decoding will be scaled. The formula for calculating the width after scaling is as follows (the same applies to the height): (width * fitDensity + (sourceDensity >> 1)) / sourceDensity. |
| sourcePixelFormat | [PixelMapFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#pixelmapformat7) | No | Yes | Image pixel format. The default value is **UNKNOWN**. |
| sourceSize | [Size](#size) | No | Yes | Image pixel size. The default value is null. |

#### InitializationOptions8+

Defines PixelMap initialization options.

**System capability**: SystemCapability.Multimedia.Image.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| alphaType9+ | [AlphaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#alphatype9) | No | Yes | Alpha type. The default value is **IMAGE_ALPHA_TYPE_PREMUL**. **Atomic service API**: This API can be used in atomic services since API version 11. **Widget capability**: This API can be used in ArkTS widgets since API version 12. |
| editable | boolean | No | Yes | Whether the image pixels are editable. **true** if editable, **false** otherwise. If it is set to **false**, the image rendering and transmission performance can be improved, but the image cannot be edited again. For example, the writePixels operation will fail. The default value is **false**. **Atomic service API**: This API can be used in atomic services since API version 11. **Widget capability**: This API can be used in ArkTS widgets since API version 12. |
| srcPixelFormat12+ | [PixelMapFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#pixelmapformat7) | No | Yes | Pixel format of the input buffer data. The default value is **BGRA_8888**. |
| pixelFormat | [PixelMapFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#pixelmapformat7) | No | Yes | Pixel format of the generated PixelMap. The default value is **RGBA_8888**. **Atomic service API**: This API can be used in atomic services since API version 11. **Widget capability**: This API can be used in ArkTS widgets since API version 12. |
| scaleMode9+ | [ScaleMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#scalemode9) | No | Yes | Scale mode. The default value is **FIT_TARGET_SIZE**. **Atomic service API**: This API can be used in atomic services since API version 11. **Widget capability**: This API can be used in ArkTS widgets since API version 12. |
| size | [Size](#size) | No | No | Size of the created image. The width and height must be positive integers. **Atomic service API**: This API can be used in atomic services since API version 11. **Widget capability**: This API can be used in ArkTS widgets since API version 12. |

#### DecodingOptions7+

Describes the image decoding options.

**System capability**: SystemCapability.Multimedia.Image.ImageSource

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| sampleSize | number | No | Yes | Sampling size of the thumbnail. The default value is **1**. Currently, the value can only be **1**. **Atomic service API**: This API can be used in atomic services since API version 11. **Widget capability**: This API can be used in ArkTS widgets since API version 12. |
| rotate | number | No | Yes | Rotation angle. The unit is degrees. The default value is **0**. **Atomic service API**: This API can be used in atomic services since API version 11. **Widget capability**: This API can be used in ArkTS widgets since API version 12. |
| editable | boolean | No | Yes | Whether the image pixels are editable. **true** if editable, **false** otherwise. The default value is **false**. If it is set to **false**, the image rendering and transmission performance is improved, but the image cannot be edited. For example, the writePixels operation will fail. **Atomic service API**: This API can be used in atomic services since API version 11. **Widget capability**: This API can be used in ArkTS widgets since API version 12. |
| desiredSize | [Size](#size) | No | Yes | Expected output size. The value must be a positive integer and defaults to the original image size. If the output size is different from the original size, the output is stretched or scaled to the specified size. Note: If both **desiredSize** and **desiredRegion** are passed to the decoding API, you must also include **cropAndScaleStrategy** to determine whether to crop or scale first. **CROP_FIRST** is recommended. **Atomic service API**: This API can be used in atomic services since API version 11. **Widget capability**: This API can be used in ArkTS widgets since API version 12. |
| desiredRegion | [Region](#region8) | No | Yes | Rectangle specified by **Region** in the decoded image. When the original image is large and only a specific part of the image is required, you can set this parameter to improve performance. The default value is the original image size. Note: If both **desiredSize** and **desiredRegion** are passed to the decoding API, you must also include **cropAndScaleStrategy** to determine whether to crop or scale first. **CROP_FIRST** is recommended. **Atomic service API**: This API can be used in atomic services since API version 11. **Widget capability**: This API can be used in ArkTS widgets since API version 12. |
| desiredPixelFormat | [PixelMapFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#pixelmapformat7) | No | Yes | Pixel format for decoding. The default value is **RGBA_8888**. The supported target pixel format depends on the input image format, **desiredDynamicRange**, and device capability. For details, see [Setting the Output Pixel Format for Decoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-decoding#setting-the-output-pixel-format-for-decoding). **Atomic service API**: This API can be used in atomic services since API version 11. **Widget capability**: This API can be used in ArkTS widgets since API version 12. |
| index | number | No | Yes | Index of the image to decode. The default value is **0**, indicating the first image. If this parameter is set to N, the (N+1)th image is used. For single-frame images, the value is always **0**. For multi-frame images such as animations, the value ranges from 0 to (Number of frames – 1). **Atomic service API**: This API can be used in atomic services since API version 11. **Widget capability**: This API can be used in ArkTS widgets since API version 12. |
| fitDensity9+ | number | No | Yes | Image pixel density. This unit is ppi (pixels/inch) The default value is **0**. **Atomic service API**: This API can be used in atomic services since API version 11. **Widget capability**: This API can be used in ArkTS widgets since API version 12. |
| desiredColorSpace11+ | [colorSpaceManager.ColorSpaceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-colorspacemanager#colorspacemanager) | No | Yes | Target color space. The default value is **UNKNOWN**. |
| desiredDynamicRange12+ | [DecodingDynamicRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#decodingdynamicrange12) | No | Yes | Desired dynamic range. The default value is **SDR**. This property cannot be set for an ImageSource created using [CreateIncrementalSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-f#imagecreateincrementalsource9). By default, the image source is decoded as SDR content. If the platform does not support HDR, the setting is invalid and the content is decoded as SDR content by default. |
| cropAndScaleStrategy18+ | [CropAndScaleStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#cropandscalestrategy18) | No | Yes | If **desiredRegion** and **desiredSize** are both specified, the order of cropping and scaling is determined. Only **SCALE_FIRST** and **CROP_FIRST** are supported. |

#### DecodingOptionsForPicture13+

Describes the image decoding options.

**System capability**: SystemCapability.Multimedia.Image.ImageSource

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| desiredAuxiliaryPictures | Array<[AuxiliaryPictureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#auxiliarypicturetype13)> | No | No | Auxiliary picture type. If no auxiliary picture type is specified or an empty array is passed, the system decodes all available auxiliary picture types. To exclude all auxiliary picture, you can decode the auxiliary picture to a PixelMap and use the PixelMap to create a Picture that contains only the main picture. |
| desiredSizeForMainPixelMap24+ | [Size](#size) | No | Yes | Expected size of the main image. The value must be a positive integer. The default value is the original size of the main image. The unit is px. If the original size of the main picture is different from the specified size, the main picture is stretched or scaled to the specified size. The width and height of the auxiliary picture are scaled in the same proportion as those of the main picture. **Model restriction**: This API can be used only in the stage model. |
| desiredPixelFormat24+ | [PixelMapFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#pixelmapformat7) | No | Yes | Pixel format for decoding. The default value is **RGBA_8888**. Only RGBA_8888, BGRA_8888, RGB_565, NV12, and NV21 are supported. If an unsupported pixel format is set, a decoding failure is returned. **Model restriction**: This API can be used only in the stage model. |

#### DecodingOptionsForThumbnail

Thumbnail decoding options.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Image.ImageSource

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| generateThumbnailIfAbsent | boolean | No | Yes | Whether to generate a thumbnail when the image does not have one. The value **true** indicates yes, and the value **false** indicates no. The default value is **true**. If the image file does not contain a thumbnail and **generateThumbnailIfAbsent** is set to **false**, **undefined** is returned (error code [**7700303**](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-image#section7700303-image-does-not-contain-thumbnail-data) is reported). |
| maxGeneratedPixelDimension | number | No | Yes | Maximum side length (the larger of the width and height) for generating thumbnails. The shorter side is scaled proportionally to the longer side. This parameter is valid only when **generateThumbnailIfAbsent** is set to **true**. The value must be an integer. The default value is **512**. Both the width and height of the generated thumbnail are limited to **maxGeneratedPixelDimension**. If the calculated thumbnail width or height is less than 1 pixel (rounded down to 0), no thumbnail will be generated. The unit is px. |

#### Region8+

Describes the region information.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Image.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| size | [Size](#size) | No | No | Region size. |
| x | number | No | No | X-coordinate of the pixel at the top-left corner of the region. The unit is px. |
| y | number | No | No | Y-coordinate of the pixel at the top-left corner of the region. The unit is px. |

#### PackingSizeLimit

Maximum size for image encoding.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Image.ImagePacker

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| maxSize | [Size](#size) | No | No | Maximum encoding size. When the specified width or height is greater than 0, and the original image size exceeds the limit, the image will be scaled while maintaining the original aspect ratio to ensure that the image size does not exceed this boundary. The default value is {width: 0, height: 0}, indicating that the encoding size is not limited. The unit is px. |
| level | [AntiAliasingLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#antialiasinglevel12) | No | No | Anti-aliasing level used for scaling. The default value is **AntiAliasingLevel.NONE**. |

#### PackingOption

Describes the options for image encoding.

**System capability**: SystemCapability.Multimedia.Image.ImagePacker

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| format | string | No | No | Format of the packed image. - When [the input is ImageSource or PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-encoding), the following formats are supported: image/jpeg, image/webp, image/png, image/heic (or image/heif)12+, image/sdr_astc_4x418+, image/sdr_sut_superfast_4x418+ (depending on the hardware), and image/hdr_astc_4x420+. - When [the input is Picture](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-picture-encoding), only image/jpeg and image/heic (or image/heif)12+ are supported. - GIF image encoding requires input of multiple **PixelMap** objects, with the format specified as image/gif. The encoding can be performed using [packToDataFromPixelmapSequence](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagepacker#packtodatafrompixelmapsequence18) or [packToFileFromPixelmapSequence](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagepacker#packtofilefrompixelmapsequence18). **NOTE**: The JPEG format does not support the alpha channel. If the JPEG format with the alpha channel is used for data encoding, the transparent color turns black. **Atomic service API**: This API can be used in atomic services since API version 11. |
| quality | number | No | No | 1. Quality of the output image set. This parameter takes effect only for JPEG and HEIF images. The value range is [0, 100]. The value **0** means the lowest quality, and **100** means the highest quality. The higher the quality, the larger the space occupied by the generated image. WebP and PNG images are lossless. 2. In the case of sdr_astc_4x4 encoding, the parameter can be set to **92** and **85**. 3. In the case of sut encoding, the parameter can be set to **92**. 4. (Available since API version 20) In the case of hdr_astc_4x4 encoding, the parameter can be set to **85**. **Atomic service API**: This API can be used in atomic services since API version 11. |
| bufferSize9+ | number | No | Yes | Size of the buffer for receiving the encoded data, in bytes. If it is not set, the default size is 25 MB. If the size of the encoded image exceeds 25 MB, you need to specify the buffer size. The value of **bufferSize** must be greater than the size of the encoded image. The use of [packToFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagepacker#packtofile11) is not restricted by this parameter. **Atomic service API**: This API can be used in atomic services since API version 11. |
| desiredDynamicRange12+ | [PackingDynamicRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#packingdynamicrange12) | No | Yes | Desired dynamic range. The default value is **SDR**. |
| needsPackProperties12+ | boolean | No | Yes | Whether encoding image property information, for example, Exif, is required. **true** if required, **false** otherwise. The default value is **false**. |
| maxEmbedThumbnailDimension | number | No | Yes | Maximum side length (the larger of the width and height) for generating thumbnails during encoding. The shorter side is scaled proportionally to the longer side. This parameter is valid only when **needsPackProperties** is set to **true**. The value must be an integer. The default value is **0**. If this parameter is not specified or the thumbnail width or height calculated based on the value of this parameter is 0, no thumbnail will be generated during encoding. The unit is px. **Since**: 26.0.0 **Model restriction**: This API can be used only in the stage model. |
| tiffPackingOptions | [PackingOptionsForTiff](#packingoptionsfortiff) | No | Yes | TIFF image encoding options. **Since**: 26.0.0 **Model restriction**: This API can be used only in the stage model. |
| backgroundColor | number | No | Yes | Background color for filling the transparent region during encoding. When the image pixel format is RGBA_8888 and the target encoding format does not support transparency (such as "image/jpeg" or "image/heif"), the transparent regions will be filled with the specified background color (format: 0xRRGGBB). The default value is **0** (black). Formats that support transparency, such as PNG and WebP, ignore this parameter. Color range: 0x000000 – 0xFFFFFF **Since**: 26.0.0 **Model restriction**: This API can be used only in the stage model. |
| sizeLimit | PackingSizeLimit | No | Yes | Maximum size limit for the encoded output image. When the original image width or height exceeds the **maxSize** limit, the image is scaled down proportionally while maintaining the aspect ratio, ensuring that the output image size does not exceed the specified boundary. The scaling algorithm used is controlled by the **level** parameter. If this parameter is not specified, or if the output image width or height calculated based on **maxSize** is **0**, the image is encoded at its original size. The unit is px. Parameter rules: - maxSize = {0, 0}: No limit on maximum encoding size; the image is encoded at its original size. - maxSize.width > 0 and maxSize.height <= 0: The maximum width is limited, and the height is unlimited (using the original image height). - maxSize.width <= 0 and maxSize.height > 0: The maximum height is limited, and the width is unlimited (using the original image width). - maxSize.width > 0 and maxSize.height > 0: Both the width and height are limited, and the smaller scaling ratio is applied. Default value: {maxSize: {width: 0, height: 0}, level: AntiAliasingLevel.NONE} **Since**: 26.0.0 **Model restriction**: This API can be used only in the stage model. |
| needsPackGPS | boolean | No | Yes | Whether to retain the GPS privacy information during encoding. The value **true** indicates yes The value **false** indicates no. (This setting takes effect only when the source image contains EXIF and **needsPackProperties** is set to true.) The default value is **true**. **Since**: 26.0.0 **Model restriction**: This API can be used only in the stage model. |

#### PackingOptionsForSequence18+

Defines the options for encoding animated images.

**System capability**: SystemCapability.Multimedia.Image.ImagePacker

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| frameCount | number | No | No | Number of frames specified in GIF encoding. |
| delayTimeList | Array<number> | No | No | Delay time of each frame in GIF encoding. The value must be greater than 0. - The unit is 10 ms. For example, if this parameter is set to 10, the actual delay per frame is 100 ms. If the array length is less than **frameCount**, the last value in the array will be used for the remaining frames. |
| disposalTypes | Array<number> | No | Yes | Array that defines how each image frame transitions. If the array length is less than **frameCount**, the last value in the array will be used for the remaining frames. The values can be: - **0**: No operation is required. - **1**: Keeps the image unchanged. - **2**: Restores the background color. - **3**: Restores to the previous state. |
| loopCount | number | No | Yes | Number of times that the output image in GIF encoding loops. The value range is [0, 65535]. The value **0** means an infinite loop. If this field is not carried, loop playback is not performed. |

#### ImagePropertyOptions11+

Describes the image properties.

**System capability**: SystemCapability.Multimedia.Image.ImageSource

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| index | number | No | Yes | Index of the image. The default value is **0**. |
| defaultValue | string | No | Yes | Default property value. The default value is null. |

#### Component9+

Describes the color components of an image.

**System capability**: SystemCapability.Multimedia.Image.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| componentType | [ComponentType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#componenttype9) | Yes | No | Color component type. |
| rowStride | number | Yes | No | Row stride. The unit is bytes. The camera preview stream data needs to be read by stride. For details, see [Using ImageReceiver to Receive Images](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-receiver). |
| pixelStride | number | Yes | No | Pixel stride. The unit is bytes. |
| byteBuffer | ArrayBuffer | Yes | No | Component buffer. |

#### HdrStaticMetadata12+

Describes the static metadata keys, that is, the values available for **HDR_STATIC_METADATA** in [HdrMetadataKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#hdrmetadatakey12).

**System capability**: SystemCapability.Multimedia.Image.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| displayPrimariesX | Array<number> | No | No | Normalized X coordinates of the display device's three primary colors. The array length is 3, stored in R, G, B order. The unit is 0.00002. The value range is [0.0, 0.99998]. |
| displayPrimariesY | Array<number> | No | No | Normalized Y coordinates of the display device's three primary colors. The array length is 3, stored in R, G, B order. The unit is 0.00002. The value range is [0.0, 0.99998]. |
| whitePointX | number | No | No | Normalized X coordinate of the white point. The unit is 0.00002. The value range is [0.0, 0.99998]. |
| whitePointY | number | No | No | Normalized Y coordinate of the white point. The unit is 0.00002. The value range is [0.0, 0.99998]. |
| maxLuminance | number | No | No | Maximum luminance of the main monitor. Floating-point number. The unit is 1. The value range is [0, 65535]. The unit is nits. |
| minLuminance | number | No | No | Minimum luminance of the main monitor. The unit is 0.0001. The value range is [0, 6.5535]. The unit is nits. |
| maxContentLightLevel | number | No | No | Maximum luminance of the displayed content. Floating-point number. The unit is 1. The value range is [0, 65535]. The unit is nits. |
| maxFrameAverageLightLevel | number | No | No | Maximum average luminance of the displayed content. Floating-point number. The unit is 1. The value range is [0, 65535]. The unit is nits. |

#### GainmapChannel12+

Data content of a single channel in the HDR gain map, as defined in ISO 21496-1.

**System capability**: SystemCapability.Multimedia.Image.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| gainmapMax | number | No | No | Maximum value of the gain map. The value is a floating-point number in the range (0, +∞) and must be greater than **gainmapMin**. For details, see ISO 21496-1. |
| gainmapMin | number | No | No | Minimum value of the gain map. The value is a floating-point number, and can be **0** or a negative value but must be less than **gainmapMax**. For details, see ISO 21496-1. |
| gamma | number | No | No | Gamma correction value of the gain curve. The value is a floating-point number in the range (0, +∞). For details, see ISO 21496-1. |
| baseOffset | number | No | No | Offset of the base image. Floating-point number. For details, see ISO 21496-1. |
| alternateOffset | number | No | No | Offset of the alternative image. Floating-point number. For details, see ISO 21496-1. |

#### ImageMetadata23+

Describes the image metadata set.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Image.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| exifMetadata | [ExifMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-exifmetadata) | No | Yes | Exif metadata. |
| makerNoteHuaweiMetadata | [MakerNoteHuaweiMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-makernotehuaweimetadata) | No | Yes | Photo metadata from Huawei cameras. |
| heifsMetadata | [HeifsMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-heifsmetadata) | No | Yes | HEIF image sequence metadata. |
| webPMetadata24+ | [WebPMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-webpmetadata) | No | Yes | WebP image metadata class, which is used to store image metadata. |
| dngMetadata24+ | [DngMetadata](#dngmetadata24) | No | Yes | DNG image metadata. |
| gifMetadata | [GifMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-gifmetadata) | No | Yes | GIF image metadata. **Since**: 26.0.0 |
| tiffMetadata | [TiffMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-tiffmetadata) | No | Yes | TIFF image metadata. **Since**: 26.0.0 |
| jfifMetadata | [JfifMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-jfifmetadata) | No | Yes | JFIF image metadata. **Since**: 26.0.0 |
| pngMetadata | [PngMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pngmetadata) | No | Yes | PNG image metadata. **Since**: 26.0.0 |
| xmpMetadata | [XMPMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-xmpmetadata) | No | Yes | XMP metadata. **Since**: 26.0.0 |
| avisMetadata | [AvisMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-avismetadata) | No | Yes | AVIS image metadata. **Since**: 26.0.0 |

#### DngMetadata24+

DNG image metadata class, which is used to store image metadata.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Image.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| dngVersion | number[] | Yes | Yes | Version number of the DNG image. |
| dngBackwardVersion | number[] | Yes | Yes | Minimum backward-compatible version number of the DNG file. |
| uniqueCameraModel | string | Yes | Yes | Unique model ID of the camera, which is used to distinguish different devices. |
| localizedCameraModel | string | Yes | Yes | Localized camera model name. |
| cfaPlaneColor | number[] | Yes | Yes | Color channel definition for each Color Filter Array (CFA) plane. |
| cfaLayout | number | Yes | Yes | CFA layout type. |
| linearizationTable | number[] | Yes | Yes | Linearization lookup table, which is used to map raw sensor values to the linear light intensity. |
| blackLevelRepeatDim | number[] | Yes | Yes | Black level repetition dimension. |
| blackLevel | number[] | Yes | Yes | Encoding level in zero illumination. |
| blackLevelDeltaH | number[] | Yes | Yes | Horizontal black level correction increment. |
| blackLevelDeltaV | number[] | Yes | Yes | Vertical black level correction increment. |
| whiteLevel | number[] | Yes | Yes | White level, indicating the maximum valid output of the sensor. |
| defaultScale | number[] | Yes | Yes | Default scaling ratio. The format is [Horizontal scaling ratio, Vertical scaling ratio]. |
| defaultCropOrigin | number[] | Yes | Yes | Coordinates (x, y) of the upper left corner of the default crop area. |
| defaultCropSize | number[] | Yes | Yes | Width and height of the default crop area. |
| colorMatrix1 | number[] | Yes | Yes | Color transformation matrix under the first calibration illuminant. |
| colorMatrix2 | number[] | Yes | Yes | Color transformation matrix under the second calibration illuminant. |
| cameraCalibration1 | number[] | Yes | Yes | Camera transformation matrix under the first calibration illuminant. |
| cameraCalibration2 | number[] | Yes | Yes | Camera transformation matrix under the second calibration illuminant. |
| reductionMatrix1 | number[] | Yes | Yes | Dimension reduction matrix under the first calibration illuminant. |
| reductionMatrix2 | number[] | Yes | Yes | Dimension reduction matrix under the second calibration illuminant. |
| analogBalance | number[] | Yes | Yes | Analog gain balance coefficient. |
| asShotNeutral | number[] | Yes | Yes | Neutral white point at capture. |
| asShotWhiteXY | number[] | Yes | Yes | CIE (1931 color space) x-y chromaticity coordinates of the white point at capture. |
| baselineExposure | number | Yes | Yes | Baseline exposure compensation value, in EV. |
| baselineNoise | number | Yes | Yes | Baseline noise level. |
| baselineSharpness | number | Yes | Yes | Baseline sharpness gain. |
| bayerGreenSplit | number | Yes | Yes | Separation degree of the two green channels in a Bayer image. |
| linearResponseLimit | number | Yes | Yes | Linear response upper limit. |
| cameraSerialNumber | string | Yes | Yes | Camera serial number. |
| lensInfo | number[] | Yes | Yes | Lens information. |
| chromaBlurRadius | number | Yes | Yes | Chrominance blur radius. The unit is px. |
| antiAliasStrength | number | Yes | Yes | Anti-aliasing filter strength. |
| shadowScale | number | Yes | Yes | Shadow region scaling factor. |
| dngPrivateData | ArrayBuffer | Yes | Yes | Vendor-specific data block. |
| makerNoteSafety | boolean | Yes | Yes | Whether the EXIF MakerNote is secure and can be retained. The value **true** indicates yes, and the value **false** indicates no. |
| calibrationIlluminant1 | number | Yes | Yes | Type of the first calibration illuminant. |
| calibrationIlluminant2 | number | Yes | Yes | Type of the second calibration illuminant. |
| bestQualityScale | number | Yes | Yes | Scaling ratio for the optimal image quality. |
| rawDataUniqueID | string | Yes | Yes | Unique ID of the raw image data. |
| originalRawFileName | string | Yes | Yes | Original raw file name. |
| originalRawFileData | ArrayBuffer | Yes | Yes | Complete data of the original raw file. |
| activeArea | number[] | Yes | Yes | Valid image area. |
| maskedAreas | number[] | Yes | Yes | List of masked areas. |
| asShotICCProfile | ArrayBuffer | Yes | Yes | ICC color profile used at capture. |
| asShotPreProfileMatrix | number[] | Yes | Yes | Pre-transformation matrix before the ICC color profile is applied. |
| currentICCProfile | ArrayBuffer | Yes | Yes | ICC color profile in use. |
| currentPreProfileMatrix | number[] | Yes | Yes | Pre-transformation matrix used before the current ICC color profile. |
| colorimetricReference | number | Yes | Yes | Chromaticity reference standard. |
| cameraCalibrationSignature | string | Yes | Yes | Camera calibration signature. |
| profileCalibrationSignature | string | Yes | Yes | Profile calibration signature. |
| extraCameraProfiles | number[] | Yes | Yes | List of additional camera profile indexes. |
| asShotProfileName | string | Yes | Yes | Name of the profile used at capture. |
| noiseReductionApplied | number | Yes | Yes | Applied noise reduction intensity level. |
| profileName | string | Yes | Yes | Color profile name. |
| profileHueSatMapDims | number[] | Yes | Yes | Dimensions of the hue/saturation mapping table. |
| profileHueSatMapData1 | number[] | Yes | Yes | First set of hue/saturation mapping table data. |
| profileHueSatMapData2 | number[] | Yes | Yes | Second set of hue/saturation mapping table data. |
| profileToneCurve | number[] | Yes | Yes | Tone curve of the profile. |
| profileEmbedPolicy | number | Yes | Yes | Profile embedding policy. |
| profileCopyright | string | Yes | Yes | Profile copyright information. |
| forwardMatrix1 | number[] | Yes | Yes | First forward transformation matrix. |
| forwardMatrix2 | number[] | Yes | Yes | Second forward transformation matrix. |
| previewApplicationName | string | Yes | Yes | Name of the application that generates the preview image. |
| previewApplicationVersion | string | Yes | Yes | Version of the application that generates the preview image. |
| previewSettingsName | string | Yes | Yes | Name of the preview image processing configuration. |
| previewSettingsDigest | string | Yes | Yes | MD5 digest of the preview image configuration. |
| previewColorSpace | number | Yes | Yes | Color space of the preview image. |
| previewDateTime | string | Yes | Yes | Preview image generation time. |
| rawImageDigest | string | Yes | Yes | MD5 digest of the raw image data. |
| originalRawFileDigest | string | Yes | Yes | MD5 digest of the original raw file data. |
| subTileBlockSize | number[] | Yes | Yes | Block length and width for image titled storage. |
| rowInterleaveFactor | number | Yes | Yes | Row interleaving factor. |
| profileLookTableDims | number[] | Yes | Yes | **ProfileLookTableData** dimensions. |
| profileLookTableData | number[] | Yes | Yes | Color table data. |
| opcodeList1 | ArrayBuffer | Yes | Yes | First operation code list. |
| opcodeList2 | ArrayBuffer | Yes | Yes | Second operation code list. |
| opcodeList3 | ArrayBuffer | Yes | Yes | Third operation code list. |
| noiseProfile | number[] | Yes | Yes | Noise profile parameters. |
| originalDefaultFinalSize | number[] | Yes | Yes | Original default final output dimensions. |
| originalBestQualityFinalSize | number[] | Yes | Yes | Original output dimensions for optimal image quality. |
| originalDefaultCropSize | number[] | Yes | Yes | Original default crop dimensions. |
| profileHueSatMapEncoding | number | Yes | Yes | Encoding mode of the hue/saturation mapping table. |
| profileLookTableEncoding | number | Yes | Yes | Color table encoding mode. |
| baselineExposureOffset | number | Yes | Yes | Baseline exposure offset, in EV. |
| defaultBlackRender | number | Yes | Yes | Default black field rendering mode. |
| newRawImageDigest | string | Yes | Yes | New MD5 digest of the update raw image data. |
| rawToPreviewGain | number | Yes | Yes | Gain ratio of the main raw image to the preview image. |
| defaultUserCrop | number[] | Yes | Yes | Default user crop area. |

#### HdrGainmapMetadata12+

Describes the metadata keys used by a gain map, that is, the values available for **HDR_GAINMAP_METADATA** in [HdrMetadataKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#hdrmetadatakey12). For details, see ISO 21496-1.

**System capability**: SystemCapability.Multimedia.Image.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| writerVersion | number | No | No | Version of the metadata editor. |
| miniVersion | number | No | No | Minimum version required for metadata parsing. |
| gainmapChannelCount | number | No | No | Number of color channels of the gain map. The value can be **1** or **3**. When the value is **3**, the metadata values of the RGB channels are different. When the value is **1**, the metadata values of the RGB channels are the same. For details, see ISO 21496-1. |
| useBaseColorFlag | boolean | No | No | Whether to use the color space of the base image. The value **true** indicates yes, and the value **false** indicates no. For details, see ISO 21496-1. |
| baseHeadroom | number | No | No | Brightening ratio of the base image. The value range is [1.0, +∞). For details, see ISO 21496-1. |
| alternateHeadroom | number | No | No | Brightening ratio of the alternative image. The value range is [1.0, +∞). For details, see ISO 21496-1. |
| channels | Array<[GainmapChannel](#gainmapchannel12)> | No | No | Data of each channel. The length is 3. The data is stored in the R, G, and B channels. For details, see ISO 21496-1. |

#### ImageReceiverOptions23+

Defines the initialization options for **ImageReceiver**.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Image.ImageReceiver

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| size | [Size](#size) | No | Yes | Image size (including width and height). Both the width and height values must be greater than 0. The unit is px. This parameter does not affect the size of the received image. The actual returned size is determined by the producer, for example, the camera. |
| capacity | number | No | Yes | Maximum number of images that can be accessed concurrently. The value must be a positive integer less than or equal to 64. This parameter is used only as an expected value. The actual capacity depends on the device hardware. |

#### ImageBufferData23+

Saves the pointer to the image buffer data as well as the row stride and pixel stride information of different color components.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Image.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| rowStride | number[] | Yes | No | Row stride of the color component. The unit is bytes. This property is meaningless for encoded images such as JPEG images. The camera preview stream data needs to be read by row stride. For details, see [Using ImageReceiver to Receive Images](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-receiver). |
| pixelStride | number[] | Yes | No | Pixel stride of the color component. The unit is bytes. This property is meaningless for encoded images such as JPEG images. |
| byteBuffer | ArrayBuffer | Yes | No | Image buffer. |

#### ImageRawData24+

Describes the image raw data.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Image.ImageSource

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| buffer | ArrayBuffer | No | No | Image buffer. |
| bitsPerPixel | number | No | No | Number of bits occupied by each pixel in the buffer data, in bits. |

#### XMPTag

Describes the XMP tag information.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Image.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| xmpNamespace | [XMPNamespace](#xmpnamespace) | No | No | XMP namespace. |
| name | string | No | No | XMP tag name. |
| type | [XMPTagType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#xmptagtype) | No | No | XMP tag type. |
| value | string | No | Yes | XMP tag value. |

#### XMPNamespace

Describes the XMP namespace.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Image.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| uri | string | No | No | XMP namespace URI. |
| prefix | string | No | No | XMP namespace prefix. |

#### XMPEnumerateOptions

Describes XMP enumeration options.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Image.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| isRecursive | boolean | No | Yes | Whether to perform recursive traversal. The value **true** indicates to perform recursive traversal. The value **false** indicates to traverse only direct child nodes. The default value is **false**. |
| onlyQualifier | boolean | No | Yes | Whether to traverse only qualifier nodes. The value **true** indicates to traverse only qualifier nodes. The value **false** indicates to traverse all nodes. The default value is **false**. |

#### BinaryBufferInfo

Describes the information and data in the binary image buffer.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Image.ImagePacker

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| size | [Size](#size) | No | No | Image size, including the width and height. |
| data | ArrayBuffer | No | No | Image data buffer, containing binary image data. |
| bytesPerRow | number | No | Yes | Number of bytes per row. If it is not specified, the value is calculated as (width + 7)/8. The value must be an integer. |

#### PackingOptionsForTiff

Defines the TIFF image encoding parameter options.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Image.ImagePacker

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| compression | number | No | Yes | The value must be an integer. Currently, only **3**, **4**, and **5** are supported, corresponding to the compression algorithm types CCITT G3, CCITT G4, and LZW, respectively. - For binary images, the value must be **3** (G3) or **4** (G4). The value **4** (G4) is automatically used. - For Y8/RGB_888 formats: **5** (LZW) is applied automatically, and specifying other compression algorithms is not supported. |
| orientation | [Orientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#orientation23) | No | Yes | Image orientation. The default value is **TOP_LEFT**. |
| xResolution | number | No | Yes | Horizontal resolution. The value must be greater than 0. |
| yResolution | number | No | Yes | Vertical resolution. The value must be greater than 0. |
| resolutionUnit | number | No | Yes | Resolution unit. The value can be **1** (no unit), **2** (inch), or **3** (cm). Currently, only **1**, **2**, and **3** are supported. |

#### GetImagePropertyOptions(deprecated)

Describes the image properties.

This API is supported since API version 7 and is deprecated since API version 11. You are advised to use [ImagePropertyOptions](#imagepropertyoptions11) instead.

**System capability**: SystemCapability.Multimedia.Image.ImageSource

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| index | number | No | Yes | Index of the image. The default value is **0**. |
| defaultValue | string | No | Yes | Default property value. The default value is null. |
