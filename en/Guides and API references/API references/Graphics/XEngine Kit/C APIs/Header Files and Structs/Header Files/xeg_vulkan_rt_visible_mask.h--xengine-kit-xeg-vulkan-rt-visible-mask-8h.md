---
title: "xeg_vulkan_rt_visible_mask.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-rt-visible-mask-8h
fileName: xengine-kit-xeg-vulkan-rt-visible-mask-8h
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:49"
---
# xeg_vulkan_rt_visible_mask.h

#### Overview

XEngine Ray-Traced VisibleMask (Ray-Traced Shadow and Ambient Occlusion) feature APIs. Before using the APIs in this header file, you need to call the [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties) API to check whether the [XEG_RT_SHADOW_AO_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rt_shadow_ao_extension_name) extension is available.

**File to include:** <xengine/xeg_vulkan_rt_visible_mask.h>

**Library:** libxengine.so

**System capability:** SystemCapability.Graphic.XEngine

**Since:** 6.0.0(20)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| struct [XEG_RTShadowAOCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-rtshadowaocreateinfo) | Describes the initialization information for creating an [XEG_RTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtvisiblemask) instance that supports the Ray-Traced Shadow and Ambient Occlusion effects. When the information in the struct changes, a new [XEG_RTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtvisiblemask) object needs to be created. |
| struct [XEG_RTShadowParameters](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-rtshadowparameters) | Ray-Traced Shadow (Shadow) algorithm parameters. |
| struct [XEG_RTAOParameters](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-rtaoparameters) | Ray-Traced Ambient Occlusion (AO) algorithm parameters. |
| struct [XEG_RTShadowAODenoiserParameters](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-rtshadowaodenoiserparameters) | Denoising parameters for the Ray-Traced Shadow and Ambient Occlusion algorithms. |
| struct [XEG_RTShadowAODescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-rtshadowaodescription) | Describes the input information of the rendering command for the Ray-Traced Shadow and Ambient Occlusion algorithms. |

#### Types

| Name | Description |
| --- | --- |
| VK_DEFINE_HANDLE([XEG_RTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtvisiblemask)) | Handle to [XEG_RTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtvisiblemask), which indicates the ray-traced VisibleMask feature instance. The Shadow and Ambient Occlusion effects are supported. |
| typedef enum [XEG_DenoiseQualityMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_denoisequalitymode) XEG_DenoiseQualityMode | Enumerates denoising quality modes. |
| typedef enum [XEG_TraversalMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_traversalmode) XEG_TraversalMode | Enumerates traversal modes. |
| typedef VkResult(VKAPI_PTR * [PFN_HMS_XEG_CreateRTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_creatertvisiblemask)) (VkDevice device, const void *pCreateInfo, [XEG_RTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtvisiblemask) *pRTVisibleMask) | Defines the function pointer for creating an [XEG_RTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtvisiblemask) object. |
| typedef VkResult(VKAPI_PTR * [PFN_HMS_XEG_CmdRenderRTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_cmdrenderrtvisiblemask)) (VkCommandBuffer commandBuffer, [XEG_RTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtvisiblemask) rtVisibleMask, const void *pDescription) | Defines the function pointer for recording the ray-traced VisibleMask rendering command. |
| typedef void(VKAPI_PTR * [PFN_HMS_XEG_DestroyRTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_destroyrtvisiblemask)) ([XEG_RTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtvisiblemask) rtVisibleMask) | Defines the function pointer for destroying an [XEG_RTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtvisiblemask) object. |

#### Enums

| Name | Description |
| --- | --- |
| [XEG_DenoiseQualityMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_denoisequalitymode) { XEG_DENOISE_QUALITY_MODE_NONE = 0, XEG_DENOISE_QUALITY_MODE_QUALITY = 1, XEG_DENOISE_QUALITY_MODE_BALANCED = 2, XEG_DENOISE_QUALITY_MODE_PERFORMANCES = 3 } | Enumerates denoising quality modes. |
| [XEG_TraversalMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_traversalmode) { XEG_TRAVERSAL_MODE_DEFAULT = 0, XEG_TRAVERSAL_MODE_PERFORMANCES = 1 } | Enumerates traversal modes. |

#### Functions

| Name | Description |
| --- | --- |
| VKAPI_ATTR VkResult VKAPI_CALL [HMS_XEG_CreateRTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_creatertvisiblemask) (VkDevice device, const void *pCreateInfo, [XEG_RTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtvisiblemask) *pRTVisibleMask) | Creates an [XEG_RTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtvisiblemask) object. |
| VKAPI_ATTR VkResult VKAPI_CALL [HMS_XEG_CmdRenderRTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_cmdrenderrtvisiblemask) (VkCommandBuffer commandBuffer, [XEG_RTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtvisiblemask) rtVisibleMask, const void *pDescription) | Records the ray-traced VisibleMask rendering command. |
| VKAPI_ATTR void VKAPI_CALL [HMS_XEG_DestroyRTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_destroyrtvisiblemask) ([XEG_RTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtvisiblemask) rtVisibleMask) | Destroys an [XEG_RTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtvisiblemask) object. |
