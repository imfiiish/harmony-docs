---
title: "xeg_gles_adaptive_vrs.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-gles-adaptive-vrs-8h
fileName: xengine-kit-xeg-gles-adaptive-vrs-8h
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:49"
---
# xeg_gles_adaptive_vrs.h

#### Overview

GLES APIs for the XEngine adaptive variable rate shading (VRS) feature. Before using the APIs in this header file, you need to call the [HMS_XEG_GetString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_getstring) API to check whether the [XEG_ADAPTIVE_VRS_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptive_vrs_extension_name) extension is available.

**File to include:** <xengine/xeg_gles_adaptive_vrs.h>

**Library:** libxengine.so

**System capability:** SystemCapability.Graphic.XEngine

**Since:** 5.0.0(12)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

#### Summary

#### Macros

| Name | Description |
| --- | --- |
| [XEG_ADAPTIVE_VRS_INPUT_SIZE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptive_vrs_input_size) 0x1U | Sets the **INPUT_SIZE** parameter of the [HMS_XEG_AdaptiveVRSParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_adaptivevrsparameter) API, which indicates the image width and height finally rendered by the rendering pipeline of the previous frame. |
| [XEG_ADAPTIVE_VRS_INPUT_REGION](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptive_vrs_input_region) 0x2U | Sets the **INPUT_REGION** parameter of the [HMS_XEG_AdaptiveVRSParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_adaptivevrsparameter) API, which indicates the image region finally rendered by the rendering pipeline of the previous frame. |
| [XEG_ADAPTIVE_VRS_TEXEL_SIZE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptive_vrs_texel_size) 0x3U | Sets the **TEXEL_SIZE** parameter of the [HMS_XEG_AdaptiveVRSParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_adaptivevrsparameter) API. |
| [XEG_ADAPTIVE_VRS_ERROR_SENSITIVITY](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptive_vrs_error_sensitivity) 0x4U | Sets the **ERROR_SENSITIVITY** parameter of the [HMS_XEG_AdaptiveVRSParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_adaptivevrsparameter) API, which indicates the threshold for generating the shading rate image. A larger value indicates a smaller average shading rate, that is, the performance is better but the image quality deteriorates. The recommended value range is [0.0, 1.0]. |
| [XEG_ADAPTIVE_VRS_FLIP](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptive_vrs_flip) 0x5U | Sets the **FLIP** parameter of the [HMS_XEG_AdaptiveVRSParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_adaptivevrsparameter) API. This parameter is used to control whether to flip an image up and down. |

#### Types

| Name | Description |
| --- | --- |
| typedef void(GL_APIENTRYP [PFN_HMS_XEG_ADAPTIVEVRSPARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_adaptivevrsparameter)) (GLenum pname, GLvoid *param) | Defines the function pointer for setting the input parameters of adaptive VRS. |
| typedef void(GL_APIENTRYP [PFN_HMS_XEG_DISPATCHADAPTIVEVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_dispatchadaptivevrs)) (GLfloat *reprojectionMatrix, GLuint inputColorImage, GLuint inputDepthImage, GLuint shadingRateImage) | Defines the function pointer for computing the shading rate image. |
| typedef void(GL_APIENTRYP [PFN_HMS_XEG_APPLYADAPTIVEVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_applyadaptivevrs)) (GLuint shadingRateImage) | Defines the function pointer for applying the shading rate image to the render target. |

#### Functions

| Name | Description |
| --- | --- |
| GL_APICALL void GL_APIENTRY [HMS_XEG_AdaptiveVRSParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_adaptivevrsparameter) (GLenum pname, GLvoid *param) | Sets the parameters of adaptive VRS. |
| GL_APICALL void GL_APIENTRY [HMS_XEG_DispatchAdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_dispatchadaptivevrs) (GLfloat *reprojectionMatrix, GLuint inputColorImage, GLuint inputDepthImage, GLuint shadingRateImage) | Computes the shading rate image. |
| GL_APICALL void GL_APIENTRY [HMS_XEG_ApplyAdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_applyadaptivevrs) (GLuint shadingRateImage) | Applies the shading rate image to the render target. |
