---
title: "abr_gles.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/abr-gles-8h
fileName: abr-gles-8h
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > C API > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:49"
---
# abr_gles.h

#### Overview

Declares ABR APIs used for the OpenGL ES graphics API.

**File to include:** <graphics_game_sdk/abr_gles.h>

**Library:** libabr.so

**System capability:** SystemCapability.GraphicsGame.RenderAccelerate

**Since:** 5.0.0(12)

**Related module:** [GraphicsAccelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [ABR_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_errorcode-1) [HMS_ABR_MarkFrameBuffer_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_markframebuffer_gles)([ABR_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_context)* context) | Marks a GLES buffer for adaptive rendering. This API must be called before the rendering is started. |
| [ABR_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_errorcode-1) [HMS_ABR_GetScaledTexture_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_getscaledtexture_gles)([ABR_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_context)* context, uint32_t originTexture, uint32_t* scaledTexture) | Obtains the GLES texture index after adaptive buffer resolution adjustment based on the GLES texture index corresponding to the original resolution. Before calling this API, ensure that the original texture and rendering context are valid. **originTexture** indicates the ID of the original texture and cannot be **0**. Otherwise, **scaledTexture** cannot be correctly obtained, and the API function becomes invalid. **scaledTexture** cannot be a null pointer. Otherwise, the error code **ABR_INVALID_PARAMETER** is returned. |
