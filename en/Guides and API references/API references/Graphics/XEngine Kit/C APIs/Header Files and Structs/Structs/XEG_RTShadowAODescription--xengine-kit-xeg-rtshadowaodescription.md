---
title: "XEG_RTShadowAODescription"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-rtshadowaodescription
fileName: xengine-kit-xeg-rtshadowaodescription
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:50"
---
# XEG_RTShadowAODescription

#### Overview

Describes the input information of the rendering command for the Ray-Traced Shadow and Ambient Occlusion algorithms.

**Since:** 6.0.0(20)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_rt_visible_mask.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-rt-visible-mask-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| XEG_StructureType [sType](#stype) | Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_RT_SHADOWAO_DESCRIPTION**. |
| const void * [pNext](#pnext) | Pointer to the extension structure. |
| VkImageView [inputDepthImage](#inputdepthimage) | Depth image, which cannot be empty. |
| VkImageView [inputNormalImage](#inputnormalimage) | Normal image, which cannot be empty. The value must be in unsigned floating-point format and contain more than three channels, for example, VK_FORMAT_R8G8B8_UNORM. XEngine parses the normal line using the formula: Normal = textureLod(inputNormalImage).xyz × 2.0 – 1.0. |
| VkImageView [inputMotionVectorImage](#inputmotionvectorimage) | Motion vector image, which can be empty. The motion vector is computed by subtracting the X and Y values of the NDC coordinates of the previous frame from those of the current rendered pixel. The image format must be VK_FORMAT_R16G16_SFLOAT or higher. Reserved field, which is not supported currently. |
| VkImageView [outputShadowAOImage](#outputshadowaoimage) | Output shadow and ambient occlusion image, which cannot be empty. The format must be VK_FORMAT_R8G8_UNORM. The shadow value is written to the R channel, and the ambient occlusion value is written to the G channel. |
| VkAccelerationStructureKHR [accelerationStructure](#accelerationstructure) | Ray-traced acceleration structure of the scene. |
| bool [isAsInTranslatedSpace](#isasintranslatedspace) = false | Indicates whether the ray-traced acceleration structure is built in the translated world space. **true** indicates that the structure is built in the translated world space, and **false** indicates that the structure is built in the absolute world space. The default value is **false**. |
| float [translatedViewMatrix](#translatedviewmatrix) [16] | Camera translated view matrix, which must be a 4 × 4 matrix in column-major order. When the value of **isAsInTranslatedSpace** is **false**, this parameter does not need to be set. |
| float [viewMatrix](#viewmatrix) [16] | Camera view matrix, which must be a 4 × 4 matrix in column-major order. |
| float [projectionMatrix](#projectionmatrix) [16] | Camera projection matrix, which must be a 4 × 4 matrix in column-major order. |
| float [worldCameraOrigin](#worldcameraorigin) [3] | Position coordinates of the camera in the world space. |
| bool [ndcFlipY](#ndcflipy) = false | Indicates whether the Y-axis flip relationship exists between the NDC space and the world space. **true** indicates yes, and **false** indicates no. The default value is **false**. |
| const [XEG_RTShadowParameters](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-rtshadowparameters) * [pRtShadowParameters](#prtshadowparameters) | Ray-Traced Shadow algorithm parameter, which cannot be empty when the **XEG_RTShadowAOCreateInfo::enableRTShadow** value is **true**. |
| const [XEG_RTAOParameters](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-rtaoparameters) * [pRtAOParameters](#prtaoparameters) | Ray-Traced Ambient Occlusion algorithm parameter, which cannot be empty when the **XEG_RTShadowAOCreateInfo::enableRTAO** value is **true**. |
| const [XEG_RTShadowAODenoiserParameters](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-rtshadowaodenoiserparameters) * [pRtShadowAODenoiserParameters](#prtshadowaodenoiserparameters) | Denoising parameter, which cannot be empty. Ray-Traced Shadow and Ambient Occlusion use the same denoising parameter. |

#### Struct Member Variable Description

#### accelerationStructure

```
VkAccelerationStructureKHR XEG_RTShadowAODescription::accelerationStructure
```

**Description**

Ray-traced acceleration structure of the scene.

#### inputDepthImage

```
VkImageView XEG_RTShadowAODescription::inputDepthImage
```

**Description**

Depth image, which cannot be empty.

#### inputMotionVectorImage

```
VkImageView XEG_RTShadowAODescription::inputMotionVectorImage
```

**Description**

Motion vector image, which can be empty. The motion vector is computed by subtracting the X and Y values of the NDC coordinates of the previous frame from those of the current rendered pixel. The image format must be VK_FORMAT_R16G16_SFLOAT or higher. Reserved field, which is not supported currently.

#### inputNormalImage

```
VkImageView XEG_RTShadowAODescription::inputNormalImage
```

**Description**

Normal image, which cannot be empty. The value must be in unsigned floating-point format and contain more than three channels, for example, VK_FORMAT_R8G8B8_UNORM. XEngine parses the normal line using the formula: Normal = textureLod(inputNormalImage).xyz × 2.0 – 1.0.

#### outputShadowAOImage

```
VkImageView XEG_RTShadowAODescription::outputShadowAOImage
```

**Description**

Output shadow and ambient occlusion image, which cannot be empty. The format must be VK_FORMAT_R8G8_UNORM. The shadow value is written to the R channel, and the ambient occlusion value is written to the G channel.

#### pNext

```
const void* XEG_RTShadowAODescription::pNext
```

**Description**

Pointer to the extension structure.

#### projectionMatrix

```
float XEG_RTShadowAODescription::projectionMatrix[16]
```

**Description**

Camera projection matrix, which must be a 4 × 4 matrix in column-major order.

#### pRtAOParameters

```
const XEG_RTAOParameters* XEG_RTShadowAODescription::pRtAOParameters
```

**Description**

Ray-Traced Ambient Occlusion algorithm parameter, which cannot be empty when the **XEG_RTShadowAOCreateInfo::enableRTAO** value is **true**.

#### pRtShadowAODenoiserParameters

```
const XEG_RTShadowAODenoiserParameters* XEG_RTShadowAODescription::pRtShadowAODenoiserParameters
```

**Description**

Denoising parameter, which cannot be empty. Ray-Traced Shadow and Ambient Occlusion use the same denoising parameter.

#### pRtShadowParameters

```
const XEG_RTShadowParameters* XEG_RTShadowAODescription::pRtShadowParameters
```

**Description**

Ray-Traced Shadow algorithm parameter, which cannot be empty when the **XEG_RTShadowAOCreateInfo::enableRTShadow** value is **true**.

#### sType

```
XEG_StructureType XEG_RTShadowAODescription::sType
```

**Description**

Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_RT_SHADOWAO_DESCRIPTION**.

#### viewMatrix

```
float XEG_RTShadowAODescription::viewMatrix[16]
```

**Description**

Camera view matrix, which must be a 4 × 4 matrix in column-major order.

#### worldCameraOrigin

```
float XEG_RTShadowAODescription::worldCameraOrigin[3]
```

**Description**

Position coordinates of the camera in the world space.

#### isAsInTranslatedSpace

```
bool XEG_RTShadowAODescription::isAsInTranslatedSpace = false;
```

**Description**

Indicates whether the ray-traced acceleration structure is built in the translated world space. **true** indicates that the structure is built in the translated world space, and **false** indicates that the structure is built in the absolute world space. The default value is **false**.

#### translatedViewMatrix

```
float XEG_RTShadowAODescription::translatedViewMatrix[16];
```

**Description**

Camera translated view matrix, which must be a 4 × 4 matrix in column-major order. When the value of **isAsInTranslatedSpace** is **false**, this parameter does not need to be set.

#### ndcFlipY

```
bool XEG_RTShadowAODescription::ndcFlipY  = false;
```

**Description**

Indicates whether the Y-axis flip relationship exists between the NDC space and the world space. **true** indicates yes, and **false** indicates no. The default value is **false**.
