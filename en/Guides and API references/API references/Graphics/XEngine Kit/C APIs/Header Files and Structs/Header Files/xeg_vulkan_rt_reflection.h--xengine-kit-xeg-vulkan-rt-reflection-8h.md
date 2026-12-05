---
title: "xeg_vulkan_rt_reflection.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-rt-reflection-8h
fileName: xengine-kit-xeg-vulkan-rt-reflection-8h
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:49"
---
# xeg_vulkan_rt_reflection.h

#### Overview

XEngine Ray-Traced Reflection feature APIs. Before using the APIs in this header file, you need to call the [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties) API to check whether the [XEG_RT_REFLECTION_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rt_reflection_extension_name) extension is available.

**File to include:** <xengine/xeg_vulkan_rt_reflection.h>

**Library:** libxengine.so

**System capability:** SystemCapability.Graphic.XEngine

**Since:** 6.0.0(20)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| struct [XEG_RTReflectionCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-rtreflectioncreateinfo) | Describes the information about creating an [XEG_RTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtreflection) object. When the information in the struct changes, a new [XEG_RTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtreflection) object needs to be created. |
| struct [XEG_RTReflectionDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-rtreflectiondescription) | Describes the input information for sending a ray intersection command. |

#### Types

| Name | Description |
| --- | --- |
| VK_DEFINE_HANDLE([XEG_RTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtreflection)) | Handle to [XEG_RTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtreflection). |
| typedef struct [XEG_RTReflectionCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-rtreflectioncreateinfo) XEG_RTReflectionCreateInfo | Describes the information about creating an [XEG_RTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtreflection) object. When the information in the struct changes, a new [XEG_RTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtreflection) object needs to be created. |
| typedef struct [XEG_RTReflectionDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-rtreflectiondescription) XEG_RTReflectionDescription | Describes the input information for sending a ray intersection command. |
| typedef VkResult(VKAPI_ATTR * [PFN_HMS_XEG_CreateRTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_creatertreflection)) (VkDevice device, const void *pCreateInfo, [XEG_RTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtreflection) *pRtReflection) | Defines the function pointer for creating an [XEG_RTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtreflection) object. |
| typedef VkResult (VKAPI_ATTR *[PFN_HMS_XEG_CmdRenderRTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_cmdrenderrtreflection))(VkCommandBuffer commandBuffer, [XEG_RTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtreflection) rtReflection, const void *pDescription) | Defines the function pointer for recording the command for computing the RT reflection hit information. |
| typedef void(VKAPI_ATTR *[PFN_HMS_XEG_DestroyRTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_destroyrtreflection)) ([XEG_RTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtreflection) rtReflection) | Defines the function pointer for destroying an [XEG_RTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtreflection) object. |

#### Functions

| Name | Description |
| --- | --- |
| VKAPI_ATTR VkResult VKAPI_CALL [HMS_XEG_CreateRTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_creatertreflection) (VkDevice device, const void *pCreateInfo, [XEG_RTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtreflection) *pRtReflection) | Creates an [XEG_RTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtreflection) object. |
| VKAPI_ATTR VkResult VKAPI_CALL [HMS_XEG_CmdRenderRTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_cmdrenderrtreflection) (VkCommandBuffer commandBuffer, [XEG_RTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtreflection) rtReflection, const void *pDescription) | Records the command for computing the ray-traced reflection hit information. |
| VKAPI_ATTR void VKAPI_CALL [HMS_XEG_DestroyRTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_destroyrtreflection) ([XEG_RTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtreflection) rtReflection) | Destroys an [XEG_RTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtreflection) object. |
