---
title: "xeg_gles_spatial_upscale.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-gles-spatial-upscale-8h
fileName: xengine-kit-xeg-gles-spatial-upscale-8h
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:49"
---
# xeg_gles_spatial_upscale.h

#### Overview

OpenGL ES APIs for the GPU spatial upscaling of XEngine. Before using the APIs in this header file, you need to call the [HMS_XEG_GetString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_getstring) API to check whether the [XEG_SPATIAL_UPSCALE_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatial_upscale_extension_name) extension is available.

**File to include:** <xengine/xeg_gles_spatial_upscale.h>

**Library:** libxengine.so

**System capability:** SystemCapability.Graphic.XEngine

**Since:** 5.0.0(12)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

#### Summary

#### Macros

| Name | Description |
| --- | --- |
| [XEG_SPATIAL_UPSCALE_SCISSOR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatial_upscale_scissor) 0x1U | Sets the **SCISSOR** parameter of the [HMS_XEG_SpatialUpscaleParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_spatialupscaleparameter) API. |
| [XEG_SPATIAL_UPSCALE_SHARPNESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatial_upscale_sharpness) 0x2U | Sets the **SHARPNESS** parameter of the [HMS_XEG_SpatialUpscaleParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_spatialupscaleparameter) API. |

#### Types

| Name | Description |
| --- | --- |
| typedef void(GL_APIENTRYP [PFN_HMS_XEG_SPATIALUPSCALEPARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_spatialupscaleparameter)) (GLenum pname, GLvoid *param) | Defines the function pointer for setting the input parameters of GPU spatial upscaling. |
| typedef void(GL_APIENTRYP [PFN_HMS_XEG_RENDERSPATIALUPSCALE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_renderspatialupscale)) (GLuint inputTexture) | Defines the function pointer for executing the rendering command for GPU spatial upscaling. |

#### Functions

| Name | Description |
| --- | --- |
| GL_APICALL void GL_APIENTRY [HMS_XEG_SpatialUpscaleParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_spatialupscaleparameter) (GLenum pname, GLvoid *param) | Sets the input parameters for GPU spatial upscaling. |
| GL_APICALL void GL_APIENTRY [HMS_XEG_RenderSpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_renderspatialupscale) (GLuint inputTexture) | Executes the rendering command for GPU spatial upscaling. |
