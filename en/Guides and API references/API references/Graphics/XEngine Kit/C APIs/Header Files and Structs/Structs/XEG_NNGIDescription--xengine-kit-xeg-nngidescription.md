---
title: "XEG_NNGIDescription"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngidescription
fileName: xengine-kit-xeg-nngidescription
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# XEG_NNGIDescription

#### Overview

Describes the information required for updating the NNGI to compute the Ray-Traced Global Illumination.

**Since:** 6.0.0(20)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_rtgi.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-rtgi-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| XEG_StructureType [sType](#stype) | Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_NNGI_DESCRIPTION**. |
| const void * [pNext](#pnext) | Pointer to the extension structure. |
| float [inferenceCameraViewMatrix](#inferencecameraviewmatrix) [16] | Camera view matrix of inference images, which must be consistent with the matrix used by the user to generate the Gbuffer. The value must be a 4 × 4 column-major order matrix. |
| float [inferenceCameraProjectionMatrix](#inferencecameraprojectionmatrix) [16] | Camera projection matrix of inference images, which must be consistent with the matrix used by the user to generate the Gbuffer. The value must be a 4 × 4 column-major order matrix. |
| VkImageView [inferenceInputDepthImage](#inferenceinputdepthimage) | Inference input depth image, which cannot be empty. The format must support the depth template attachment and store the depth texture of the Gbuffer. The resolution is the same as that of **inferenceInputSize** in [XEG_NNGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngicreateinfo). |
| VkImageView [inferenceInputNormalImage](#inferenceinputnormalimage) | Inference input normal vector image, which cannot be empty. The format must contain at least three channels of data. The R, G, and B channels store the x, y, and z components of the normal vector. The resolution is the same as that of **inferenceInputSize** in [XEG_NNGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngicreateinfo). |
| VkImageView [inferenceInputBaseColorMetallicImage](#inferenceinputbasecolormetallicimage) | Inference input base color image, which cannot be empty. The format must contain at least three channels of data. The R, G, and B channels store the red, green, and blue components, and the alpha channel information is ignored. The resolution is the same as that of **inferenceInputSize** in [XEG_NNGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngicreateinfo). |
| VkImageView [inferenceOutputGIImage](#inferenceoutputgiimage) | Inference output GI image. The format must contain at least three channels of data. The R, G, and B channels store the indirect lighting values of the red, green, and blue components, and the alpha channel information is ignored. The resolution is the same as that of **inferenceOutputSize** in [XEG_NNGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngicreateinfo). |
| float [trainingCameraViewMatrix](#trainingcameraviewmatrix) [16] | Camera observation matrix of training images. The matrix must be the same as that used by the user to generate PathTracing and must be a 4 × 4 column-major order matrix. |
| float [trainingCameraProjectionMatrix](#trainingcameraprojectionmatrix) [16] | Camera projection matrix of training images. The matrix must be the same as that used by the user to generate PathTracing and must be a 4 × 4 column-major order matrix. |
| VkImageView [trainingInputPositionImage](#traininginputpositionimage) | Training input position image, which cannot be empty. The format must contain at least three channels of data. The R, G, and B channels store the X, Y, and Z coordinates of each pixel, respectively. The resolution is the same as that of **trainingSize** in [XEG_NNGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngicreateinfo). |
| VkImageView [trainingInputNormalImage](#traininginputnormalimage) | Training input normal vector image, which cannot be empty. The format must contain at least three channels of data. The R, G, and B channels store the x, y, and z components of the normal vector. The resolution is the same as that of **trainingSize** in [XEG_NNGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngicreateinfo). |
| VkImageView [trainingInputBaseColorMetallicImage](#traininginputbasecolormetallicimage) | Training input base color image, which cannot be empty. The format must contain at least three channels of data. The R, G, and B channels store the red, green, and blue components, and the alpha channel information is ignored. The resolution is the same as that of **trainingSize** in [XEG_NNGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngicreateinfo). |
| VkImageView [trainingInputGIImage](#traininginputgiimage) | Training input GI image, which cannot be empty. The format must contain at least three channels of data. The R, G, and B channels store the radiation values of the red, green, and blue components, and the alpha channel information is ignored. A higher quality of the GI result of training images indicates a higher quality of the GI result output by the inference. The resolution is the same as that of **trainingSize** in [XEG_NNGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngicreateinfo). |
| VkAabbPositionsKHR [sceneAabb](#sceneaabb) | Rendering bounding box range. |
| bool [isSceneUnbounded](#issceneunbounded) | Indicates whether the rendering scene is unbounded. The value **true** indicates that the scene is unbounded, and **false** indicates that the scene is bounded. Currently, only **false** is supported. |
| float [spatialScaleFactor](#spatialscalefactor) | Scene scaling factor. For bounded scenes, this parameter does not need to be set. XEngine calculates the value based on sceneAabb. For unbounded scenes, you are advised to set this parameter to the average depth. |

#### Struct Member Variable Description

#### inferenceCameraProjectionMatrix

```
float XEG_NNGIDescription::inferenceCameraProjectionMatrix[16]
```

**Description**

Camera projection matrix of inference images, which must be consistent with the matrix used by the user to generate the Gbuffer. The value must be a 4 × 4 column-major order matrix.

#### inferenceCameraViewMatrix

```
float XEG_NNGIDescription::inferenceCameraViewMatrix[16]
```

**Description**

Camera view matrix of inference images, which must be consistent with the matrix used by the user to generate the Gbuffer. The value must be a 4 × 4 column-major order matrix.

#### inferenceInputBaseColorMetallicImage

```
VkImageView XEG_NNGIDescription::inferenceInputBaseColorMetallicImage
```

**Description**

Inference input base color image, which cannot be empty. The format must contain at least three channels of data. The R, G, and B channels store the red, green, and blue components, and the alpha channel information is ignored. The resolution is the same as that of **inferenceInputSize** in [XEG_NNGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngicreateinfo).

#### inferenceInputDepthImage

```
VkImageView XEG_NNGIDescription::inferenceInputDepthImage
```

**Description**

Inference input depth image, which cannot be empty. The format must support the depth template attachment and store the depth texture of the Gbuffer. The resolution is the same as that of **inferenceInputSize** in [XEG_NNGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngicreateinfo).

#### inferenceInputNormalImage

```
VkImageView XEG_NNGIDescription::inferenceInputNormalImage
```

**Description**

Inference input normal vector image, which cannot be empty. The format must contain at least three channels of data. The R, G, and B channels store the x, y, and z components of the normal vector. The resolution is the same as that of **inferenceInputSize** in [XEG_NNGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngicreateinfo).

#### inferenceOutputGIImage

```
VkImageView XEG_NNGIDescription::inferenceOutputGIImage
```

**Description**

Inference output GI image. The format must contain at least three channels of data. The R, G, and B channels store the indirect lighting values of the red, green, and blue components, and the alpha channel information is ignored. The resolution is the same as that of **inferenceOutputSize** in [XEG_NNGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngicreateinfo).

#### isSceneUnbounded

```
bool XEG_NNGIDescription::isSceneUnbounded
```

**Description**

Indicates whether the rendering scene is unbounded. The value **true** indicates that the scene is unbounded, and **false** indicates that the scene is bounded. Currently, only **false** is supported.

#### pNext

```
const void* XEG_NNGIDescription::pNext
```

**Description**

Pointer to the extension structure.

#### sceneAabb

```
VkAabbPositionsKHR XEG_NNGIDescription::sceneAabb
```

**Description**

Rendering bounding box range.

#### spatialScaleFactor

```
float XEG_NNGIDescription::spatialScaleFactor
```

**Description**

Scene scaling factor. For bounded scenes, this parameter does not need to be set. XEngine calculates the value based on sceneAabb. For unbounded scenes, you are advised to set this parameter to the average depth.

#### sType

```
XEG_StructureType XEG_NNGIDescription::sType
```

**Description**

Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_NNGI_DESCRIPTION**.

#### trainingCameraProjectionMatrix

```
float XEG_NNGIDescription::trainingCameraProjectionMatrix[16]
```

**Description**

Camera projection matrix of training images. The matrix must be the same as that used by the user to generate PathTracing and must be a 4 × 4 column-major order matrix.

#### trainingCameraViewMatrix

```
float XEG_NNGIDescription::trainingCameraViewMatrix[16]
```

**Description**

Camera observation matrix of training images. The matrix must be the same as that used by the user to generate PathTracing and must be a 4 × 4 column-major order matrix.

#### trainingInputBaseColorMetallicImage

```
VkImageView XEG_NNGIDescription::trainingInputBaseColorMetallicImage
```

**Description**

Training input base color image, which cannot be empty. The format must contain at least three channels of data. The R, G, and B channels store the red, green, and blue components, and the alpha channel information is ignored. The resolution is the same as that of **trainingSize** in [XEG_NNGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngicreateinfo).

#### trainingInputGIImage

```
VkImageView XEG_NNGIDescription::trainingInputGIImage
```

**Description**

Training input GI image, which cannot be empty. The format must contain at least three channels of data. The R, G, and B channels store the radiation values of the red, green, and blue components, and the alpha channel information is ignored. A higher quality of the GI result of training images indicates a higher quality of the GI result output by the inference. The resolution is the same as that of **trainingSize** in [XEG_NNGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngicreateinfo).

#### trainingInputNormalImage

```
VkImageView XEG_NNGIDescription::trainingInputNormalImage
```

**Description**

Training input normal vector image, which cannot be empty. The format must contain at least three channels of data. The R, G, and B channels store the x, y, and z components of the normal vector. The resolution is the same as that of **trainingSize** in [XEG_NNGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngicreateinfo).

#### trainingInputPositionImage

```
VkImageView XEG_NNGIDescription::trainingInputPositionImage
```

**Description**

Training input position image, which cannot be empty. The format must contain at least three channels of data. The R, G, and B channels store the X, Y, and Z coordinates of each pixel, respectively. The resolution is the same as that of **trainingSize** in [XEG_NNGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngicreateinfo).
