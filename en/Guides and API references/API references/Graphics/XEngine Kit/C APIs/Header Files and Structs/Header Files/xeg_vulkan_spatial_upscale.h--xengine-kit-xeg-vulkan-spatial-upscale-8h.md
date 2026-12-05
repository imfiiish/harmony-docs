---
title: "xeg_vulkan_spatial_upscale.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-spatial-upscale-8h
fileName: xengine-kit-xeg-vulkan-spatial-upscale-8h
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:49"
---
# xeg_vulkan_spatial_upscale.h

#### Overview

Vulkan APIs for the GPU spatial upscaling of XEngine. Before using the APIs in this header file, you need to call the [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties) API to check whether the [XEG_SPATIAL_UPSCALE_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatial_upscale_extension_name) extension is available.

**File to include:** <xengine/xeg_vulkan_spatial_upscale.h>

**Library:** libxengine.so

**System capability:** SystemCapability.Graphic.XEngine

**Since:** 5.0.0(12)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| struct [XEG_SpatialUpscaleCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-spatialupscalecreateinfo) | Describes the information about creating an [XEG_SpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatialupscale) object. When the information in the struct changes, a new [XEG_SpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatialupscale) object needs to be created. |
| struct [XEG_SpatialUpscaleDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-spatialupscaledescription) | Describes the image information required for delivering the GPU spatial upscaling rendering command. |

#### Types

| Name | Description |
| --- | --- |
| VK_DEFINE_HANDLE([XEG_SpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatialupscale)) | Handle to [XEG_SpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatialupscale). |
| typedef struct [XEG_SpatialUpscaleCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-spatialupscalecreateinfo) XEG_SpatialUpscaleCreateInfo | Describes the information about creating an [XEG_SpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatialupscale) object. When the information in the struct changes, a new [XEG_SpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatialupscale) object needs to be created. |
| typedef struct [XEG_SpatialUpscaleDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-spatialupscaledescription) XEG_SpatialUpscaleDescription | Describes the image information required for delivering the GPU spatial upscaling rendering command. |
| typedef VkResult(VKAPI_PTR * [PFN_HMS_XEG_CreateSpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_createspatialupscale)) (VkDevice device, const [XEG_SpatialUpscaleCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-spatialupscalecreateinfo) *pXegSpatialUpscaleCreateInfo, [XEG_SpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatialupscale) *pXegSpatialUpscale) | Defines the function pointer for creating an [XEG_SpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatialupscale) object. |
| typedef void(VKAPI_PTR * [PFN_HMS_XEG_CmdRenderSpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_cmdrenderspatialupscale)) (VkCommandBuffer commandBuffer, [XEG_SpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatialupscale) xegSpatialUpscale, [XEG_SpatialUpscaleDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-spatialupscaledescription) *pXegSpatialUpscaleDescription) | Defines the function pointer for executing the rendering command for GPU spatial upscaling. |
| typedef void(VKAPI_PTR * [PFN_HMS_XEG_DestroySpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_destroyspatialupscale)) ([XEG_SpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatialupscale) xegSpatialUpscale) | Defines the function pointer for destroying an [XEG_SpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatialupscale) object. |

#### Functions

| Name | Description |
| --- | --- |
| VKAPI_ATTR VkResult VKAPI_CALL [HMS_XEG_CreateSpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_createspatialupscale) (VkDevice device, const [XEG_SpatialUpscaleCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-spatialupscalecreateinfo) *pXegSpatialUpscaleCreateInfo, [XEG_SpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatialupscale) *pXegSpatialUpscale) | Creates an [XEG_SpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatialupscale) object. |
| VKAPI_ATTR void VKAPI_CALL [HMS_XEG_CmdRenderSpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_cmdrenderspatialupscale) (VkCommandBuffer commandBuffer, [XEG_SpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatialupscale) xegSpatialUpscale, [XEG_SpatialUpscaleDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-spatialupscaledescription) *pXegSpatialUpscaleDescription) | Executes the rendering command for GPU spatial upscaling. |
| VKAPI_ATTR void VKAPI_CALL [HMS_XEG_DestroySpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_destroyspatialupscale) ([XEG_SpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatialupscale) xegSpatialUpscale) | Destroys an [XEG_SpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatialupscale) object. |
