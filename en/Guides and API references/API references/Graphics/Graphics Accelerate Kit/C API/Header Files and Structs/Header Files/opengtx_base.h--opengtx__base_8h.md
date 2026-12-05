---
title: "opengtx_base.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/opengtx__base_8h
fileName: opengtx__base_8h
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > C API > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:49"
---
# opengtx_base.h

#### Overview

Declares OpenGTX APIs used for both the OpenGL ES and Vulkan graphics APIs.

**File to include:** <graphics_game_sdk/opengtx_base.h>

**Library:** libopengtx.so

**System capability:** SystemCapability.GraphicsGame.RenderAccelerate

**Since:** 5.0.0(12)

**Related module:** [GraphicsAccelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| struct [OpenGTX_ConfigDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___config_description) | Describes the OpenGTX property settings. |
| struct [OpenGTX_GameSceneInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___game_scene_info) | Describes the game scene information. This struct is passed by a game app after obtaining the scene information. |
| struct [OpenGTX_FrameRenderInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___frame_render_info) | Describes the frame rendering information. This struct is passed by a game app after obtaining the frame properties. The camera matrix in this parameter is typically used to optimize the image quality effect for render layer load-reduction schemes. |
| struct [OpenGTX_NetworkInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___network_info) | Describes the current device network information. This struct is passed by a game app after obtaining the network information. |
| struct [OpenGTX_ResolutionValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___resolution_value) | Describes the resolution of a game app. |
| struct [OpenGTX_Vector3](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___vector3) | Describes an OpenGTX 3D vector. |
| struct [OpenGTX_NetworkLatency](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___network_latency) | Describes the current device network latency information. This struct is passed by a game app after obtaining the network latency information. This parameter is typically used to optimize the network latency. |

#### Type Definitions

| Name | Description |
| --- | --- |
| typedef enum [OpenGTX_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_errorcode-1) [OpenGTX_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_errorcode) | Describes the error codes of OpenGTX API calls. |
| typedef enum [OpenGTX_LTPO_Mode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_ltpo_mode-1) [OpenGTX_LTPO_Mode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_ltpo_mode) | Describes the OpenGTX_LTPO modes for controlling the game frame rate. |
| typedef enum [OpenGTX_EngineType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_enginetype-1) [OpenGTX_EngineType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_enginetype) | Describes the underlying game engine types used by game apps. |
| typedef enum [OpenGTX_GameType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_gametype-1) [OpenGTX_GameType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_gametype) | Describes the game types. |
| typedef enum [OpenGTX_SceneID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_sceneid-1) [OpenGTX_SceneID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_sceneid) | Describes the OpenGTX game scene types. |
| typedef enum [OpenGTX_PictureQualityMaxLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_picturequalitymaxlevel-1) [OpenGTX_PictureQualityMaxLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_picturequalitymaxlevel) | Describes the game app image quality levels. |
| typedef enum [OpenGTX_TempLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_templevel-1) [OpenGTX_TempLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_templevel) | Describes the device temperature levels. |
| typedef struct [OpenGTX_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_context) [OpenGTX_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_context) | Describes the OpenGTX context. |
| typedef struct [OpenGTX_ConfigDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___config_description) [OpenGTX_ConfigDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_configdescription) | Describes the OpenGTX property settings. |
| typedef struct [OpenGTX_GameSceneInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___game_scene_info) [OpenGTX_GameSceneInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_gamesceneinfo) | Describes the game scene information. This struct is passed by a game app after obtaining the scene information. |
| typedef struct [OpenGTX_FrameRenderInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___frame_render_info) [OpenGTX_FrameRenderInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_framerenderinfo) | Describes the frame rendering information. This struct is passed by a game app after obtaining the frame properties. The camera matrix in this parameter is typically used to optimize the image quality effect for render layer load-reduction schemes. |
| typedef struct [OpenGTX_NetworkInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___network_info) [OpenGTX_NetworkInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_networkinfo) | Describes the current device network information. This struct is passed by a game app after obtaining the network information. |
| typedef struct [OpenGTX_ResolutionValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___resolution_value) [OpenGTX_ResolutionValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_resolutionvalue) | Describes the resolution of a game app. |
| typedef struct [OpenGTX_Vector3](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___vector3) [OpenGTX_Vector3](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_vector3) | Describes an OpenGTX 3D vector. |
| typedef struct [OpenGTX_NetworkLatency](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___network_latency) [OpenGTX_NetworkLatency](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_networklatency) | Describes the current device network latency information. This struct is passed by a game app after obtaining the network latency information. This parameter is typically used to optimize the network latency. |
| typedef void(* [OpenGTX_DeviceInfoCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_deviceinfocallback)) ([OpenGTX_TempLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_templevel-1)) | Callback for device temperature information. |

#### Enums

| Name | Description |
| --- | --- |
| [OpenGTX_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_errorcode-1) { OPENGTX_SUCCESS = 0, OPENGTX_INVALID_PARAMETER = 401, OPENGTX_CONTEXT_NOT_CONFIG = 1009502001, OPENGTX_CONTEXT_NOT_ACTIVE = 1009502002 } | Describes the error codes of OpenGTX API calls. |
| [OpenGTX_LTPO_Mode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_ltpo_mode-1) { SCENE_MODE = 0x0001, TOUCH_MODE = 0x0010, ADAPTIVE_MODE = 0x0100 } | Describes the OpenGTX_LTPO modes for controlling the game frame rate. |
| [OpenGTX_EngineType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_enginetype-1) { UNITY = 1, UNREAL = 2, MESSIAH = 3, COCOS = 4, OTHERS_ENGINE = 100 } | Describes the underlying game engine types used by game apps. |
| [OpenGTX_GameType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_gametype-1) { MOBA = 1, RPG = 2, FPS = 3, RAC = 4, OTHERS_TYPE = 100 } | Describes the game types. |
| [OpenGTX_SceneID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_sceneid-1) { LOGIN = 1, GAME_INTERFACE = 2, LOADING = 3, PLAYING = 4, SPECTATOR = 5, DEATH = 6, HEAVY_LOAD = 7, OTHERS_SCENE = 100 } | Describes the OpenGTX game scene types. |
| [OpenGTX_PictureQualityMaxLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_picturequalitymaxlevel-1) { SD = 1, HD = 2, FHD = 3, QHD = 4, UHD = 5 } | Describes the game app image quality levels. |
| [OpenGTX_TempLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_templevel-1) { TEMP_LEVEL1 = 1, TEMP_LEVEL2 = 2, TEMP_LEVEL3 = 3, TEMP_LEVEL4 = 4, TEMP_LEVEL5 = 5, TEMP_LEVEL6 = 6 } | Describes the device temperature levels. |

#### Functions

| Name | Description |
| --- | --- |
| [OpenGTX_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_context)* [HMS_OpenGTX_CreateContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_createcontext)([OpenGTX_DeviceInfoCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_deviceinfocallback) deviceInfoCallback) | Creates an OpenGTX context instance. Each time this API is successfully called, an [OpenGTX_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_context) object is created and a pointer to the [OpenGTX_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_context) object is returned. |
| [OpenGTX_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_errorcode-1) [HMS_OpenGTX_Activate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_activate)([OpenGTX_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_context)* context) | Activates an OpenGTX context instance. Before using an OpenGTX context instance, you need to activate it. |
| [OpenGTX_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_errorcode-1) [HMS_OpenGTX_Deactivate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_deactivate)([OpenGTX_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_context)* context) | Deactivates an OpenGTX context instance. To activate the instance again, call the [HMS_OpenGTX_Activate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_activate) API. |
| [OpenGTX_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_errorcode-1) [HMS_OpenGTX_SetConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_setconfiguration)([OpenGTX_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_context)* context, const [OpenGTX_ConfigDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___config_description)* config) | Initializes an OpenGTX context instance and sets the OpenGTX context instance properties. |
| [OpenGTX_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_errorcode-1) [HMS_OpenGTX_DispatchFrameRenderInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_dispatchframerenderinfo)([OpenGTX_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_context)* context, const [OpenGTX_FrameRenderInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___frame_render_info)* frameRenderInfo) | Sets the frame rendering information required for OpenGTX running. The information needs to be updated after each change to a frame. |
| [OpenGTX_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_errorcode-1) [HMS_OpenGTX_DispatchGameSceneInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_dispatchgamesceneinfo)([OpenGTX_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_context)* context, const [OpenGTX_GameSceneInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___game_scene_info)* gameSceneInfo) | Sets the game scene information required for OpenGTX running. |
| [OpenGTX_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_errorcode-1) [HMS_OpenGTX_DispatchNetworkInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_dispatchnetworkinfo)([OpenGTX_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_context)* context, const [OpenGTX_NetworkInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___network_info)* networkInfo) | Sets the network latency information required for OpenGTX running. |
| [OpenGTX_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_errorcode-1) [HMS_OpenGTX_DestroyContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_destroycontext)([OpenGTX_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_context)** context) | Destroys an OpenGTX context instance and releases memory resources. |
