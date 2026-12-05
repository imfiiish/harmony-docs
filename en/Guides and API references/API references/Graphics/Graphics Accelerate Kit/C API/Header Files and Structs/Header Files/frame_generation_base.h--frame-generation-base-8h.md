---
title: "frame_generation_base.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/frame-generation-base-8h
fileName: frame-generation-base-8h
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > C API > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:49"
---
# frame_generation_base.h

#### Overview

Declares frame generation APIs used for different graphics APIs.

**File to include:** <graphics_game_sdk/frame_generation_base.h>

**Library:** libframegeneration.so

**System capability:** SystemCapability.GraphicsGame.RenderAccelerate

**Since:** 5.0.0(12)

**Related module:** [GraphicsAccelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| struct [FG_Mat4x4](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-mat4x4) | Describes a 4x4 matrix in column-major order. In column-major order, matrix elements are traversed by column first in consecutive linear memory addresses. |
| struct [FG_AlgorithmModeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-algorithm-mode-info) | Describes the frame generation algorithm mode information. |
| struct [FG_Dimension2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-dimension2-d) | Describes the 2D image resolution, in pixels. |
| struct [FG_ResolutionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-resolution-info) | Describes the resolutions of input and output images for frame generation. |
| struct [FG_Vec3D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-vec3-d) | Describes a frame generation 3D vector. |
| struct [FG_PerFrameExtendedCameraInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-per-frame-extended-camera-info) | Describes extended camera information. When the translation component of the view projection matrix is very large (> 100,000), more detailed camera information can be provided for more accurate frame prediction. |
| struct [FG_IntegrationInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-integration-info) | Describes the integration information about frame generation, including the display mode, whether to separately buffer depth and color textures, and whether to flip the color texture. |

#### Types

| Name | Description |
| --- | --- |
| typedef struct [FG_Mat4x4](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-mat4x4) [FG_Mat4x4](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_mat4x4) | Describes a 4x4 matrix in column-major order. In column-major order, matrix elements are traversed by column first in consecutive linear memory addresses. |
| typedef enum [FG_PredictionMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_predictionmode-1) [FG_PredictionMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_predictionmode) | Describes the frame prediction algorithm modes for frame generation. |
| typedef enum [FG_MeMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_memode-1) [FG_MeMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_memode) | Describes the motion estimation algorithm modes. The basic mode and enhanced mode are supported. |
| typedef struct [FG_AlgorithmModeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-algorithm-mode-info) [FG_AlgorithmModeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_algorithmmodeinfo) | Describes the frame generation algorithm mode information. |
| typedef enum [FG_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_errorcode-1) [FG_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_errorcode) | Describes the error codes of frame generation API calls. |
| typedef enum [FG_CvvZSemantic](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_cvvzsemantic-1) [FG_CvvZSemantic](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_cvvzsemantic) | Describes the homogeneous clip space Z/W ranges and depth functions after camera projection transformation. |
| typedef enum [FG_PresentMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_presentmode) [FG_PresentMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_presentmode) | Defines the predicted frame display modes. There are two modes: game display mode (the game sends predicted frames for display) and system display mode (the system sends predicted frames for display). |
| typedef struct [FG_Dimension2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-dimension2-d) [FG_Dimension2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_dimension2d) | Describes the 2D image resolution, in pixels. |
| typedef struct [FG_ResolutionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-resolution-info) [FG_ResolutionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_resolutioninfo) | Describes the resolutions of input and output images for frame generation. |
| typedef struct [FG_Vec3D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-vec3-d) [FG_Vec3D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-vec3-d) | Describes a frame generation 3D vector. |
| typedef struct [FG_PerFrameExtendedCameraInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-per-frame-extended-camera-info) [FG_PerFrameExtendedCameraInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-per-frame-extended-camera-info) | Describes extended camera information. When the translation component of the view projection matrix is very large (> 100,000), more detailed camera information can be provided for more accurate frame prediction. |
| typedef struct [FG_IntegrationInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-integration-info) | Describes the integration information about frame generation, including the display mode, whether to separately buffer depth and color textures, and whether to flip the color texture. |
| typedef enum [FG_FeatureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_featuretype) [FG_FeatureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_featuretype) | Defines the feature types of frame generation, categorized by platform (OpenGL ES, Vulkan), generation mode (interpolation, extrapolation), and algorithm. |

#### Enums

| Name | Description |
| --- | --- |
| [FG_PredictionMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_predictionmode-1) { FG_PREDICTION_MODE_INTERPOLATION = 0, FG_PREDICTION_MODE_EXTRAPOLATION = 1 } | Describes the frame prediction algorithm modes for frame generation. |
| [FG_MeMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_memode-1) { FG_ME_MODE_BASIC = 0, FG_ME_MODE_ENHANCED = 1 } | Describes the motion estimation algorithm modes. The basic mode and enhanced mode are supported. |
| [FG_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_errorcode-1) { FG_SUCCESS = 0, FG_INVALID_PARAMETER = 401, FG_CONTEXT_NOT_CONFIG = 1009500001, FG_CONTEXT_NOT_ACTIVE = 1009500002, FG_COLLECTING_PREVIOUS_FRAMES = 1009500003 } | Describes the error codes of frame generation API calls. |
| [FG_CvvZSemantic](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_cvvzsemantic-1) { FG_CVV_Z_SEMANTIC_MINUS_ONE_TO_ONE_FORWARD_Z = 0, FG_CVV_Z_SEMANTIC_ZERO_TO_ONE_REVERSE_Z = 1, FG_CVV_Z_SEMANTIC_MINUS_ONE_TO_ONE_REVERSE_Z = 2, FG_CVV_Z_SEMANTIC_ZERO_TO_ONE_FORWARD_Z = 3 } | Describes the homogeneous clip space Z/W ranges and depth functions after camera projection transformation. |
| [FG_PresentMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_presentmode) { FG_PRESENT_BY_GAME = 0, FG_PRESENT_BY_SYSTEM = 1 } | Defines the predicted frame display modes. There are two modes: game display mode (the game sends predicted frames for display) and system display mode (the system sends predicted frames for display). |
| [FG_FeatureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_featuretype) { INTERPOLATION_GPU_GLES = 0, INTERPOLATION_GPU_VULKAN = 1, EXTRAPOLATION_GPU_GLES = 2, EXTRAPOLATION_GPU_VULKAN = 3, INTERPOLATION_AI_VULKAN = 4 } | Defines the feature types of frame generation, categorized by platform (OpenGL ES, Vulkan), generation mode (interpolation, extrapolation), and algorithm. |

#### Functions

| Name | Description |
| --- | --- |
| bool [HMS_FG_IsFrameGenerationSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_isframegenerationsupported)([FG_FeatureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_featuretype) featureType) | Indicates whether the current device supports this specific frame generation feature, which depends on device capabilities. For example, when checking the AI frame generation feature, this API determines whether the current device model has an NPU and whether the NPU's computing power meets the feature requirements. If the requirements are not met, the API returns false. |
