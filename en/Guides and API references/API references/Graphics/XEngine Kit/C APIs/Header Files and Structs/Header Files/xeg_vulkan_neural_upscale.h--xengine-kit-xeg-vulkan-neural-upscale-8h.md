---
title: "xeg_vulkan_neural_upscale.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-neural-upscale-8h
fileName: xengine-kit-xeg-vulkan-neural-upscale-8h
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:49"
---
# xeg_vulkan_neural_upscale.h

#### Overview

Vulkan APIs for the AI spatial upscaling of XEngine. Before using the APIs in this header file, you need to call the [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties) API to check whether the [XEG_NEURAL_UPSCALE_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neural_upscale_extension_name) extension is available.

**File to include:** <xengine/xeg_vulkan_neural_upscale.h>

**Library:** libxengine.so

**System capability:** SystemCapability.Graphic.XEngine

**Since:** 26.0.0

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| struct [XEG_NeuralUpscaleCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-neuralupscalecreateinfo) | Describes the information about creating an [XEG_NeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neuralupscale) object. When the information in the struct changes, a new [XEG_NeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neuralupscale) object needs to be created. |
| struct [XEG_NeuralUpscaleDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-neuralupscaledescription) | Describes the image information required for delivering the AI spatial upscaling rendering command. |

#### Types

| Name | Description |
| --- | --- |
| VK_DEFINE_HANDLE([XEG_NeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neuralupscale)) | Handle to [XEG_NeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neuralupscale). |
| typedef struct [XEG_NeuralUpscaleCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-neuralupscalecreateinfo) XEG_NeuralUpscaleCreateInfo | Describes the information about creating an [XEG_NeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neuralupscale) object. When the information in the struct changes, a new [XEG_NeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neuralupscale) object needs to be created. |
| typedef struct [XEG_NeuralUpscaleDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-neuralupscaledescription) XEG_NeuralUpscaleDescription | Describes the image information required for delivering the AI spatial upscaling rendering command. |
| typedef VkResult(VKAPI_PTR * [PFN_HMS_XEG_CreateNeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_createneuralupscale)) (VkDevice device, const [XEG_NeuralUpscaleCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-neuralupscalecreateinfo) *pCreateInfo, [XEG_NeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neuralupscale) *pNeuralUpscale) | Defines the function pointer for creating an [XEG_NeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neuralupscale) object. |
| typedef VkResult(VKAPI_PTR * [PFN_HMS_XEG_CmdRenderNeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_cmdrenderneuralupscale)) (VkCommandBuffer commandBuffer, [XEG_NeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neuralupscale) neuralUpscale, const [XEG_NeuralUpscaleDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-neuralupscaledescription) *pDescription) | Defines the function pointer for executing the rendering command for AI spatial upscaling. |
| typedef void(VKAPI_PTR * [PFN_HMS_XEG_DestroyNeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_destroyneuralupscale)) ([XEG_NeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neuralupscale) neuralUpscale) | Defines the function pointer for destroying an [XEG_NeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neuralupscale) object. |

#### Functions

| Name | Description |
| --- | --- |
| VKAPI_ATTR VkResult VKAPI_CALL [HMS_XEG_CreateNeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_createneuralupscale)(VkDevice device, const [XEG_NeuralUpscaleCreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-neuralupscalecreateinfo) *pCreateInfo, [XEG_NeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neuralupscale) *pNeuralUpscale) | Creates an [XEG_NeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neuralupscale) object. |
| VKAPI_ATTR VkResult VKAPI_CALL [HMS_XEG_CmdRenderNeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_cmdrenderneuralupscale)(VkCommandBuffer commandBuffer, [XEG_NeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neuralupscale) neuralUpscale, const [XEG_NeuralUpscaleDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-neuralupscaledescription) *pDescription) | Executes the rendering command for AI spatial upscaling. |
| VKAPI_ATTR void VKAPI_CALL [HMS_XEG_DestroyNeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_destroyneuralupscale)([XEG_NeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neuralupscale) neuralUpscale) | Destroys an [XEG_NeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neuralupscale) object. |
