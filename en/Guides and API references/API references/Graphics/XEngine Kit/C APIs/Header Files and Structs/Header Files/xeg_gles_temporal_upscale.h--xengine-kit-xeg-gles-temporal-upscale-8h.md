---
title: "xeg_gles_temporal_upscale.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-gles-temporal-upscale-8h
fileName: xengine-kit-xeg-gles-temporal-upscale-8h
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:49"
---
# xeg_gles_temporal_upscale.h

#### Overview

OpenGL ES APIs for the AI temporal upscaling of XEngine. The recommended upscaling factor is [1.25, 2.0]. Before using the APIs in this header file, you need to call the [HMS_XEG_GetString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_getstring) API to check whether the [XEG_TEMPORAL_UPSCALE_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporal_upscale_extension_name) extension is available.

**File to include:** <xengine/xeg_gles_temporal_upscale.h>

**Library:** libxengine.so

**System capability:** SystemCapability.Graphic.XEngine

**Since:** 6.0.0(20)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

#### Summary

#### Macros

| Name | Description |
| --- | --- |
| [XEG_TEMPORAL_UPSCALE_INPUT_SIZE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporal_upscale_input_size) 0x1U | Sets the actual width and height of the upscaling input texture through the [HMS_XEG_TemporalUpscaleParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_temporalupscaleparameter) API. |
| [XEG_TEMPORAL_UPSCALE_JITTER_NUM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporal_upscale_jitter_num) 0x2U | Sets the number of camera jitter cycles through the [HMS_XEG_TemporalUpscaleParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_temporalupscaleparameter) API. The value range is [4, 16]. The recommended value is **8**. |
| [XEG_TEMPORAL_UPSCALE_DEPTH_REVERSED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporal_upscale_depth_reversed) 0x3U | Sets whether depth inversion exists through the [HMS_XEG_TemporalUpscaleParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_temporalupscaleparameter) API. The value **true** indicates that depth reversion exists, and the value **false** indicates that depth reversion does not exist. |
| [XEG_TEMPORAL_UPSCALE_RESET_HISTORY](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporal_upscale_reset_history) 0x4U | Sets whether to reset historical frame data through the [HMS_XEG_TemporalUpscaleParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_temporalupscaleparameter) API. The value **true** indicates that the data is reset, and the value **false** indicates that the data is not reset. The value **true** is recommended if upscaling is not used for historical frames but is used for the current frame. |
| [XEG_TEMPORAL_UPSCALE_STEADY_LEVEL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporal_upscale_steady_level) 0x5U | Sets whether the picture is biased towards the current frame (less ghosting but more flickering) or historical frames (more ghosting but more stable) through the [HMS_XEG_TemporalUpscaleParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_temporalupscaleparameter) API. The value range is [0.0, 1.0]. If the value is not within this range, undefined behavior may occur, such as incorrect rendering effect or program crash. A larger value indicates a stronger bias towards historical frames. You are advised to select a proper value based on actual requirements. For example, you can set this parameter to a smaller value to reduce ghosting, or set it to a larger value to reduce flickering. The recommended value is **0.5**. |

#### Types

| Name | Description |
| --- | --- |
| typedef void(GL_APIENTRYP [PFN_HMS_XEG_TemporalUpscaleParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_temporalupscaleparameter)) (GLenum pname, GLvoid *param) | Defines the function pointer for setting the input parameters of AI temporal upscaling. |
| typedef void(GL_APIENTRYP [PFN_HMS_XEG_RenderTemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_rendertemporalupscale)) (GLuint inputTexture, GLuint depthTexture, GLuint motionVectorTexture, GLuint dynamicMaskTexture, GLfloat jitterX, GLfloat jitterY) | Defines the function pointer for executing the rendering command for AI temporal upscaling. |

#### Functions

| Name | Description |
| --- | --- |
| GL_APICALL void GL_APIENTRY [HMS_XEG_TemporalUpscaleParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_temporalupscaleparameter) (GLenum pname, const GLvoid *param) | Sets the input parameters for AI temporal upscaling. |
| GL_APICALL void GL_APIENTRY [HMS_XEG_RenderTemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_rendertemporalupscale) (GLuint inputTexture, GLuint depthTexture, GLuint motionVectorTexture, GLuint dynamicMaskTexture, GLfloat jitterX, GLfloat jitterY) | Executes the rendering command for AI temporal upscaling. |
