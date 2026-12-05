---
title: "xeg_gles_neural_upscale.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-gles-neural-upscale-8h
fileName: xengine-kit-xeg-gles-neural-upscale-8h
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:49"
---
# xeg_gles_neural_upscale.h

#### Overview

OpenGL ES APIs for the AI spatial upscaling of XEngine. Before using the APIs in this header file, you need to call the [HMS_XEG_GetString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_getstring) API to check whether the [XEG_NEURAL_UPSCALE_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neural_upscale_extension_name) or [XEG_NEURAL_UPSCALE2_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neural_upscale2_extension_name) extension is available.

When the [XEG_NEURAL_UPSCALE_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neural_upscale_extension_name) extension is available, the recommended upscaling factor is (1.0, 1.5].

When the [XEG_NEURAL_UPSCALE2_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neural_upscale2_extension_name) extension is available, the recommended upscaling factor is (1.0, 2.0].

**File to include:** <xengine/xeg_gles_neural_upscale.h>

**Library:** libxengine.so

**System capability:** SystemCapability.Graphic.XEngine

**Since:** 5.0.0(12)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

#### Summary

#### Macros

| Name | Description |
| --- | --- |
| [XEG_NEURAL_UPSCALE_SCISSOR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neural_upscale_scissor) 0x1U | Sets the upscaling cropping window parameters through the [HMS_XEG_NeuralUpscaleParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_neuralupscaleparameter) API. The cropping window is used to determine the area where the input image is sampled. When this macro is used to set the cropping window parameters, the param value passed to the API must be an unsigned integer array of four elements. Otherwise, undefined behavior will occur, for example, the rendering effect is incorrect or the program crashes. The values in the array are x, y, width, and height in sequence, where x and y determine the lower left corner of the cropping window, and width and height determine the width and height of the cropping window, respectively. This parameter is optional. If the cropping window parameters are not set, the default value is **(0, 0, **width of the input texture**, **height of the input texture**)**. |
| [XEG_NEURAL_UPSCALE_SHARPNESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neural_upscale_sharpness) 0x2U | Sets the upscaling sharpening parameters through the [HMS_XEG_NeuralUpscaleParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_neuralupscaleparameter) API. The recommended value range is [0.0, 1.0]. When this macro is used to set the upscaling sharpening parameters, the param value passed to the API must be a valid pointer to a float value. Otherwise, undefined behavior will occur, for example, the rendering effect is incorrect or the program crashes. This parameter is optional. If the parameter is not set, the default value is **0.2**. |
| [XEG_NEURAL_UPSCALE_INPUT_HANDLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neural_upscale_input_handle) 0x4U | Sets the **OH_NativeBuffer** handle associated with the upscaling input texture through the [HMS_XEG_NeuralUpscaleParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_neuralupscaleparameter) API. This parameter is mandatory when the [XEG_NEURAL_UPSCALE_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neural_upscale_extension_name) extension is available. This parameter does not need to be set when the [XEG_NEURAL_UPSCALE2_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neural_upscale2_extension_name) extension is available. |

#### Types

| Name | Description |
| --- | --- |
| typedef void(GL_APIENTRYP [PFN_HMS_XEG_NEURALUPSCALEPARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_neuralupscaleparameter)) (GLenum pname, GLvoid *param) | Defines the function pointer for setting the input parameters of AI spatial upscaling. |
| typedef void(GL_APIENTRYP [PFN_HMS_XEG_RENDERNEURALUPSCALE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_renderneuralupscale)) (GLuint inputTexture) | Defines the function pointer for executing the rendering command for AI spatial upscaling. |

#### Functions

| Name | Description |
| --- | --- |
| GL_APICALL void GL_APIENTRY [HMS_XEG_NeuralUpscaleParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_neuralupscaleparameter) (GLenum pname, GLvoid *param) | Sets the input parameters for AI spatial upscaling. |
| GL_APICALL void GL_APIENTRY [HMS_XEG_RenderNeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_renderneuralupscale) (GLuint inputTexture) | Executes the rendering command for AI spatial upscaling. |
