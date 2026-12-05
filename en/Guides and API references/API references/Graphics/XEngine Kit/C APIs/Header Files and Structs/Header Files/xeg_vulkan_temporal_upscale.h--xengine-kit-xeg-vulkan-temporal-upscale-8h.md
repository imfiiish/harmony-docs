---
title: "xeg_vulkan_temporal_upscale.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-temporal-upscale-8h
fileName: xengine-kit-xeg-vulkan-temporal-upscale-8h
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:49"
---
# xeg_vulkan_temporal_upscale.h

#### Overview

APIs for the AI temporal upscaling of XEngine. The recommended upscaling factor is [1.25, 2.0]. Before using the APIs in this header file, you need to call the [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties) API to check whether the [XEG_TEMPORAL_UPSCALE_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporal_upscale_extension_name) extension is available.

**File to include:** <xengine/xeg_vulkan_temporal_upscale.h>

**Library:** libxengine.so

**System capability:** SystemCapability.Graphic.XEngine

**Since:** 5.0.0(12)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| struct [XEG_TemporalUpscaleCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-temporalupscalecreateinfo) | Describes the information about creating an [XEG_TemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporalupscale) object. When the information in the struct changes, a new [XEG_TemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporalupscale) object needs to be created. |
| struct [XEG_TemporalUpscaleDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-temporalupscaledescription) | Describes the input information when the AI temporal upscaling rendering command is delivered. |

#### Types

| Name | Description |
| --- | --- |
| VK_DEFINE_HANDLE([XEG_TemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporalupscale)) | Handle to the [XEG_TemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporalupscale) object. |
| typedef struct [XEG_TemporalUpscaleCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-temporalupscalecreateinfo) XEG_TemporalUpscaleCreateInfo | Describes the information about creating an [XEG_TemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporalupscale) object. When the information in the struct changes, a new [XEG_TemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporalupscale) object needs to be created. |
| typedef struct [XEG_TemporalUpscaleDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-temporalupscaledescription) XEG_TemporalUpscaleDescription | Describes the input information when the AI temporal upscaling rendering command is delivered. |
| typedef VkResult(VKAPI_ATTR * [PFN_HMS_XEG_CreateTemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_createtemporalupscale)) (VkDevice device, [XEG_TemporalUpscaleCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-temporalupscalecreateinfo) *pTemporalUpscaleInfo, [XEG_TemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporalupscale) *pTemporalUpscale) | Defines the function pointer for creating an [XEG_TemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporalupscale) object. |
| typedef void(VKAPI_ATTR * [PFN_HMS_XEG_CmdRenderTemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_cmdrendertemporalupscale)) (VkCommandBuffer commandBuffer, [XEG_TemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporalupscale) temporalUpscale, [XEG_TemporalUpscaleDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-temporalupscaledescription) *pDescription) | Defines the function pointer for recording the rendering command for AI temporal scaling. |
| typedef void(VKAPI_ATTR * [PFN_HMS_XEG_DestroyTemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_destroytemporalupscale)) ([XEG_TemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporalupscale) temporalUpscale) | Defines the function pointer for destroying an [XEG_TemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporalupscale) object. |

#### Functions

| Name | Description |
| --- | --- |
| VKAPI_ATTR VkResult VKAPI_CALL [HMS_XEG_CreateTemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_createtemporalupscale) (VkDevice device, [XEG_TemporalUpscaleCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-temporalupscalecreateinfo) *pTemporalUpscaleInfo, [XEG_TemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporalupscale) *pTemporalUpscale) | Creates an [XEG_TemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporalupscale) object. |
| VKAPI_ATTR void VKAPI_CALL [HMS_XEG_CmdRenderTemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_cmdrendertemporalupscale) (VkCommandBuffer commandBuffer, [XEG_TemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporalupscale) temporalUpscale, [XEG_TemporalUpscaleDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-temporalupscaledescription) *pDescription) | Records the rendering command for AI temporal scaling. |
| VKAPI_ATTR void VKAPI_CALL [HMS_XEG_DestroyTemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_destroytemporalupscale) ([XEG_TemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporalupscale) temporalUpscale) | Destroys the [XEG_TemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporalupscale) object. |
