---
title: "xeg_vulkan_adaptive_vrs.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-adaptive-vrs-8h
fileName: xengine-kit-xeg-vulkan-adaptive-vrs-8h
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:49"
---
# xeg_vulkan_adaptive_vrs.h

#### Overview

Vulkan APIs for the XEngine adaptive VRS feature. Before using the APIs in this header file, you need to call the [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties) API to check whether the [XEG_ADAPTIVE_VRS_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptive_vrs_extension_name) extension is available.

**File to include:** <xengine/xeg_vulkan_adaptive_vrs.h>

**Library:** libxengine.so

**System capability:** SystemCapability.Graphic.XEngine

**Since:** 5.0.0(12)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| struct [XEG_AdaptiveVRSCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-adaptivevrscreateinfo) | Describes the parameters for creating an [XEG_AdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptivevrs) object. When the information in the struct changes, a new [XEG_AdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptivevrs) object needs to be created. |
| struct [XEG_AdaptiveVRSDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-adaptivevrsdescription) | Describes the parameter information required for delivering the command for drawing the shading rate texture. The information needs to be updated for each frame. |

#### Types

| Name | Description |
| --- | --- |
| VK_DEFINE_HANDLE([XEG_AdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptivevrs)) | Handle to [XEG_AdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptivevrs). |
| typedef struct [XEG_AdaptiveVRSCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-adaptivevrscreateinfo) XEG_AdaptiveVRSCreateInfo | Describes the parameters for creating an [XEG_AdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptivevrs) object. When the information in the struct changes, a new [XEG_AdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptivevrs) object needs to be created. |
| typedef struct [XEG_AdaptiveVRSDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-adaptivevrsdescription) XEG_AdaptiveVRSDescription | Describes the parameter information required for delivering the command for drawing the shading rate texture. The information needs to be updated for each frame. |
| typedef VkResult(VKAPI_PTR * [PFN_HMS_XEG_CreateAdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_createadaptivevrs)) (VkDevice device, const [XEG_AdaptiveVRSCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-adaptivevrscreateinfo) *pXegAdaptiveVRSCreateInfo, [XEG_AdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptivevrs) *pXegAdaptiveVRS) | Defines the function pointer for creating an [XEG_AdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptivevrs) object. |
| typedef void(VKAPI_PTR * [PFN_HMS_XEG_CmdDispatchAdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_cmddispatchadaptivevrs)) (VkCommandBuffer commandBuffer, [XEG_AdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptivevrs) xegAdaptiveVRS, [XEG_AdaptiveVRSDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-adaptivevrsdescription) *pXegAdaptiveVRSDescription) | Defines the function pointer for executing a command for computing the adaptive VRS. |
| typedef void(VKAPI_PTR * [PFN_HMS_XEG_DestroyAdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_destroyadaptivevrs)) ([XEG_AdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptivevrs) xegAdaptiveVRS) | Defines the function pointer for destroying an [XEG_AdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptivevrs) object. |

#### Functions

| Name | Description |
| --- | --- |
| VKAPI_ATTR VkResult VKAPI_CALL [HMS_XEG_CreateAdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_createadaptivevrs) (VkDevice device, [XEG_AdaptiveVRSCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-adaptivevrscreateinfo) *pXegAdaptiveVRSCreateInfo, [XEG_AdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptivevrs) *pXegAdaptiveVRS) | Creates an [XEG_AdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptivevrs) object. |
| VKAPI_ATTR void VKAPI_CALL [HMS_XEG_CmdDispatchAdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_cmddispatchadaptivevrs) (VkCommandBuffer commandBuffer, [XEG_AdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptivevrs) xegAdaptiveVRS, [XEG_AdaptiveVRSDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-adaptivevrsdescription) *pXegAdaptiveVRSDescription) | Executes the command for computing the adaptive VRS. |
| VKAPI_ATTR void VKAPI_CALL [HMS_XEG_DestroyAdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_destroyadaptivevrs) ([XEG_AdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptivevrs) xegAdaptiveVRS) | Destroys an [XEG_AdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptivevrs) object. |
