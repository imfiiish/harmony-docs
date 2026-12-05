---
title: "XEG_TemporalUpscaleCreateInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-temporalupscalecreateinfo
fileName: xengine-kit-xeg-temporalupscalecreateinfo
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:50"
---
# XEG_TemporalUpscaleCreateInfo

#### Overview

Describes the information about creating an [XEG_TemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporalupscale) object. When the information in the struct changes, a new [XEG_TemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporalupscale) object needs to be created.

**Since:** 5.0.0(12)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_temporal_upscale.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-temporal-upscale-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| VkExtent2D [inputSize](#inputsize) | Size of the input image. The maximum size is 2048 × 1024. |
| VkExtent2D [outputSize](#outputsize) | Size of the output image. |
| VkRect2D [outputRegion](#outputregion) | Region of the upscaling output image. |
| VkFormat [outputFormat](#outputformat) | Format of the output image. |
| int [jitterNum](#jitternum) | Number of camera jitter cycles. The value range is [4, 16]. If the value is not within this range, the creation operation fails and the error code VK_ERROR_VALIDATION_FAILED_EXT is returned. The recommended value is **8**. |
| bool [isDepthReversed](#isdepthreversed) | Indicates whether depth reversion exists. If 0.0 is used to indicate the farthest depth, set this parameter to **true**. Otherwise, set this parameter to **false**. |

#### Struct Member Variable Description

#### inputSize

```
VkExtent2D XEG_TemporalUpscaleCreateInfo::inputSize
```

**Description**

Size of the input image. The maximum size is 2048 × 1024.

#### isDepthReversed

```
bool XEG_TemporalUpscaleCreateInfo::isDepthReversed
```

**Description**

Indicates whether depth reversion exists. If 0.0 is used to indicate the farthest depth, set this parameter to **true**. Otherwise, set this parameter to **false**.

#### jitterNum

```
int XEG_TemporalUpscaleCreateInfo::jitterNum
```

**Description**

Number of camera jitter cycles. The value range is [4, 16]. If the value is not within this range, the creation operation fails and the error code VK_ERROR_VALIDATION_FAILED_EXT is returned. The recommended value is **8**.

#### outputFormat

```
VkFormat XEG_TemporalUpscaleCreateInfo::outputFormat
```

**Description**

Format of the output image.

#### outputRegion

```
VkRect2D XEG_TemporalUpscaleCreateInfo::outputRegion
```

**Description**

Region of the upscaling output image.

#### outputSize

```
VkExtent2D XEG_TemporalUpscaleCreateInfo::outputSize
```

**Description**

Size of the output image.
