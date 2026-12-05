---
title: "abr_base.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/abr-base-8h
fileName: abr-base-8h
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > C API > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:48"
---
# abr_base.h

#### Overview

Declares ABR APIs used for different graphics APIs.

**File to include:** <graphics_game_sdk/abr_base.h>

**Library:** libabr.so

**System capability:** SystemCapability.GraphicsGame.RenderAccelerate

**Since:** 5.0.0(12)

**Related module:** [GraphicsAccelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| struct [ABR_Vector3](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/abr-vector3) | Describes an ABR 3D vector. |
| struct [ABR_CameraData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/abr-camera-data) | Describes the camera motion data of a game app's each frame. The ABR capability adaptively adjusts the buffer resolution factor according to the camera motion data. |

#### Types

| Name | Description |
| --- | --- |
| typedef struct [ABR_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_context) [ABR_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_context) | Describes the ABR context. |
| typedef enum [ABR_RenderAPI_Type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_renderapi_type-1) [ABR_RenderAPI_Type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_renderapi_type) | Describes the graphics API types supported by the ABR capability. |
| typedef struct [ABR_Vector3](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/abr-vector3) [ABR_Vector3](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_vector3) | Describes an ABR 3D vector. |
| typedef struct [ABR_CameraData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/abr-camera-data) [ABR_CameraData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_cameradata) | Describes the camera motion data of a game app's each frame. The ABR capability adaptively adjusts the buffer resolution factor according to the camera motion data. |
| typedef enum [ABR_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_errorcode-1) [ABR_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_errorcode) | Describes the error codes of ABR API calls. |

#### Enums

| Name | Description |
| --- | --- |
| [ABR_RenderAPI_Type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_renderapi_type-1) { RENDER_API_GLES = 0 } | Describes the graphics API types supported by the ABR capability. **RENDER_API_GLES** indicates the **OpenGL ES** API. |
| [ABR_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_errorcode-1) { ABR_SUCCESS = 0, ABR_INVALID_PARAMETER = 401, ABR_CONTEXT_CONFIG_AFTER_ACTIVE = 1009501001, ABR_CONTEXT_NOT_CONFIG = 1009501002, ABR_CONTEXT_NOT_ACTIVE = 1009501003, ABR_METADATA_INVALID = 1009501004, ABR_FRAMEBUFFER_INVALID = 1009501005 } | Describes the error codes of ABR API calls. |

#### Functions

| Name | Description |
| --- | --- |
| [ABR_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_context)* [HMS_ABR_CreateContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_createcontext)([ABR_RenderAPI_Type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_renderapi_type-1) type) | Creates an ABR context instance. Each time this API is successfully called, an [ABR_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_context) object is created and a pointer to the [ABR_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_context) object is returned. Currently, only the RENDER_API_GLES type is supported. If other types are used, the context fails to be created. |
| [ABR_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_errorcode-1) [HMS_ABR_SetTargetFps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_settargetfps)([ABR_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_context)* context, const uint32_t targetFps) | Sets the target frame rate of an ABR context instance. |
| [ABR_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_errorcode-1) [HMS_ABR_SetScaleRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_setscalerange)([ABR_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_context)* context, const float minValue, const float maxValue) | Sets the buffer resolution factor range of an ABR context instance. The value range of **minValue** and **maxValue** is [0.5, 1.0]. **minValue** must be less than or equal to **maxValue**. If the constraints are not met, the error code **ABR_INVALID_PARAMETER** is returned. |
| [ABR_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_errorcode-1) [HMS_ABR_Activate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_activate)([ABR_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_context)* context) | Activates an ABR context instance. Before activating an ABR context instance, you need to call [HMS_ABR_SetTargetFps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_settargetfps) and [HMS_ABR_SetScaleRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_setscalerange) to configure the instance properties. If the target frame rate or resolution range is not correctly configured, the error code **ABR_CONTEXT_NOT_CONFIG** is returned when [HMS_ABR_Activate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_activate) is called. |
| [ABR_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_errorcode-1) [HMS_ABR_IsActive](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_isactive)([ABR_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_context)* context, bool* isActive) | Checks whether an ABR context instance is activated. |
| [ABR_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_errorcode-1) [HMS_ABR_Deactivate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_deactivate)([ABR_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_context)* context) | Deactivates an ABR context instance. To activate the instance again, call the [HMS_ABR_Activate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_activate) API. |
| [ABR_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_errorcode-1) [HMS_ABR_UpdateCameraData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_updatecameradata)([ABR_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_context)* context, [ABR_CameraData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/abr-camera-data)* data) | Updates the camera motion data of each frame. Before the update, the [HMS_ABR_Activate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_activate) API must be called to activate the ABR context instance. If this API is called when the context instance is not activated, the error code **ABR_CONTEXT_NOT_ACTIVE** is returned. |
| [ABR_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_errorcode-1) [HMS_ABR_GetScale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_getscale)([ABR_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_context)* context, float* scale) | Obtains the ABR buffer resolution factor. |
| [ABR_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_errorcode-1) [HMS_ABR_GetNextScale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_getnextscale)([ABR_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_context)* context, float* scale) | Obtains the ABR buffer resolution factor of the next frame. |
| [ABR_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_errorcode-1) [HMS_ABR_DestroyContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_destroycontext)([ABR_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#abr_context)** context) | Destroys an ABR context instance and releases memory resources. |
