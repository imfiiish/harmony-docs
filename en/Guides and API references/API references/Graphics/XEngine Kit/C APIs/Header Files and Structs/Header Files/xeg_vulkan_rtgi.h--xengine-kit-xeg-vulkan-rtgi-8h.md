---
title: "xeg_vulkan_rtgi.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-rtgi-8h
fileName: xengine-kit-xeg-vulkan-rtgi-8h
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:49"
---
# xeg_vulkan_rtgi.h

#### Overview

Vulkan APIs for the Ray-Traced Global Illumination of XEngine, which provide two features: dynamic diffusion global illumination (DDGI) and neural network global illumination (NNGI). Before using the APIs in this header file, you need to call the [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties) API to check whether the [XEG_RTGI_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi_extension_name) extension is available.

**File to include:** <xengine/xeg_vulkan_rtgi.h>

**Library:** libxengine.so

**System capability:** SystemCapability.Graphic.XEngine

**Since:** 6.0.0(20)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| struct [XEG_DDGIVolumeEntryParameters](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-ddgivolumeentryparameters) | Describes the mandatory parameters of each DDGI volume. |
| struct [XEG_DDGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-ddgicreateinfo) | Describes the information required for creating an [XEG_RTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi) object with the DDGI feature. When the information in the struct changes, a new [XEG_RTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi) object needs to be created. |
| struct [XEG_DDGIDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-ddgidescription) | Describes the information required for updating the DDGI probe irradiance and rendering the output GI images. |
| struct [XEG_NNGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngicreateinfo) | Describes the information required for creating an [XEG_RTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi) object with the NNGI feature. When the information in the struct changes, a new [XEG_RTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi) object needs to be created. |
| struct [XEG_NNGIDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngidescription) | Describes the information required for updating the NNGI to compute the Ray-Traced Global Illumination. |

#### Types

| Name | Description |
| --- | --- |
| VK_DEFINE_HANDLE([XEG_RTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi)) | Handle to [XEG_RTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi). |
| typedef enum [XEG_RTGIQualityMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgiqualitymode) XEG_RTGIQualityMode | Enumerates output image quality modes. |
| typedef VkResult(VKAPI_PTR * [PFN_HMS_XEG_CreateRTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_creatertgi)) (VkDevice device, const void *pCreateInfo, [XEG_RTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi) *pRtGI) | Defines the function pointer for creating an [XEG_RTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi) object. |
| typedef void(VKAPI_PTR * [PFN_HMS_XEG_DestroyRTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_destroyrtgi)) ([XEG_RTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi) rtGI) | Defines the function pointer for destroying an [XEG_RTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi) object. |
| typedef VkResult(VKAPI_PTR * [PFN_HMS_XEG_CmdRenderRTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_cmdrenderrtgi)) (VkCommandBuffer commandBuffer, [XEG_RTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi) rtGI, const void *pDescription) | Defines the function pointer for executing a rendering command. |

#### Enums

| Name | Description |
| --- | --- |
| [XEG_RTGIQualityMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgiqualitymode) { XEG_RTGI_QUALITY_MODE_QUALITY = 0, XEG_RTGI_QUALITY_MODE_BALANCED = 1, XEG_RTGI_QUALITY_MODE_PERFORMANCE = 2 } | Enumerates output image quality modes. |

#### Functions

| Name | Description |
| --- | --- |
| VKAPI_ATTR VkResult VKAPI_CALL [HMS_XEG_CreateRTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_creatertgi) (VkDevice device, const void *pCreateInfo, [XEG_RTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi) *pRtGI) | Creates an [XEG_RTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi) object. |
| VKAPI_ATTR void VKAPI_CALL [HMS_XEG_DestroyRTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_destroyrtgi) ([XEG_RTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi) rtGI) | Destroys an [XEG_RTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi) object. |
| VKAPI_ATTR VkResult VKAPI_CALL [HMS_XEG_CmdRenderRTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_cmdrenderrtgi) (VkCommandBuffer commandBuffer, [XEG_RTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi) rtGI, const void *pDescription) | Executes the rendering command. |
