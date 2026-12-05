---
title: "xeg_vulkan_hps.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-hps-8h
fileName: xengine-kit-xeg-vulkan-hps-8h
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:49"
---
# xeg_vulkan_hps.h

#### Overview

XEngine high-performance shader APIs. Before using the APIs in this header file, you need to call the [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties) API to check whether the [XEG_HPS_RADIX_SORT_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps_radix_sort_extension_name) extension is available.

**File to include:** <xengine/xeg_vulkan_hps.h>

**Library:** libxengine.so

**System capability:** SystemCapability.Graphic.XEngine

**Since:** 6.0.0(20)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| struct [XEG_HPSCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-hpscreateinfo) | Describes the information about creating an [XEG_HPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps) object. |
| struct [XEG_HPSRadixSort](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-hpsradixsort) | Describes the HPS radix sort extension structure information. |
| struct [XEG_HPSRadixSortDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-hpsradixsortdescription) | Describes the information required when the [XEG_HPS_RADIX_SORT_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps_radix_sort_extension_name) extension is used for sorting. |

#### Types

| Name | Description |
| --- | --- |
| VK_DEFINE_HANDLE([XEG_HPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps)) | Handle to [XEG_HPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps). |
| typedef struct [XEG_HPSCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-hpscreateinfo) [XEG_HPSCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hpscreateinfo) | Describes the information about creating an [XEG_HPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps) object. |
| typedef struct [XEG_HPSRadixSort](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-hpsradixsort) [XEG_HPSRadixSort](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hpsradixsort) | Describes the HPS radix sort extension structure information. |
| typedef struct [XEG_HPSRadixSortDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-hpsradixsortdescription) [XEG_HPSRadixSortDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hpsradixsortdescription) | Describes the information required when the [XEG_HPS_RADIX_SORT_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps_radix_sort_extension_name) extension is used for sorting. |
| typedef VkResult(VKAPI_PTR * [PFN_HMS_XEG_CreateHPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_createhps)) (VkDevice device, const [XEG_HPSCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-hpscreateinfo) *pCreateInfo, [XEG_HPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps) *pHps) | Defines the function pointer for creating an [XEG_HPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps) object. |
| typedef void(VKAPI_PTR * [PFN_HMS_XEG_DestroyHPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_destroyhps)) ([XEG_HPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps) hps) | Defines the function pointer for destroying an [XEG_HPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps) object. |
| typedef VkResult(VKAPI_PTR * [PFN_HMS_XEG_CmdRadixSortHPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_cmdradixsorthps)) (VkCommandBuffer commandBuffer, [XEG_HPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps) hps, const [XEG_HPSRadixSortDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-hpsradixsortdescription) *pDescription) | Defines the function pointer for recording the HPS sorting command. Before using this API, you need to call the [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties) API to check whether the [XEG_HPS_RADIX_SORT_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps_radix_sort_extension_name) extension is supported. |

#### Functions

| Name | Description |
| --- | --- |
| VKAPI_ATTR VkResult VKAPI_CALL [HMS_XEG_CreateHPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_createhps) (VkDevice device, const [XEG_HPSCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-hpscreateinfo) *pCreateInfo, [XEG_HPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps) *pHps) | Creates an [XEG_HPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps) object. |
| VKAPI_ATTR void VKAPI_CALL [HMS_XEG_DestroyHPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_destroyhps) ([XEG_HPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps) hps) | Destroys an [XEG_HPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps) object. |
| VKAPI_ATTR VkResult VKAPI_CALL [HMS_XEG_CmdRadixSortHPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_cmdradixsorthps) (VkCommandBuffer commandBuffer, [XEG_HPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps) hps, const [XEG_HPSRadixSortDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-hpsradixsortdescription) *pDescription) | Records the HPS sorting command. Before using this API, you need to call the [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties) API to check whether the [XEG_HPS_RADIX_SORT_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps_radix_sort_extension_name) extension is supported. |
