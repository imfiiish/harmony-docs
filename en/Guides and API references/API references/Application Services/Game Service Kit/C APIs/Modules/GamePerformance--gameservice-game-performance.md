---
title: "GamePerformance"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance
fileName: gameservice-game-performance
lang: en
section: "Guides and API references > API references > Application Services > Game Service Kit > C APIs > Modules"
updated: "2026-12-02 11:55:08"
---
# GamePerformance

#### Overview

This section provides the definition of the C APIs in the game scene perception module.

**System capability:** SystemCapability.GameService.GamePerformance

**Since:** 5.0.2(14)

#### Summary

#### Files

| Name | Description |
| --- | --- |
| [game_performance.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance-h) | Declares the basic concepts of the game scene perception module. |

#### Types

| Name | Description |
| --- | --- |
| typedef struct [GamePerformance_DeviceInfo](#gameperformance_deviceinfo) [GamePerformance_DeviceInfo](#gameperformance_deviceinfo) | Defines device performance information. |
| typedef struct [GamePerformance_GpuInfo](#gameperformance_gpuinfo) [GamePerformance_GpuInfo](#gameperformance_gpuinfo) | Defines GPU performance information. |
| typedef struct [GamePerformance_CpuInfo](#gameperformance_cpuinfo) [GamePerformance_CpuInfo](#gameperformance_cpuinfo) | Defines CPU performance information. |
| typedef struct [GamePerformance_ThermalInfo](#gameperformance_thermalinfo) [GamePerformance_ThermalInfo](#gameperformance_thermalinfo) | Defines temperature information. |
| typedef struct [GamePerformance_ThermalInfoQueryParameters](#gameperformance_thermalinfoqueryparameters) [GamePerformance_ThermalInfoQueryParameters](#gameperformance_thermalinfoqueryparameters) | Defines the parameters for querying temperature information. |
| typedef struct [GamePerformance_InitParameters](#gameperformance_initparameters) [GamePerformance_InitParameters](#gameperformance_initparameters) | Defines initialization parameters. |
| typedef struct [GamePerformance_PackageInfo](#gameperformance_packageinfo) [GamePerformance_PackageInfo](#gameperformance_packageinfo) | Defines game package information. |
| typedef struct [GamePerformance_ConfigInfo](#gameperformance_configinfo) [GamePerformance_ConfigInfo](#gameperformance_configinfo) | Defines game configuration. |
| typedef struct [GamePerformance_SceneInfo](#gameperformance_sceneinfo) [GamePerformance_SceneInfo](#gameperformance_sceneinfo) | Defines game scene information. |
| typedef struct [GamePerformance_NetInfo](#gameperformance_netinfo) [GamePerformance_NetInfo](#gameperformance_netinfo) | Defines game network information. |
| typedef struct [GamePerformance_PlayerInfo](#gameperformance_playerinfo) [GamePerformance_PlayerInfo](#gameperformance_playerinfo) | Defines game player information. |
| typedef enum [GamePerformance_EngineType](#gameperformance_enginetype) [GamePerformance_EngineType](#gameperformance_enginetype) | Defines game engine types. |
| typedef enum [GamePerformance_GameType](#gameperformance_gametype) [GamePerformance_GameType](#gameperformance_gametype) | Defines game types. |
| typedef enum [GamePerformance_PictureQualityLevel](#gameperformance_picturequalitylevel) [GamePerformance_PictureQualityLevel](#gameperformance_picturequalitylevel) | Defines image quality levels. |
| typedef enum [GamePerformance_SceneImportanceLevel](#gameperformance_sceneimportancelevel) [GamePerformance_SceneImportanceLevel](#gameperformance_sceneimportancelevel) | Defines importance levels of game scenes. |
| typedef enum [GamePerformance_CpuLevel](#gameperformance_cpulevel) [GamePerformance_CpuLevel](#gameperformance_cpulevel) | Defines CPU levels. |
| typedef enum [GamePerformance_GpuLevel](#gameperformance_gpulevel) [GamePerformance_GpuLevel](#gameperformance_gpulevel) | Defines GPU levels. |
| typedef enum [GamePerformance_DdrLevel](#gameperformance_ddrlevel) [GamePerformance_DdrLevel](#gameperformance_ddrlevel) | Defines DDR levels. |
| typedef enum [GamePerformance_NetLoad](#gameperformance_netload) [GamePerformance_NetLoad](#gameperformance_netload) | Defines game network load levels. |
| typedef enum [GamePerformance_ErrorCode](#gameperformance_errorcode) [GamePerformance_ErrorCode](#gameperformance_errorcode) | Enumerates the error codes. |
| typedef enum [GamePerformance_DeviceInfoType](#gameperformance_deviceinfotype) [GamePerformance_DeviceInfoType](#gameperformance_deviceinfotype) | Defines device performance information types. |
| typedef enum [GamePerformance_TouchAreaShape](#gameperformance_touchareashape) [GamePerformance_TouchAreaShape](#gameperformance_touchareashape) | Defines the shape of a touch control area. |
| typedef enum [GamePerformance_TouchAreaCoordinateType](#gameperformance_touchareacoordinatetype) [GamePerformance_TouchAreaCoordinateType](#gameperformance_touchareacoordinatetype) | Defines the coordinate type of a touch control area. |
| typedef struct [GamePerformance_TouchArea](#gameperformance_toucharea) [GamePerformance_TouchArea](#gameperformance_toucharea) | Defines a touch control area. |
| typedef struct [GamePerformance_TouchInfo](#gameperformance_touchinfo) [GamePerformance_TouchInfo](#gameperformance_touchinfo) | Defines touch control information. |
| typedef void(*[GamePerformance_ThermalLevelChangedCallback](#gameperformance_thermallevelchangedcallback)) ([GamePerformance_DeviceInfo](#gameperformance_deviceinfo) *deviceInfo, void *userData) | Callback function used in [HMS_GamePerformance_RegisterThermalLevelChangedCallback](#hms_gameperformance_registerthermallevelchangedcallback). This callback will be triggered once when the temperature level changes to a level below 3, and will be triggered every 10 seconds when the temperature level changes to level 3 or higher. |

#### Enumerations

| Name | Description |
| --- | --- |
| [GamePerformance_EngineType](#gameperformance_enginetype) { GAME_PERFORMANCE_ENGINE_TYPE_UNITY = 1, GAME_PERFORMANCE_ENGINE_TYPE_UNREAL = 2, GAME_PERFORMANCE_ENGINE_TYPE_MESSIAH = 3, GAME_PERFORMANCE_ENGINE_TYPE_COCOS = 4, GAME_PERFORMANCE_ENGINE_TYPE_OTHERS = 200 } | Describes engine types. |
| [GamePerformance_GameType](#gameperformance_gametype) { GAME_PERFORMANCE_GAME_TYPE_MOBA = 1, GAME_PERFORMANCE_GAME_TYPE_RPG = 2, GAME_PERFORMANCE_GAME_TYPE_FPS = 3, GAME_PERFORMANCE_GAME_TYPE_FTG = 4, GAME_PERFORMANCE_GAME_TYPE_RAC = 5, GAME_PERFORMANCE_GAME_TYPE_OTHERS = 200 } | Describes game types. |
| [GamePerformance_PictureQualityLevel](#gameperformance_picturequalitylevel) { GAME_PERFORMANCE_PQL_SMOOTH = 1, GAME_PERFORMANCE_PQL_BALANCED = 2, GAME_PERFORMANCE_PQL_HD = 3, GAME_PERFORMANCE_PQL_HDR = 4, GAME_PERFORMANCE_PQL_UHD = 5 } | Describes image quality levels. |
| [GamePerformance_SceneImportanceLevel](#gameperformance_sceneimportancelevel) { GAME_PERFORMANCE_SIL_LEVEL1 = 1, GAME_PERFORMANCE_SIL_LEVEL2 = 2, GAME_PERFORMANCE_SIL_LEVEL3 = 3, GAME_PERFORMANCE_SIL_LEVEL4 = 4, GAME_PERFORMANCE_SIL_LEVEL5 = 5 } | Describes game scene importance levels. |
| [GamePerformance_CpuLevel](#gameperformance_cpulevel) { GAME_PERFORMANCE_CPU_LEVEL_LOW = 1, GAME_PERFORMANCE_CPU_LEVEL_MIDDLE = 2, GAME_PERFORMANCE_CPU_LEVEL_HIGH = 3 } | Describes CPU levels. |
| [GamePerformance_GpuLevel](#gameperformance_gpulevel) { GAME_PERFORMANCE_GPU_LEVEL_LOW = 1, GAME_PERFORMANCE_GPU_LEVEL_MIDDLE = 2, GAME_PERFORMANCE_GPU_LEVEL_HIGH = 3 } | Describes GPU levels. |
| [GamePerformance_DdrLevel](#gameperformance_ddrlevel) { GAME_PERFORMANCE_DDR_LEVEL_LOW = 1, GAME_PERFORMANCE_DDR_LEVEL_MIDDLE = 2, GAME_PERFORMANCE_DDR_LEVEL_HIGH = 3 } | Describes DDR levels. |
| [GamePerformance_NetLoad](#gameperformance_netload) { GAME_PERFORMANCE_NET_LOAD_LIGHT = 1, GAME_PERFORMANCE_NET_LOAD_MODERATE = 2, GAME_PERFORMANCE_NET_LOAD_HEAVY = 3 } | Describes network load levels. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) { GAME_PERFORMANCE_SUCCESS = 0, GAME_PERFORMANCE_PARAM_INVALID = 401, GAME_PERFORMANCE_INTERNAL_ERROR = 1010300001, GAME_PERFORMANCE_AUTH_FAILED = 1010300002, GAME_PERFORMANCE_INVALID_REQUEST = 1010300003, GAME_PERFORMANCE_PARAM_ERROR = 1010300004 } | Describes error codes. **GAME_PERFORMANCE_PARAM_ERROR** is supported since 6.0.2(22). |
| [GamePerformance_DeviceInfoType](#gameperformance_deviceinfotype) { GAME_PERFORMANCE_DEVICEINFO_TYPE_THERMAL = 0, GAME_PERFORMANCE_DEVICEINFO_TYPE_GPU = 1, GAME_PERFORMANCE_DEVICEINFO_TYPE_CPU = 2 } | Describes device performance information types. **GAME_PERFORMANCE_DEVICEINFO_TYPE_CPU** is supported since 6.0.2(22). |
| [GamePerformance_TouchAreaShape](#gameperformance_touchareashape) { GAMEPERFORMANCE_TOUCH_AREA_SHAPE_RECTANGLE = 0 } | Describes the shape of a game touch control area. **GamePerformance_TouchAreaShape** is supported since 26.0.1. |
| [GamePerformance_TouchAreaCoordinateType](#gameperformance_touchareacoordinatetype) { GAMEPERFORMANCE_TOUCH_AREA_COORDINATE_TYPE_NORMALIZED = 0 } | Describes the coordinate type of a touch control area. **GamePerformance_TouchAreaCoordinateType** is supported since 26.0.1. |

#### Functions

| Name | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_CreateInitParameters](#hms_gameperformance_createinitparameters) ([GamePerformance_InitParameters](#gameperformance_initparameters) **initParameters) | Creates a [GamePerformance_InitParameters](#gameperformance_initparameters) instance, which will be used in the [HMS_GamePerformance_Init](#hms_gameperformance_init) method. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_DestroyInitParameters](#hms_gameperformance_destroyinitparameters) ([GamePerformance_InitParameters](#gameperformance_initparameters) **initParameters) | Destroys the [GamePerformance_InitParameters](#gameperformance_initparameters) instance when it is no longer in use. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_InitParameters_SetBundleName](#hms_gameperformance_initparameters_setbundlename) ([GamePerformance_InitParameters](#gameperformance_initparameters) *initParameters, const char *bundleName) | Sets the package name for a [GamePerformance_InitParameters](#gameperformance_initparameters) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_InitParameters_SetAppVersion](#hms_gameperformance_initparameters_setappversion) ([GamePerformance_InitParameters](#gameperformance_initparameters) *initParameters, const char *appVersion) | Sets the version number for a [GamePerformance_InitParameters](#gameperformance_initparameters) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_Init](#hms_gameperformance_init) ([GamePerformance_InitParameters](#gameperformance_initparameters) *initParameters) | Initializes the game scene perception module. **Note**: Before calling **HMS_GamePerformance_Init**, ensure that **bundleName** and **appVersion** have been set. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_CreatePackageInfo](#hms_gameperformance_createpackageinfo) ([GamePerformance_PackageInfo](#gameperformance_packageinfo) **packageInfo) | Creates a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance, which will be used in the [HMS_GamePerformance_UpdatePackageInfo](#hms_gameperformance_updatepackageinfo) method. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_DestroyPackageInfo](#hms_gameperformance_destroypackageinfo) ([GamePerformance_PackageInfo](#gameperformance_packageinfo) **packageInfo) | Destroys the [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance when it is no longer in use. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_PackageInfo_SetBundleName](#hms_gameperformance_packageinfo_setbundlename) ([GamePerformance_PackageInfo](#gameperformance_packageinfo) *packageInfo, const char *bundleName) | Sets the package name for a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_PackageInfo_SetAppVersion](#hms_gameperformance_packageinfo_setappversion) ([GamePerformance_PackageInfo](#gameperformance_packageinfo) *packageInfo, const char *appVersion) | Sets the version number for a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_PackageInfo_SetEngineType](#hms_gameperformance_packageinfo_setenginetype) ([GamePerformance_PackageInfo](#gameperformance_packageinfo) *packageInfo, const [GamePerformance_EngineType](#gameperformance_enginetype) engineType) | Sets the engine type for a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_PackageInfo_SetEngineVersion](#hms_gameperformance_packageinfo_setengineversion) ([GamePerformance_PackageInfo](#gameperformance_packageinfo) *packageInfo, const char *engineVersion) | Sets the engine version for a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_PackageInfo_SetGameType](#hms_gameperformance_packageinfo_setgametype) ([GamePerformance_PackageInfo](#gameperformance_packageinfo) *packageInfo, const [GamePerformance_GameType](#gameperformance_gametype) gameType) | Sets the game type for a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_PackageInfo_SetVulkanSupported](#hms_gameperformance_packageinfo_setvulkansupported) ([GamePerformance_PackageInfo](#gameperformance_packageinfo) *packageInfo, const bool vulkanSupported) | Sets whether Vulkan is supported for a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_UpdatePackageInfo](#hms_gameperformance_updatepackageinfo) ([GamePerformance_PackageInfo](#gameperformance_packageinfo) *packageInfo) | Updates game package information. **Note**: Before calling **HMS_GamePerformance_UpdatePackageInfo**, ensure that **bundleName** and **appVersion** have been set. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_CreateConfigInfo](#hms_gameperformance_createconfiginfo) ([GamePerformance_ConfigInfo](#gameperformance_configinfo) **configInfo) | Creates a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance, which will be used in the [HMS_GamePerformance_UpdateConfigInfo](#hms_gameperformance_updateconfiginfo) method. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_DestroyConfigInfo](#hms_gameperformance_destroyconfiginfo) ([GamePerformance_ConfigInfo](#gameperformance_configinfo) **configInfo) | Destroys the [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance when it is no longer in use. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_ConfigInfo_SetMaxPictureQualityLevel](#hms_gameperformance_configinfo_setmaxpicturequalitylevel) ([GamePerformance_ConfigInfo](#gameperformance_configinfo) *configInfo, const [GamePerformance_PictureQualityLevel](#gameperformance_picturequalitylevel) maxPictureQualityLevel) | Sets the maximum image quality level for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_ConfigInfo_SetCurrentPictureQualityLevel](#hms_gameperformance_configinfo_setcurrentpicturequalitylevel) ([GamePerformance_ConfigInfo](#gameperformance_configinfo) *configInfo, const [GamePerformance_PictureQualityLevel](#gameperformance_picturequalitylevel) currentPictureQualityLevel) | Sets the current image quality level for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_ConfigInfo_SetMaxFrameRate](#hms_gameperformance_configinfo_setmaxframerate) ([GamePerformance_ConfigInfo](#gameperformance_configinfo) *configInfo, const int64_t maxFrameRate) | Sets the maximum frame rate for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_ConfigInfo_SetCurrentFrameRate](#hms_gameperformance_configinfo_setcurrentframerate) ([GamePerformance_ConfigInfo](#gameperformance_configinfo) *configInfo, const int64_t currentFrameRate) | Sets the current frame rate for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_ConfigInfo_SetMaxResolution](#hms_gameperformance_configinfo_setmaxresolution) ([GamePerformance_ConfigInfo](#gameperformance_configinfo) *configInfo, const char *maxResolution) | Sets the maximum resolution for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_ConfigInfo_SetCurrentResolution](#hms_gameperformance_configinfo_setcurrentresolution) ([GamePerformance_ConfigInfo](#gameperformance_configinfo) *configInfo, const char *currentResolution) | Sets the current resolution for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_ConfigInfo_SetAntiAliasingEnabled](#hms_gameperformance_configinfo_setantialiasingenabled) ([GamePerformance_ConfigInfo](#gameperformance_configinfo) *configInfo, const bool antiAliasingEnabled) | Sets whether to enable anti-aliasing for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_ConfigInfo_SetShadowEnabled](#hms_gameperformance_configinfo_setshadowenabled) ([GamePerformance_ConfigInfo](#gameperformance_configinfo) *configInfo, const bool shadowEnabled) | Sets whether to enable the shadow effect for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_ConfigInfo_SetMultithreadingEnabled](#hms_gameperformance_configinfo_setmultithreadingenabled) ([GamePerformance_ConfigInfo](#gameperformance_configinfo) *configInfo, const bool multithreadingEnabled) | Sets whether to enable multi-threading for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_ConfigInfo_SetParticleEnabled](#hms_gameperformance_configinfo_setparticleenabled) ([GamePerformance_ConfigInfo](#gameperformance_configinfo) *configInfo, const bool particleEnabled) | Sets whether to enable the particle effect for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_ConfigInfo_SetHdModeEnabled](#hms_gameperformance_configinfo_sethdmodeenabled) ([GamePerformance_ConfigInfo](#gameperformance_configinfo) *configInfo, const bool hdModeEnabled) | Sets whether to enable the HD mode for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_UpdateConfigInfo](#hms_gameperformance_updateconfiginfo) ([GamePerformance_ConfigInfo](#gameperformance_configinfo) *configInfo) | Updates game configuration. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_CreateSceneInfo](#hms_gameperformance_createsceneinfo) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) **sceneInfo) | Creates a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance, which will be used in the [HMS_GamePerformance_UpdateSceneInfo](#hms_gameperformance_updatesceneinfo) method. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_DestroySceneInfo](#hms_gameperformance_destroysceneinfo) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) **sceneInfo) | Destroys the [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance when it is no longer in use. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_SceneInfo_SetSceneID](#hms_gameperformance_sceneinfo_setsceneid) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo, const int64_t sceneID) | Sets the scene ID for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_SceneInfo_SetDescription](#hms_gameperformance_sceneinfo_setdescription) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo, const char *description) | Sets the scene description for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_SceneInfo_SetSubSceneID](#hms_gameperformance_sceneinfo_setsubsceneid) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo, const char *subSceneID) | Sets the sub-scene ID for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_SceneInfo_SetSubDescription](#hms_gameperformance_sceneinfo_setsubdescription) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo, const char *subDescription) | Sets the sub-scene description for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_SceneInfo_SetImportanceLevel](#hms_gameperformance_sceneinfo_setimportancelevel) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo, const [GamePerformance_SceneImportanceLevel](#gameperformance_sceneimportancelevel) importanceLevel) | Sets the scene importance level for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_SceneInfo_SetSceneFrequency](#hms_gameperformance_sceneinfo_setscenefrequency) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo, const int64_t sceneFrequency) | Sets the number of times a scene occurs in a round of a game for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_SceneInfo_SetSceneTime](#hms_gameperformance_sceneinfo_setscenetime) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo, const int64_t sceneTime) | Sets the scene duration for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_SceneInfo_SetRecommendedCpuLevel](#hms_gameperformance_sceneinfo_setrecommendedcpulevel) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo, const [GamePerformance_CpuLevel](#gameperformance_cpulevel) recommendedCpuLevel) | Sets the recommended CPU level for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_SceneInfo_SetRecommendedGpuLevel](#hms_gameperformance_sceneinfo_setrecommendedgpulevel) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo, const [GamePerformance_GpuLevel](#gameperformance_gpulevel) recommendedGpuLevel) | Sets the recommended GPU level for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_SceneInfo_SetRecommendedDdrLevel](#hms_gameperformance_sceneinfo_setrecommendedddrlevel) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo, const [GamePerformance_DdrLevel](#gameperformance_ddrlevel) recommendedDdrLevel) | Sets the recommended DDR level for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_SceneInfo_SetMaxFrameRate](#hms_gameperformance_sceneinfo_setmaxframerate) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo, const int64_t maxFrameRate) | Sets the maximum frame rate of a scene for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_SceneInfo_SetCurrentFrameRate](#hms_gameperformance_sceneinfo_setcurrentframerate) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo, const int64_t currentFrameRate) | Sets the current frame rate of a scene for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_SceneInfo_SetKeyThread](#hms_gameperformance_sceneinfo_setkeythread) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo, const char *keyThread) | Sets the key thread for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_SceneInfo_SetDrawCallCount](#hms_gameperformance_sceneinfo_setdrawcallcount) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo, const int64_t drawCallCount) | Sets the average number of draw calls per frame for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_SceneInfo_SetVertexCount](#hms_gameperformance_sceneinfo_setvertexcount) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo, const int64_t vertexCount) | Sets the average number of model vertices per frame for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_SceneInfo_SetTriangleCount](#hms_gameperformance_sceneinfo_settrianglecount) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo, const int64_t triangleCount) | Sets the average number of model triangles per frame for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_SceneInfo_SetShaderCount](#hms_gameperformance_sceneinfo_setshadercount) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo, const int64_t shaderCount) | Sets the average number of shaders per frame for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_SceneInfo_SetTextureCount](#hms_gameperformance_sceneinfo_settexturecount) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo, const int64_t textureCount) | Sets the average number of textures per frame for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_SceneInfo_SetMeshCount](#hms_gameperformance_sceneinfo_setmeshcount) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo, const int64_t meshCount) | Sets the average number of meshes per frame for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_SceneInfo_SetChannelCount](#hms_gameperformance_sceneinfo_setchannelcount) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo, const int64_t channelCount) | Sets the number of channels rendered per frame for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_SceneInfo_SetParticipantCount](#hms_gameperformance_sceneinfo_setparticipantcount) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo, const int64_t participantCount) | Sets the number of players on the same screen in a scene for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_UpdateSceneInfo](#hms_gameperformance_updatesceneinfo) ([GamePerformance_SceneInfo](#gameperformance_sceneinfo) *sceneInfo) | Updates game scene information. **Note**: Before calling **HMS_GamePerformance_UpdateSceneInfo**, ensure that **sceneID** and **importanceLevel** have been set. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_CreateNetInfo](#hms_gameperformance_createnetinfo) ([GamePerformance_NetInfo](#gameperformance_netinfo) **netInfo) | Creates a [GamePerformance_NetInfo](#gameperformance_netinfo) instance, which will be used in the [HMS_GamePerformance_UpdateNetInfo](#hms_gameperformance_updatenetinfo) method. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_DestroyNetInfo](#hms_gameperformance_destroynetinfo) ([GamePerformance_NetInfo](#gameperformance_netinfo) **netInfo) | Destroys the [GamePerformance_NetInfo](#gameperformance_netinfo) instance when it is no longer in use. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_NetInfo_SetTotalLatency](#hms_gameperformance_netinfo_settotallatency) ([GamePerformance_NetInfo](#gameperformance_netinfo) *netInfo, const int64_t total) | Sets the total network latency for a [GamePerformance_NetInfo](#gameperformance_netinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_NetInfo_SetUplinkLatency](#hms_gameperformance_netinfo_setuplinklatency) ([GamePerformance_NetInfo](#gameperformance_netinfo) *netInfo, const int64_t up) | Sets the uplink network latency for a [GamePerformance_NetInfo](#gameperformance_netinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_NetInfo_SetDownlinkLatency](#hms_gameperformance_netinfo_setdownlinklatency) ([GamePerformance_NetInfo](#gameperformance_netinfo) *netInfo, const int64_t down) | Sets the downlink network latency for a [GamePerformance_NetInfo](#gameperformance_netinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_NetInfo_SetServerLatency](#hms_gameperformance_netinfo_setserverlatency) ([GamePerformance_NetInfo](#gameperformance_netinfo) *netInfo, const int64_t server) | Sets the server network latency for a [GamePerformance_NetInfo](#gameperformance_netinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_NetInfo_SetNetLoad](#hms_gameperformance_netinfo_setnetload) ([GamePerformance_NetInfo](#gameperformance_netinfo) *netInfo, const [GamePerformance_NetLoad](#gameperformance_netload) netLoad) | Sets the network load for a [GamePerformance_NetInfo](#gameperformance_netinfo) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_UpdateNetInfo](#hms_gameperformance_updatenetinfo) ([GamePerformance_NetInfo](#gameperformance_netinfo) *netInfo) | Updates game network information. **Note**: Before calling **HMS_GamePerformance_UpdateNetInfo**, ensure that **totalLatency** has been set. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_CreatePlayerInfo](#hms_gameperformance_createplayerinfo) ([GamePerformance_PlayerInfo](#gameperformance_playerinfo) **playerInfo) | Creates a [GamePerformance_PlayerInfo](#gameperformance_playerinfo) instance, which will be used in the [HMS_GamePerformance_UpdatePlayerInfo](#hms_gameperformance_updateplayerinfo) method. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_DestroyPlayerInfo](#hms_gameperformance_destroyplayerinfo) ([GamePerformance_PlayerInfo](#gameperformance_playerinfo) **playerInfo) | Destroys the [GamePerformance_PlayerInfo](#gameperformance_playerinfo) instance when it is no longer in use. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_CreateTouchInfo](#hms_gameperformance_createtouchinfo) ([GamePerformance_TouchInfo](#gameperformance_touchinfo) **touchInfo) | Creates a [GamePerformance_TouchInfo](#gameperformance_touchinfo) instance, which will be used in the [HMS_GamePerformance_UpdateTouchInfo](#hms_gameperformance_updatetouchinfo) method. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_DestroyTouchInfo](#hms_gameperformance_destroytouchinfo) ([GamePerformance_TouchInfo](#gameperformance_touchinfo) **touchInfo) | Destroys the [GamePerformance_TouchInfo](#gameperformance_touchinfo) instance when it is no longer in use. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_CreateTouchArea](#hms_gameperformance_createtoucharea) ([GamePerformance_TouchArea](#gameperformance_toucharea) **touchArea) | Creates a [GamePerformance_TouchArea](#gameperformance_toucharea) instance, which will be used in the [HMS_GamePerformance_TouchInfo_AddTouchArea](#hms_gameperformance_touchinfo_addtoucharea) method. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_DestroyTouchArea](#hms_gameperformance_destroytoucharea) ([GamePerformance_TouchArea](#gameperformance_toucharea) **touchArea) | Destroys the [GamePerformance_TouchArea](#gameperformance_toucharea) instance when it is no longer in use. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_PlayerInfo_SetGamePlayerId](#hms_gameperformance_playerinfo_setgameplayerid) ([GamePerformance_PlayerInfo](#gameperformance_playerinfo) *playerInfo, const char *gamePlayerId) | Sets the player ID for a [GamePerformance_PlayerInfo](#gameperformance_playerinfo) instance. **Note**: **gamePlayerId**, **teamPlayerId**, and **thirdOpenId** cannot be empty at the same time. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_TouchArea_SetAreaShape](#hms_gameperformance_toucharea_setareashape) ([GamePerformance_TouchArea](#gameperformance_toucharea) *touchArea, const GamePerformance_TouchAreaShape areaShape) | Sets the shape of the touch control area for a [GamePerformance_TouchArea](#gameperformance_toucharea) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_TouchArea_SetCoordinateType](#hms_gameperformance_toucharea_setcoordinatetype) ([GamePerformance_TouchArea](#gameperformance_toucharea) *touchArea, const GamePerformance_TouchAreaCoordinateType coordinateType) | Sets the coordinate type of the touch control area for a [GamePerformance_TouchArea](#gameperformance_toucharea) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_TouchInfo_AddTouchArea](#hms_gameperformance_touchinfo_addtoucharea) ([GamePerformance_TouchInfo](#gameperformance_touchinfo) *touchInfo, GamePerformance_TouchArea *touchArea) | Adds a touch control area to [GamePerformance_TouchInfo](#gameperformance_touchinfo). |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_TouchArea_SetBoundary](#hms_gameperformance_toucharea_setboundary) ([GamePerformance_TouchArea](#gameperformance_toucharea) *touchArea, double xMin, double xMax, double yMin, double yMax) | Sets the boundary for a [GamePerformance_TouchArea](#gameperformance_toucharea) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_PlayerInfo_SetTeamPlayerId](#hms_gameperformance_playerinfo_setteamplayerid) ([GamePerformance_PlayerInfo](#gameperformance_playerinfo) *playerInfo, const char *teamPlayerId) | Sets the team player ID for a [GamePerformance_PlayerInfo](#gameperformance_playerinfo) instance. **Note**: **gamePlayerId**, **teamPlayerId**, and **thirdOpenId** cannot be empty at the same time. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_PlayerInfo_SetThirdOpenId](#hms_gameperformance_playerinfo_setthirdopenid) ([GamePerformance_PlayerInfo](#gameperformance_playerinfo) *playerInfo, const char *thirdOpenId) | Sets the official game account for a [GamePerformance_PlayerInfo](#gameperformance_playerinfo) instance. **Note**: **gamePlayerId**, **teamPlayerId**, and **thirdOpenId** cannot be empty at the same time. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_UpdatePlayerInfo](#hms_gameperformance_updateplayerinfo) ([GamePerformance_PlayerInfo](#gameperformance_playerinfo) *playerInfo) | Updates game player information. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_UpdateTouchInfo](#hms_gameperformance_updatetouchinfo) ([GamePerformance_TouchInfo](#gameperformance_touchinfo) *touchInfo) | Updates game touch control information. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_RegisterThermalLevelChangedCallback](#hms_gameperformance_registerthermallevelchangedcallback) ([GamePerformance_DeviceInfoType](#gameperformance_deviceinfotype) *types[], size_t size, [GamePerformance_ThermalLevelChangedCallback](#gameperformance_thermallevelchangedcallback) callback, void *userData) | Subscribes to temperature change events by registering the temperature change callback. When the trigger point is reached, this callback will be called. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_UnregisterThermalLevelChangedCallback](#hms_gameperformance_unregisterthermallevelchangedcallback) ([GamePerformance_ThermalLevelChangedCallback](#gameperformance_thermallevelchangedcallback) callback) | Deregisters specified callbacks for temperature changes. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_UnregisterAllThermalLevelChangedCallbacks](#hms_gameperformance_unregisterallthermallevelchangedcallbacks) (void) | Deregisters all the temperature change callbacks. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_CreateThermalInfoQueryParameters](#hms_gameperformance_createthermalinfoqueryparameters) ([GamePerformance_ThermalInfoQueryParameters](#gameperformance_thermalinfoqueryparameters) **parameters) | Creates a [GamePerformance_ThermalInfoQueryParameters](#gameperformance_thermalinfoqueryparameters) instance, which will be used in the [HMS_GamePerformance_QueryThermalInfo](#hms_gameperformance_querythermalinfo) method. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_DestroyThermalInfoQueryParameters](#hms_gameperformance_destroythermalinfoqueryparameters) ([GamePerformance_ThermalInfoQueryParameters](#gameperformance_thermalinfoqueryparameters) **parameters) | Destroys the [GamePerformance_ThermalInfoQueryParameters](#gameperformance_thermalinfoqueryparameters) instance when it is no longer in use. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_ThermalInfoQueryParameters_SetNeedsPrediction](#hms_gameperformance_thermalinfoqueryparameters_setneedsprediction) ([GamePerformance_ThermalInfoQueryParameters](#gameperformance_thermalinfoqueryparameters) *parameters, const bool needsPrediction) | Sets whether to predict the temperature trend for a [GamePerformance_ThermalInfoQueryParameters](#gameperformance_thermalinfoqueryparameters) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_ThermalInfoQueryParameters_SetTargetThermalLevel](#hms_gameperformance_thermalinfoqueryparameters_settargetthermallevel) ([GamePerformance_ThermalInfoQueryParameters](#gameperformance_thermalinfoqueryparameters) *parameters, const int32_t targetThermalLevel) | Sets the target temperature level for predicting the temperature trend for a [GamePerformance_ThermalInfoQueryParameters](#gameperformance_thermalinfoqueryparameters) instance. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_QueryThermalInfo](#hms_gameperformance_querythermalinfo) ([GamePerformance_ThermalInfoQueryParameters](#gameperformance_thermalinfoqueryparameters) *parameters, [GamePerformance_ThermalInfo](#gameperformance_thermalinfo) **thermalInfo) | Queries temperature information. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_DestroyThermalInfo](#hms_gameperformance_destroythermalinfo) ([GamePerformance_ThermalInfo](#gameperformance_thermalinfo) **thermalInfo) | Destroys the [GamePerformance_ThermalInfo](#gameperformance_thermalinfo) instance when it is no longer in use. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_QueryGpuInfo](#hms_gameperformance_querygpuinfo) ([GamePerformance_GpuInfo](#gameperformance_gpuinfo) **gpuInfo) | Queries GPU performance information. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_DestroyGpuInfo](#hms_gameperformance_destroygpuinfo) ([GamePerformance_GpuInfo](#gameperformance_gpuinfo) **gpuInfo) | Destroys the [GamePerformance_GpuInfo](#gameperformance_gpuinfo) instance when it is no longer in use. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_QueryCpuInfo](#hms_gameperformance_querycpuinfo) ([GamePerformance_CpuInfo](#gameperformance_cpuinfo) **cpuInfo) | Queries CPU performance information. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_DestroyCpuInfo](#hms_gameperformance_destroycpuinfo) ([GamePerformance_CpuInfo](#gameperformance_cpuinfo) **cpuInfo) | Destroys the [GamePerformance_CpuInfo](#gameperformance_cpuinfo) instance when it is no longer in use. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_DeviceInfo_GetThermalInfo](#hms_gameperformance_deviceinfo_getthermalinfo) ([GamePerformance_DeviceInfo](#gameperformance_deviceinfo) *deviceInfo, [GamePerformance_ThermalInfo](#gameperformance_thermalinfo) **thermalInfo) | Obtains the temperature information [GamePerformance_ThermalInfo](#gameperformance_thermalinfo) from the device performance information [GamePerformance_DeviceInfo](#gameperformance_deviceinfo). |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_ThermalInfo_GetThermalMargin](#hms_gameperformance_thermalinfo_getthermalmargin) ([GamePerformance_ThermalInfo](#gameperformance_thermalinfo) *thermalInfo, int32_t *thermalMargin) | Obtains the temperature time margin from the temperature information [GamePerformance_ThermalInfo](#gameperformance_thermalinfo). |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_ThermalInfo_GetThermalTrend](#hms_gameperformance_thermalinfo_getthermaltrend) ([GamePerformance_ThermalInfo](#gameperformance_thermalinfo) *thermalInfo, int32_t *thermalTrend) | Obtains the temperature trend from [GamePerformance_ThermalInfo](#gameperformance_thermalinfo). |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_ThermalInfo_GetThermalLevel](#hms_gameperformance_thermalinfo_getthermallevel) ([GamePerformance_ThermalInfo](#gameperformance_thermalinfo) *thermalInfo, int32_t *thermalLevel) | Obtains the temperature level from [GamePerformance_ThermalInfo](#gameperformance_thermalinfo). |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_ThermalInfo_GetRecommendNormalizedCurrent](#hms_gameperformance_thermalinfo_getrecommendnormalizedcurrent) ([GamePerformance_ThermalInfo](#gameperformance_thermalinfo) *thermalInfo, int32_t *recommendCurrent) | Obtains the recommended operating current from [GamePerformance_ThermalInfo](#gameperformance_thermalinfo). If the current operating current is higher than the recommended value, the temperature trend **thermalTrend** will be greater than 0, indicating a risk of device overheating. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_ThermalInfo_GetNowNormalizedCurrent](#hms_gameperformance_thermalinfo_getnownormalizedcurrent) ([GamePerformance_ThermalInfo](#gameperformance_thermalinfo) *thermalInfo, int32_t *nowCurrent) | Obtains the current operating current from [GamePerformance_ThermalInfo](#gameperformance_thermalinfo). |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_ThermalInfo_GetRecommendMaxNormalizedCurrent](#hms_gameperformance_thermalinfo_getrecommendmaxnormalizedcurrent) ([GamePerformance_ThermalInfo](#gameperformance_thermalinfo) *thermalInfo, int32_t *recommendMaxCurrent) | Obtains the recommended maximum operating current from [GamePerformance_ThermalInfo](#gameperformance_thermalinfo). If the current operating current is higher than this value, the device will immediately heat up. |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_DeviceInfo_GetGpuInfo](#hms_gameperformance_deviceinfo_getgpuinfo) ([GamePerformance_DeviceInfo](#gameperformance_deviceinfo) *deviceInfo, [GamePerformance_GpuInfo](#gameperformance_gpuinfo) **gpuInfo) | Obtains the GPU performance information [GamePerformance_GpuInfo](#gameperformance_gpuinfo) from the device performance information [GamePerformance_DeviceInfo](#gameperformance_deviceinfo). |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_GpuInfo_GetGpuLoadLevel](#hms_gameperformance_gpuinfo_getgpuloadlevel) ([GamePerformance_GpuInfo](#gameperformance_gpuinfo) *gpuInfo, int32_t *gpuLoadLevel) | Obtains the GPU load information from [GamePerformance_GpuInfo](#gameperformance_gpuinfo). |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_GpuInfo_GetVertexLoadLevel](#hms_gameperformance_gpuinfo_getvertexloadlevel) ([GamePerformance_GpuInfo](#gameperformance_gpuinfo) *gpuInfo, int32_t *vertexLoadLevel) | Obtains the GPU vertex processing load level from [GamePerformance_GpuInfo](#gameperformance_gpuinfo). |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_GpuInfo_GetFragmentLoadLevel](#hms_gameperformance_gpuinfo_getfragmentloadlevel) ([GamePerformance_GpuInfo](#gameperformance_gpuinfo) *gpuInfo, int32_t *fragmentLoadLevel) | Obtains the GPU fragment processing load level from [GamePerformance_GpuInfo](#gameperformance_gpuinfo). |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_GpuInfo_GetTextureLoadLevel](#hms_gameperformance_gpuinfo_gettextureloadlevel) ([GamePerformance_GpuInfo](#gameperformance_gpuinfo) *gpuInfo, int32_t *textureLoadLevel) | Obtains the GPU texture processing load level from [GamePerformance_GpuInfo](#gameperformance_gpuinfo). |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_GpuInfo_GetBandwidthLoadLevel](#hms_gameperformance_gpuinfo_getbandwidthloadlevel) ([GamePerformance_GpuInfo](#gameperformance_gpuinfo) *gpuInfo, int32_t *bandwidthLoadLevel) | Obtains the GPU bandwidth load level from [GamePerformance_GpuInfo](#gameperformance_gpuinfo). |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_GpuInfo_GetCurrentFrequency](#hms_gameperformance_gpuinfo_getcurrentfrequency) ([GamePerformance_GpuInfo](#gameperformance_gpuinfo) *gpuInfo, int32_t *currentFrequency) | Obtains the GPU frequency information from [GamePerformance_GpuInfo](#gameperformance_gpuinfo). |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_DeviceInfo_GetCpuInfo](#hms_gameperformance_deviceinfo_getcpuinfo) ([GamePerformance_DeviceInfo](#gameperformance_deviceinfo) *deviceInfo, [GamePerformance_CpuInfo](#gameperformance_cpuinfo) **cpuInfo) | Obtains the CPU performance information [GamePerformance_CpuInfo](#gameperformance_cpuinfo) from the device performance information [GamePerformance_DeviceInfo](#gameperformance_deviceinfo). |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_CpuInfo_GetCpuLoadLevel](#hms_gameperformance_cpuinfo_getcpuloadlevel) ([GamePerformance_CpuInfo](#gameperformance_cpuinfo) *cpuInfo, int32_t *cpuLoadLevel) | Obtains the overall CPU load level from [GamePerformance_CpuInfo](#gameperformance_cpuinfo). |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_CpuInfo_GetSingleThreadLoadLevel](#hms_gameperformance_cpuinfo_getsinglethreadloadlevel) ([GamePerformance_CpuInfo](#gameperformance_cpuinfo) *cpuInfo, int32_t *singleThreadLoadLevel) | Obtains the overall load level of the heaviest thread in the game from [GamePerformance_CpuInfo](#gameperformance_cpuinfo). |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) [HMS_GamePerformance_DestroyDeviceInfo](#hms_gameperformance_destroydeviceinfo) ([GamePerformance_DeviceInfo](#gameperformance_deviceinfo) **deviceInfo) | Destroys the [GamePerformance_DeviceInfo](#gameperformance_deviceinfo) instance when it is no longer in use. |

#### Type Description

#### GamePerformance_ConfigInfo

```
typedef struct GamePerformance_ConfigInfo GamePerformance_ConfigInfo
```

**Description**

Defines game configuration information.

**Since:** 5.0.2(14)

#### GamePerformance_CpuInfo

```
typedef struct GamePerformance_CpuInfo GamePerformance_CpuInfo
```

**Description**

Defines CPU performance information.

**Since:** 6.0.2(22)

#### GamePerformance_DeviceInfo

```
typedef struct GamePerformance_DeviceInfo GamePerformance_DeviceInfo
```

**Description**

Defines device performance information.

**Since:** 5.0.2(14)

#### GamePerformance_TouchArea

```
typedef struct GamePerformance_TouchArea GamePerformance_TouchArea
```

**Description**

Defines a touch control area.

**Since:** 26.0.1

#### GamePerformance_TouchInfo

```
typedef struct GamePerformance_TouchInfo GamePerformance_TouchInfo
```

**Description**

Defines touch control information.

**Since:** 26.0.1

#### GamePerformance_GpuInfo

```
typedef struct GamePerformance_GpuInfo GamePerformance_GpuInfo
```

**Description**

Defines GPU performance information.

**Since:** 5.0.2(14)

#### GamePerformance_InitParameters

```
typedef struct GamePerformance_InitParameters GamePerformance_InitParameters
```

**Description**

Defines initialization parameters.

**Since:** 5.0.2(14)

#### GamePerformance_NetInfo

```
typedef struct GamePerformance_NetInfo GamePerformance_NetInfo
```

**Description**

Defines game network information.

**Since:** 5.0.2(14)

#### GamePerformance_PackageInfo

```
typedef struct GamePerformance_PackageInfo GamePerformance_PackageInfo
```

**Description**

Defines game package information.

**Since:** 5.0.2(14)

#### GamePerformance_PlayerInfo

```
typedef struct GamePerformance_PlayerInfo GamePerformance_PlayerInfo
```

**Description**

Defines game player information.

**Since:** 5.0.2(14)

#### GamePerformance_SceneInfo

```
typedef struct GamePerformance_SceneInfo GamePerformance_SceneInfo
```

**Description**

Defines game scene information.

**Since:** 5.0.2(14)

#### GamePerformance_ThermalInfo

```
typedef struct GamePerformance_ThermalInfo GamePerformance_ThermalInfo
```

**Description**

Defines temperature information.

**Since:** 5.0.2(14)

#### GamePerformance_ThermalInfoQueryParameters

```
typedef struct GamePerformance_ThermalInfoQueryParameters GamePerformance_ThermalInfoQueryParameters
```

**Description**

Defines the parameters for querying temperature information.

**Since:** 5.0.2(14)

#### GamePerformance_ThermalLevelChangedCallback

```
typedef void(*GamePerformance_ThermalLevelChangedCallback) (GamePerformance_DeviceInfo *deviceInfo, void *userData)
```

**Description**

Callback function used in [HMS_GamePerformance_RegisterThermalLevelChangedCallback](#hms_gameperformance_registerthermallevelchangedcallback). This callback will be triggered once when the temperature level changes to a level below 3, and will be triggered every 10 seconds when the temperature level changes to level 3 or higher.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| deviceInfo | Device details [GamePerformance_DeviceInfo](#gameperformance_deviceinfo). |
| userData | User-specified data. User-defined parameter. |

#### Enumeration Description

#### GamePerformance_CpuLevel

```
enum GamePerformance_CpuLevel
```

**Description**

Defines CPU levels.

**Since:** 5.0.2(14)

| Enumerated Value | Description |
| --- | --- |
| GAME_PERFORMANCE_CPU_LEVEL_LOW | Low |
| GAME_PERFORMANCE_CPU_LEVEL_MIDDLE | Middle |
| GAME_PERFORMANCE_CPU_LEVEL_HIGH | High |

#### GamePerformance_DdrLevel

```
enum GamePerformance_DdrLevel
```

**Description**

Defines DDR levels.

**Since:** 5.0.2(14)

| Enumerated Value | Description |
| --- | --- |
| GAME_PERFORMANCE_DDR_LEVEL_LOW | Low |
| GAME_PERFORMANCE_DDR_LEVEL_MIDDLE | Middle |
| GAME_PERFORMANCE_DDR_LEVEL_HIGH | High |

#### GamePerformance_DeviceInfoType

```
enum GamePerformance_DeviceInfoType
```

**Description**

Defines the device performance information types returned by callbacks.

**Since:** 5.0.2(14)

| Enumerated Value | Description |
| --- | --- |
| GAME_PERFORMANCE_DEVICEINFO_TYPE_THERMAL | Temperature information. |
| GAME_PERFORMANCE_DEVICEINFO_TYPE_GPU | GPU performance information. |
| GAME_PERFORMANCE_DEVICEINFO_TYPE_CPU | CPU performance information. **Since:** 6.0.2(22) |

#### GamePerformance_EngineType

```
enum GamePerformance_EngineType
```

**Description**

Defines game engine types.

**Since:** 5.0.2(14)

| Enumerated Value | Description |
| --- | --- |
| GAME_PERFORMANCE_ENGINE_TYPE_UNITY | Unity. |
| GAME_PERFORMANCE_ENGINE_TYPE_UNREAL | Unreal. |
| GAME_PERFORMANCE_ENGINE_TYPE_MESSIAH | Messiah. |
| GAME_PERFORMANCE_ENGINE_TYPE_COCOS | Cocos. |
| GAME_PERFORMANCE_ENGINE_TYPE_OTHERS | Other engine types. |

#### GamePerformance_ErrorCode

```
enum GamePerformance_ErrorCode
```

**Description**

Enumerates the error codes.

**Since:** 5.0.2(14)

| Enumerated Value | Description |
| --- | --- |
| GAME_PERFORMANCE_SUCCESS | Success. |
| GAME_PERFORMANCE_PARAM_INVALID | Invalid parameter. |
| GAME_PERFORMANCE_INTERNAL_ERROR | Internal system error. |
| GAME_PERFORMANCE_AUTH_FAILED | Authentication failure. |
| GAME_PERFORMANCE_INVALID_REQUEST | Invalid request. |
| GAME_PERFORMANCE_PARAM_ERROR | Invalid parameter. Since: 6.0.2(22) |

#### GamePerformance_GameType

```
enum GamePerformance_GameType
```

**Description**

Defines game types.

**Since:** 5.0.2(14)

| Enumerated Value | Description |
| --- | --- |
| GAME_PERFORMANCE_GAME_TYPE_MOBA | Multiplayer online battle arena (MOBA). |
| GAME_PERFORMANCE_GAME_TYPE_RPG | Role-playing game (RPG). |
| GAME_PERFORMANCE_GAME_TYPE_FPS | First-person shooter (FPS). |
| GAME_PERFORMANCE_GAME_TYPE_FTG | Fight technology game (FTG). |
| GAME_PERFORMANCE_GAME_TYPE_RAC | Racing game (RAC). |
| GAME_PERFORMANCE_GAME_TYPE_OTHERS | Other game types. |

#### GamePerformance_GpuLevel

```
enum GamePerformance_GpuLevel
```

**Description**

Defines GPU levels.

**Since:** 5.0.2(14)

| Enumerated Value | Description |
| --- | --- |
| GAME_PERFORMANCE_GPU_LEVEL_LOW | Low |
| GAME_PERFORMANCE_GPU_LEVEL_MIDDLE | Middle |
| GAME_PERFORMANCE_GPU_LEVEL_HIGH | High |

#### GamePerformance_NetLoad

```
enum GamePerformance_NetLoad
```

**Description**

Defines game network load levels.

**Since:** 5.0.2(14)

| Enumerated Value | Description |
| --- | --- |
| GAME_PERFORMANCE_NET_LOAD_LIGHT | Light load. |
| GAME_PERFORMANCE_NET_LOAD_MODERATE | Medium load. |
| GAME_PERFORMANCE_NET_LOAD_HEAVY | Heavy load. |

#### GamePerformance_PictureQualityLevel

```
enum GamePerformance_PictureQualityLevel
```

**Description**

Defines image quality levels.

**Since:** 5.0.2(14)

| Enumerated Value | Description |
| --- | --- |
| GAME_PERFORMANCE_PQL_SMOOTH | Smooth. |
| GAME_PERFORMANCE_PQL_BALANCED | Balanced. |
| GAME_PERFORMANCE_PQL_HD | HD. |
| GAME_PERFORMANCE_PQL_HDR | HDR. |
| GAME_PERFORMANCE_PQL_UHD | UHD. |

#### GamePerformance_SceneImportanceLevel

```
enum GamePerformance_SceneImportanceLevel
```

**Description**

Defines the importance level of a game scene. The value ranges from 1 to 5. A larger value indicates a higher level of importance.

**Since:** 5.0.2(14)

| Enumerated Value | Description |
| --- | --- |
| GAME_PERFORMANCE_SIL_LEVEL1 | Level 1. |
| GAME_PERFORMANCE_SIL_LEVEL2 | Level 2. |
| GAME_PERFORMANCE_SIL_LEVEL3 | Level 3. |
| GAME_PERFORMANCE_SIL_LEVEL4 | Level 4. |
| GAME_PERFORMANCE_SIL_LEVEL5 | Level 5. |

#### GamePerformance_TouchAreaShape

```
enum GamePerformance_TouchAreaShape
```

**Description**

Defines the shape of a game touch control area.

**Since:** 26.0.1

| Enumerated Value | Description |
| --- | --- |
| GAMEPERFORMANCE_TOUCH_AREA_SHAPE_RECTANGLE | Rectangle. |

#### GamePerformance_TouchAreaCoordinateType

```
enum GamePerformance_TouchAreaCoordinateType
```

**Description**

Defines the coordinate type of a game touch control area.

**Since:** 26.0.1

| Enumerated Value | Description |
| --- | --- |
| GAMEPERFORMANCE_TOUCH_AREA_COORDINATE_TYPE_NORMALIZED | Normalized coordinates. |

#### Function Description

#### HMS_GamePerformance_ConfigInfo_SetAntiAliasingEnabled()

```
GamePerformance_ErrorCode HMS_GamePerformance_ConfigInfo_SetAntiAliasingEnabled (GamePerformance_ConfigInfo *configInfo, const bool antiAliasingEnabled)
```

**Description**

Sets whether to enable anti-aliasing for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| configInfo | Pointer to a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| antiAliasingEnabled | Indicates whether to enable anti-aliasing. - **true**: yes - **false**: no The default value is **false**. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_ConfigInfo_SetCurrentFrameRate()

```
GamePerformance_ErrorCode HMS_GamePerformance_ConfigInfo_SetCurrentFrameRate (GamePerformance_ConfigInfo *configInfo, const int64_t currentFrameRate)
```

**Description**

Sets the current frame rate for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| configInfo | Pointer to a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| currentFrameRate | Current frame rate, in fps. The value range is [1, 144]. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_ConfigInfo_SetCurrentPictureQualityLevel()

```
GamePerformance_ErrorCode HMS_GamePerformance_ConfigInfo_SetCurrentPictureQualityLevel (GamePerformance_ConfigInfo *configInfo, const GamePerformance_PictureQualityLevel currentPictureQualityLevel)
```

**Description**

Sets the current image quality level for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| configInfo | Pointer to a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| currentPictureQualityLevel | Current image quality level [GamePerformance_PictureQualityLevel](#gameperformance_picturequalitylevel). |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_ConfigInfo_SetCurrentResolution()

```
GamePerformance_ErrorCode HMS_GamePerformance_ConfigInfo_SetCurrentResolution (GamePerformance_ConfigInfo *configInfo, const char *currentResolution)
```

**Description**

Sets the current resolution for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| configInfo | Pointer to a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| currentResolution | Current resolution, which is in AxB format, for example, **1260x1980**. The value length range is [1, 32]. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_ConfigInfo_SetHdModeEnabled()

```
GamePerformance_ErrorCode HMS_GamePerformance_ConfigInfo_SetHdModeEnabled (GamePerformance_ConfigInfo *configInfo, const bool hdModeEnabled)
```

**Description**

Sets whether to enable the HD mode for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| configInfo | Pointer to a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| hdModeEnabled | Indicates whether to enable the HD mode. - **true**: yes - **false**: no The default value is **false**. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_ConfigInfo_SetMaxFrameRate()

```
GamePerformance_ErrorCode HMS_GamePerformance_ConfigInfo_SetMaxFrameRate (GamePerformance_ConfigInfo *configInfo, const int64_t maxFrameRate)
```

**Description**

Sets the maximum frame rate for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| configInfo | Pointer to a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| maxFrameRate | Maximum frame rate, in fps. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_ConfigInfo_SetMaxPictureQualityLevel()

```
GamePerformance_ErrorCode HMS_GamePerformance_ConfigInfo_SetMaxPictureQualityLevel (GamePerformance_ConfigInfo *configInfo, const GamePerformance_PictureQualityLevel maxPictureQualityLevel)
```

**Description**

Sets the maximum image quality level for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| configInfo | Pointer to a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| maxPictureQualityLevel | Supported highest image quality level [GamePerformance_PictureQualityLevel](#gameperformance_picturequalitylevel). |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_ConfigInfo_SetMaxResolution()

```
GamePerformance_ErrorCode HMS_GamePerformance_ConfigInfo_SetMaxResolution (GamePerformance_ConfigInfo *configInfo, const char *maxResolution)
```

**Description**

Sets the maximum resolution for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| configInfo | Pointer to a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| maxResolution | Maximum resolution, which is in AxB format, for example, **1260x1980**. The value length range is [1, 32]. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_ConfigInfo_SetMultithreadingEnabled()

```
GamePerformance_ErrorCode HMS_GamePerformance_ConfigInfo_SetMultithreadingEnabled (GamePerformance_ConfigInfo *configInfo, const bool multithreadingEnabled)
```

**Description**

Sets whether to enable multi-threading for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| configInfo | Pointer to a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| multithreadingEnabled | Indicates whether to enable multi-threading. - **true**: yes - **false**: no The default value is **false**. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_ConfigInfo_SetParticleEnabled()

```
GamePerformance_ErrorCode HMS_GamePerformance_ConfigInfo_SetParticleEnabled (GamePerformance_ConfigInfo *configInfo, const bool particleEnabled)
```

**Description**

Sets whether to enable the particle effect for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| configInfo | Pointer to a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| particleEnabled | Indicates whether to enable the particle effect. - **true**: yes - **false**: no The default value is **false**. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_ConfigInfo_SetShadowEnabled()

```
GamePerformance_ErrorCode HMS_GamePerformance_ConfigInfo_SetShadowEnabled (GamePerformance_ConfigInfo *configInfo, const bool shadowEnabled)
```

**Description**

Sets whether to enable the shadow effect for a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| configInfo | Pointer to a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| shadowEnabled | Indicates whether to enable the shadow effect. - **true**: yes - **false**: no The default value is **false**. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_CpuInfo_GetCpuLoadLevel()

```
GamePerformance_ErrorCode HMS_GamePerformance_CpuInfo_GetCpuLoadLevel (GamePerformance_CpuInfo *cpuInfo, int32_t *cpuLoadLevel)
```

**Description**

Obtains the overall CPU load level from [GamePerformance_CpuInfo](#gameperformance_cpuinfo).

**Since:** 6.0.2(22)

**Parameters:**

| Name | Description |
| --- | --- |
| cpuInfo | Pointer to a [GamePerformance_CpuInfo](#gameperformance_cpuinfo) instance. This parameter cannot be empty. Otherwise, error code 1010300004 will be returned. |
| cpuLoadLevel | Overall CPU load level. The value is an integer ranging from 1 to 10. A larger value indicates a heavier load. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_ERROR** = **1010300004**: incorrect parameter. The parameter cannot be a null pointer. |

#### HMS_GamePerformance_CpuInfo_GetSingleThreadLoadLevel()

```
GamePerformance_ErrorCode HMS_GamePerformance_CpuInfo_GetSingleThreadLoadLevel (GamePerformance_CpuInfo *cpuInfo, int32_t *singleThreadLoadLevel)
```

**Description**

Obtains the overall load level of the heaviest thread in the game from [GamePerformance_CpuInfo](#gameperformance_cpuinfo).

**Since:** 6.0.2(22)

**Parameters:**

| Name | Description |
| --- | --- |
| cpuInfo | Pointer to a [GamePerformance_CpuInfo](#gameperformance_cpuinfo) instance. This parameter cannot be empty. Otherwise, error code 1010300004 will be returned. |
| singleThreadLoadLevel | Overall load level of the heaviest thread in the game. The value is an integer ranging from 1 to 10. A larger value indicates a heavier load. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_ERROR** = **1010300004**: incorrect parameter. The parameter cannot be a null pointer. |

#### HMS_GamePerformance_CreateConfigInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_CreateConfigInfo (GamePerformance_ConfigInfo **configInfo)
```

**Description**

Creates a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance, which will be used in the [HMS_GamePerformance_UpdateConfigInfo](#hms_gameperformance_updateconfiginfo) method.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| configInfo | Level-2 pointer to a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. |

#### HMS_GamePerformance_CreateInitParameters()

```
GamePerformance_ErrorCode HMS_GamePerformance_CreateInitParameters (GamePerformance_InitParameters **initParameters)
```

**Description**

Creates a [GamePerformance_InitParameters](#gameperformance_initparameters) instance, which will be used in the [HMS_GamePerformance_Init](#hms_gameperformance_init) method.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| initParameters | Level-2 pointer to a [GamePerformance_InitParameters](#gameperformance_initparameters) instance. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. |

#### HMS_GamePerformance_CreateNetInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_CreateNetInfo (GamePerformance_NetInfo **netInfo)
```

**Description**

Creates a [GamePerformance_NetInfo](#gameperformance_netinfo) instance, which will be used in the [HMS_GamePerformance_UpdateNetInfo](#hms_gameperformance_updatenetinfo) method.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| netInfo | Level-2 pointer to a [GamePerformance_NetInfo](#gameperformance_netinfo) instance. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. |

#### HMS_GamePerformance_CreatePackageInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_CreatePackageInfo (GamePerformance_PackageInfo **packageInfo)
```

**Description**

Creates a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance, which will be used in the [HMS_GamePerformance_UpdatePackageInfo](#hms_gameperformance_updatepackageinfo) method.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| packageInfo | Level-2 pointer to a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. |

#### HMS_GamePerformance_CreatePlayerInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_CreatePlayerInfo (GamePerformance_PlayerInfo **playerInfo)
```

**Description**

Creates a [GamePerformance_PlayerInfo](#gameperformance_playerinfo) instance, which will be used in the [HMS_GamePerformance_UpdatePlayerInfo](#hms_gameperformance_updateplayerinfo) method.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| playerInfo | Level-2 pointer to a [GamePerformance_PlayerInfo](#gameperformance_playerinfo) instance. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. |

#### HMS_GamePerformance_CreateSceneInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_CreateSceneInfo (GamePerformance_SceneInfo **sceneInfo)
```

**Description**

Creates a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance, which will be used in the [HMS_GamePerformance_UpdateSceneInfo](#hms_gameperformance_updatesceneinfo) method.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Level-2 pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. |

#### HMS_GamePerformance_CreateThermalInfoQueryParameters()

```
GamePerformance_ErrorCode HMS_GamePerformance_CreateThermalInfoQueryParameters (GamePerformance_ThermalInfoQueryParameters **parameters)
```

**Description**

Creates a [GamePerformance_ThermalInfoQueryParameters](#gameperformance_thermalinfoqueryparameters) instance, which will be used in the [HMS_GamePerformance_QueryThermalInfo](#hms_gameperformance_querythermalinfo) method.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| parameters | Level-2 pointer to a [GamePerformance_ThermalInfoQueryParameters](#gameperformance_thermalinfoqueryparameters) instance. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. |

#### HMS_GamePerformance_DestroyConfigInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_DestroyConfigInfo (GamePerformance_ConfigInfo **configInfo)
```

**Description**

Destroys the [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance when it is no longer in use.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| configInfo | Level-2 pointer to a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_DestroyCpuInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_DestroyCpuInfo (GamePerformance_CpuInfo **cpuInfo)
```

**Description**

Destroys the [GamePerformance_CpuInfo](#gameperformance_cpuinfo) instance when it is no longer in use.

**Since:** 6.0.2(22)

**Parameters:**

| Name | Description |
| --- | --- |
| cpuInfo | Level-2 pointer to a [GamePerformance_CpuInfo](#gameperformance_cpuinfo) instance. This parameter cannot be empty. Otherwise, error code 1010300004 will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_ERROR** = **1010300004**: incorrect parameter. The parameter cannot be a null pointer. |

#### HMS_GamePerformance_DestroyDeviceInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_DestroyDeviceInfo (GamePerformance_DeviceInfo **deviceInfo)
```

**Description**

Destroys the [GamePerformance_DeviceInfo](#gameperformance_deviceinfo) instance when it is no longer in use.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| deviceInfo | Level-2 pointer to a [GamePerformance_DeviceInfo](#gameperformance_deviceinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_DestroyGpuInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_DestroyGpuInfo (GamePerformance_GpuInfo **gpuInfo)
```

**Description**

Destroys the [GamePerformance_GpuInfo](#gameperformance_gpuinfo) instance when it is no longer in use.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| gpuInfo | Level-2 pointer to a [GamePerformance_GpuInfo](#gameperformance_gpuinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_DestroyInitParameters()

```
GamePerformance_ErrorCode HMS_GamePerformance_DestroyInitParameters (GamePerformance_InitParameters **initParameters)
```

**Description**

Destroys the [GamePerformance_InitParameters](#gameperformance_initparameters) instance when it is no longer in use.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| initParameters | Level-2 pointer to a [GamePerformance_InitParameters](#gameperformance_initparameters) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_DestroyNetInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_DestroyNetInfo (GamePerformance_NetInfo **netInfo)
```

**Description**

Destroys the [GamePerformance_NetInfo](#gameperformance_netinfo) instance when it is no longer in use.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| netInfo | Level-2 pointer to a [GamePerformance_NetInfo](#gameperformance_netinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_DestroyPackageInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_DestroyPackageInfo (GamePerformance_PackageInfo **packageInfo)
```

**Description**

Destroys the [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance when it is no longer in use.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| packageInfo | Level-2 pointer to a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_DestroyPlayerInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_DestroyPlayerInfo (GamePerformance_PlayerInfo **playerInfo)
```

**Description**

Destroys the [GamePerformance_PlayerInfo](#gameperformance_playerinfo) instance when it is no longer in use.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| playerInfo | Level-2 pointer to a [GamePerformance_PlayerInfo](#gameperformance_playerinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_DestroySceneInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_DestroySceneInfo (GamePerformance_SceneInfo **sceneInfo)
```

**Description**

Destroys the [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance when it is no longer in use.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Level-2 pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_DestroyThermalInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_DestroyThermalInfo (GamePerformance_ThermalInfo **thermalInfo)
```

**Description**

Destroys the [GamePerformance_ThermalInfo](#gameperformance_thermalinfo) instance when it is no longer in use.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| thermalInfo | Level-2 pointer to a [GamePerformance_ThermalInfo](#gameperformance_thermalinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_DestroyThermalInfoQueryParameters()

```
GamePerformance_ErrorCode HMS_GamePerformance_DestroyThermalInfoQueryParameters (GamePerformance_ThermalInfoQueryParameters **parameters)
```

**Description**

Destroys the [GamePerformance_ThermalInfoQueryParameters](#gameperformance_thermalinfoqueryparameters) instance when it is no longer in use.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| parameters | Level-2 pointer to a [GamePerformance_ThermalInfoQueryParameters](#gameperformance_thermalinfoqueryparameters) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_DeviceInfo_GetCpuInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_DeviceInfo_GetCpuInfo (GamePerformance_DeviceInfo *deviceInfo, GamePerformance_CpuInfo **cpuInfo)
```

**Description**

Obtains the CPU performance information [GamePerformance_CpuInfo](#gameperformance_cpuinfo) from the device performance information [GamePerformance_DeviceInfo](#gameperformance_deviceinfo). When the [GamePerformance_CpuInfo](#gameperformance_cpuinfo) instance is no longer used, call [HMS_GamePerformance_DestroyCpuInfo](#hms_gameperformance_destroycpuinfo) to destroy the instance.

**Since:** 6.0.2(22)

**Parameters:**

| Name | Description |
| --- | --- |
| deviceInfo | Pointer to a [GamePerformance_DeviceInfo](#gameperformance_deviceinfo) instance. This parameter cannot be empty. Otherwise, error code 1010300004 will be returned. |
| cpuInfo | Level-2 pointer to a [GamePerformance_CpuInfo](#gameperformance_cpuinfo) instance. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_ERROR** = **1010300004**: incorrect parameter. The parameter cannot be a null pointer. |

#### HMS_GamePerformance_DeviceInfo_GetGpuInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_DeviceInfo_GetGpuInfo (GamePerformance_DeviceInfo *deviceInfo, GamePerformance_GpuInfo **gpuInfo)
```

**Description**

Obtains the GPU performance information [GamePerformance_GpuInfo](#gameperformance_gpuinfo) from the device performance information [GamePerformance_DeviceInfo](#gameperformance_deviceinfo). When the [GamePerformance_GpuInfo](#gameperformance_gpuinfo) instance is no longer used, call [HMS_GamePerformance_DestroyGpuInfo](#hms_gameperformance_destroygpuinfo) to destroy the instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| deviceInfo | Pointer to a [GamePerformance_DeviceInfo](#gameperformance_deviceinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| gpuInfo | Level-2 pointer to a [GamePerformance_GpuInfo](#gameperformance_gpuinfo) instance. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_DeviceInfo_GetThermalInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_DeviceInfo_GetThermalInfo (GamePerformance_DeviceInfo *deviceInfo, GamePerformance_ThermalInfo **thermalInfo)
```

**Description**

Obtains the temperature information [GamePerformance_ThermalInfo](#gameperformance_thermalinfo) from the device performance information [GamePerformance_DeviceInfo](#gameperformance_deviceinfo). When the [GamePerformance_ThermalInfo](#gameperformance_thermalinfo) instance is no longer used, call [HMS_GamePerformance_DestroyThermalInfo](#hms_gameperformance_destroythermalinfo) to destroy the instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| deviceInfo | Pointer to a [GamePerformance_DeviceInfo](#gameperformance_deviceinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| thermalInfo | Level-2 pointer to a [GamePerformance_ThermalInfo](#gameperformance_thermalinfo) instance. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_GpuInfo_GetBandwidthLoadLevel()

```
GamePerformance_ErrorCode HMS_GamePerformance_GpuInfo_GetBandwidthLoadLevel (GamePerformance_GpuInfo *gpuInfo, int32_t *bandwidthLoadLevel)
```

**Description**

Obtains the GPU bandwidth load level from [GamePerformance_GpuInfo](#gameperformance_gpuinfo).

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| gpuInfo | Pointer to a [GamePerformance_GpuInfo](#gameperformance_gpuinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| bandwidthLoadLevel | GPU bandwidth load level. The value is an integer ranging from 1 to 10. A larger value indicates a heavier load. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_GpuInfo_GetCurrentFrequency()

```
GamePerformance_ErrorCode HMS_GamePerformance_GpuInfo_GetCurrentFrequency (GamePerformance_GpuInfo *gpuInfo, int32_t *currentFrequency)
```

**Description**

Obtains the GPU frequency information from [GamePerformance_GpuInfo](#gameperformance_gpuinfo).

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| gpuInfo | Pointer to a [GamePerformance_GpuInfo](#gameperformance_gpuinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| currentFrequency | GPU frequency information, in KHz. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_GpuInfo_GetFragmentLoadLevel()

```
GamePerformance_ErrorCode HMS_GamePerformance_GpuInfo_GetFragmentLoadLevel (GamePerformance_GpuInfo *gpuInfo, int32_t *fragmentLoadLevel)
```

**Description**

Obtains the GPU fragment processing load level from [GamePerformance_GpuInfo](#gameperformance_gpuinfo).

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| gpuInfo | Pointer to a [GamePerformance_GpuInfo](#gameperformance_gpuinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| fragmentLoadLevel | GPU fragment processing load level. The value is an integer ranging from 1 to 10. A larger value indicates a heavier load. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_GpuInfo_GetGpuLoadLevel()

```
GamePerformance_ErrorCode HMS_GamePerformance_GpuInfo_GetGpuLoadLevel (GamePerformance_GpuInfo *gpuInfo, int32_t *gpuLoadLevel)
```

**Description**

Obtains the GPU load information from [GamePerformance_GpuInfo](#gameperformance_gpuinfo).

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| gpuInfo | Pointer to a [GamePerformance_GpuInfo](#gameperformance_gpuinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| gpuLoadLevel | GPU load information. The value is an integer ranging from 1 to 10. A larger value indicates a heavier load. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_GpuInfo_GetTextureLoadLevel()

```
GamePerformance_ErrorCode HMS_GamePerformance_GpuInfo_GetTextureLoadLevel (GamePerformance_GpuInfo *gpuInfo, int32_t *textureLoadLevel)
```

**Description**

Obtains the GPU texture processing load level from [GamePerformance_GpuInfo](#gameperformance_gpuinfo).

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| gpuInfo | Pointer to a [GamePerformance_GpuInfo](#gameperformance_gpuinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| textureLoadLevel | GPU texture processing load level. The value is an integer ranging from 1 to 10. A larger value indicates a heavier load. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_GpuInfo_GetVertexLoadLevel()

```
GamePerformance_ErrorCode HMS_GamePerformance_GpuInfo_GetVertexLoadLevel (GamePerformance_GpuInfo *gpuInfo, int32_t *vertexLoadLevel)
```

**Description**

Obtains the GPU vertex processing load level from [GamePerformance_GpuInfo](#gameperformance_gpuinfo).

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| gpuInfo | Pointer to a [GamePerformance_GpuInfo](#gameperformance_gpuinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| vertexLoadLevel | GPU vertex processing load level. The value is an integer ranging from 1 to 10. A larger value indicates a heavier load. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_Init()

```
GamePerformance_ErrorCode HMS_GamePerformance_Init (GamePerformance_InitParameters *initParameters)
```

**Description**

Initializes the game scene perception module.

Before calling **HMS_GamePerformance_Init**, you must call [HMS_GamePerformance_InitParameters_SetBundleName](#hms_gameperformance_initparameters_setbundlename) and [HMS_GamePerformance_InitParameters_SetAppVersion](#hms_gameperformance_initparameters_setappversion) to set **bundleName** and **appVersion**, respectively.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| initParameters | Pointer to a [GamePerformance_InitParameters](#gameperformance_initparameters) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. **GAME_PERFORMANCE_INTERNAL_ERROR** = **1010300001**: internal system error. **GAME_PERFORMANCE_AUTH_FAILED** = **1010300002**: authentication failure. |

#### HMS_GamePerformance_InitParameters_SetAppVersion()

```
GamePerformance_ErrorCode HMS_GamePerformance_InitParameters_SetAppVersion (GamePerformance_InitParameters *initParameters,const char *appVersion)
```

**Description**

Sets the version number for a [GamePerformance_InitParameters](#gameperformance_initparameters) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| initParameters | Pointer to a [GamePerformance_InitParameters](#gameperformance_initparameters) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| appVersion | Game version number. The value length range is [1, 64]. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_InitParameters_SetBundleName()

```
GamePerformance_ErrorCode HMS_GamePerformance_InitParameters_SetBundleName (GamePerformance_InitParameters *initParameters, const char *bundleName)
```

**Description**

Sets the package name for a [GamePerformance_InitParameters](#gameperformance_initparameters) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| initParameters | Pointer to a [GamePerformance_InitParameters](#gameperformance_initparameters) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| bundleName | Game package name. The value length range is [1, 128]. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_NetInfo_SetDownlinkLatency()

```
GamePerformance_ErrorCode HMS_GamePerformance_NetInfo_SetDownlinkLatency (GamePerformance_NetInfo *netInfo, const int64_t down)
```

**Description**

Sets the downlink network latency for a [GamePerformance_NetInfo](#gameperformance_netinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| netInfo | Pointer to a [GamePerformance_NetInfo](#gameperformance_netinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| down | Downlink network latency, in ms. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_NetInfo_SetNetLoad()

```
GamePerformance_ErrorCode HMS_GamePerformance_NetInfo_SetNetLoad (GamePerformance_NetInfo *netInfo, const GamePerformance_NetLoad netLoad)
```

**Description**

Sets the network load for a [GamePerformance_NetInfo](#gameperformance_netinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| netInfo | Pointer to a [GamePerformance_NetInfo](#gameperformance_netinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| netLoad | Network load [GamePerformance_NetLoad](#gameperformance_netload). |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_NetInfo_SetServerLatency()

```
GamePerformance_ErrorCode HMS_GamePerformance_NetInfo_SetServerLatency (GamePerformance_NetInfo *netInfo, const int64_t server)
```

**Description**

Sets the server network latency for a [GamePerformance_NetInfo](#gameperformance_netinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| netInfo | Pointer to a [GamePerformance_NetInfo](#gameperformance_netinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| server | Server network latency, in ms. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_NetInfo_SetTotalLatency()

```
GamePerformance_ErrorCode HMS_GamePerformance_NetInfo_SetTotalLatency (GamePerformance_NetInfo *netInfo, const int64_t total)
```

**Description**

Sets the total network latency for a [GamePerformance_NetInfo](#gameperformance_netinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| netInfo | Pointer to a [GamePerformance_NetInfo](#gameperformance_netinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| total | Total network latency, in ms. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_NetInfo_SetUplinkLatency()

```
GamePerformance_ErrorCode HMS_GamePerformance_NetInfo_SetUplinkLatency (GamePerformance_NetInfo *netInfo, const int64_t up)
```

**Description**

Sets the uplink network latency for a [GamePerformance_NetInfo](#gameperformance_netinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| netInfo | Pointer to a [GamePerformance_NetInfo](#gameperformance_netinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| up | Uplink network latency, in ms. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_PackageInfo_SetAppVersion()

```
GamePerformance_ErrorCode HMS_GamePerformance_PackageInfo_SetAppVersion (GamePerformance_PackageInfo *packageInfo, const char *appVersion)
```

**Description**

Sets the game version number for a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| packageInfo | Pointer to a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| appVersion | Game version number. The value length range is [1, 64]. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_PackageInfo_SetBundleName()

```
GamePerformance_ErrorCode HMS_GamePerformance_PackageInfo_SetBundleName (GamePerformance_PackageInfo *packageInfo, const char *bundleName)
```

**Description**

Sets the package name for a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| packageInfo | Pointer to a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| bundleName | Game package name. The value length range is [1, 128]. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_PackageInfo_SetEngineType()

```
GamePerformance_ErrorCode HMS_GamePerformance_PackageInfo_SetEngineType (GamePerformance_PackageInfo *packageInfo, const GamePerformance_EngineType engineType)
```

**Description**

Sets the engine type for a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| packageInfo | Pointer to a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| engineType | Engine type [GamePerformance_EngineType](#gameperformance_enginetype). |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_PackageInfo_SetEngineVersion()

```
GamePerformance_ErrorCode HMS_GamePerformance_PackageInfo_SetEngineVersion (GamePerformance_PackageInfo *packageInfo, const char *engineVersion)
```

**Description**

Sets the engine version for a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| packageInfo | Pointer to a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| engineVersion | Game engine version number. The value length range is [0, 64]. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_PackageInfo_SetGameType()

```
GamePerformance_ErrorCode HMS_GamePerformance_PackageInfo_SetGameType (GamePerformance_PackageInfo *packageInfo, const GamePerformance_GameType gameType)
```

**Description**

Sets the game type for a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| packageInfo | Pointer to a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| gameType | Game type [GamePerformance_GameType](#gameperformance_gametype). |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_PackageInfo_SetVulkanSupported()

```
GamePerformance_ErrorCode HMS_GamePerformance_PackageInfo_SetVulkanSupported (GamePerformance_PackageInfo *packageInfo, const bool vulkanSupported)
```

**Description**

Sets whether Vulkan is supported for a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| packageInfo | Pointer to a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| vulkanSupported | Indicates whether Vulkan is supported. - **true**: yes - **false**: no The default value is **false**. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_PlayerInfo_SetGamePlayerId()

```
GamePerformance_ErrorCode HMS_GamePerformance_PlayerInfo_SetGamePlayerId (GamePerformance_PlayerInfo *playerInfo, const char *gamePlayerId)
```

**Description**

Sets the player ID for a [GamePerformance_PlayerInfo](#gameperformance_playerinfo) instance.

**gamePlayerId** set by [HMS_GamePerformance_PlayerInfo_SetGamePlayerId](#hms_gameperformance_playerinfo_setgameplayerid), **teamPlayerId** set by [HMS_GamePerformance_PlayerInfo_SetTeamPlayerId](#hms_gameperformance_playerinfo_setteamplayerid), and **thirdOpenId** set by [HMS_GamePerformance_PlayerInfo_SetThirdOpenId](#hms_gameperformance_playerinfo_setthirdopenid) cannot be all empty.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| playerInfo | Pointer to a [GamePerformance_PlayerInfo](#gameperformance_playerinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| gamePlayerId | Game player ID. The value length range is [0, 256]. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_PlayerInfo_SetTeamPlayerId()

```
GamePerformance_ErrorCode HMS_GamePerformance_PlayerInfo_SetTeamPlayerId (GamePerformance_PlayerInfo *playerInfo, const char *teamPlayerId)
```

**Description**

Sets the team player ID for a [GamePerformance_PlayerInfo](#gameperformance_playerinfo) instance.

**gamePlayerId** set by [HMS_GamePerformance_PlayerInfo_SetGamePlayerId](#hms_gameperformance_playerinfo_setgameplayerid), **teamPlayerId** set by [HMS_GamePerformance_PlayerInfo_SetTeamPlayerId](#hms_gameperformance_playerinfo_setteamplayerid), and **thirdOpenId** set by [HMS_GamePerformance_PlayerInfo_SetThirdOpenId](#hms_gameperformance_playerinfo_setthirdopenid) cannot be all empty.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| playerInfo | Pointer to a [GamePerformance_PlayerInfo](#gameperformance_playerinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| teamPlayerId | Team player ID. The value length range is [0, 256]. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_PlayerInfo_SetThirdOpenId()

```
GamePerformance_ErrorCode HMS_GamePerformance_PlayerInfo_SetThirdOpenId (GamePerformance_PlayerInfo *playerInfo, const char *thirdOpenId)
```

**Description**

Sets the official game account for a [GamePerformance_PlayerInfo](#gameperformance_playerinfo) instance.

**gamePlayerId** set by [HMS_GamePerformance_PlayerInfo_SetGamePlayerId](#hms_gameperformance_playerinfo_setgameplayerid), **teamPlayerId** set by [HMS_GamePerformance_PlayerInfo_SetTeamPlayerId](#hms_gameperformance_playerinfo_setteamplayerid), and **thirdOpenId** set by [HMS_GamePerformance_PlayerInfo_SetThirdOpenId](#hms_gameperformance_playerinfo_setthirdopenid) cannot be all empty.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| playerInfo | Pointer to a [GamePerformance_PlayerInfo](#gameperformance_playerinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| thirdOpenId | Official game account. The value length range is [0, 128]. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_QueryCpuInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_QueryCpuInfo (GamePerformance_CpuInfo **cpuInfo)
```

**Description**

Queries CPU performance information. When the [GamePerformance_CpuInfo](#gameperformance_cpuinfo) instance is no longer used, call [HMS_GamePerformance_DestroyCpuInfo](#hms_gameperformance_destroycpuinfo) to destroy the instance.

**Since:** 6.0.2(22)

**Parameters:**

| Name | Description |
| --- | --- |
| cpuInfo | Level-2 pointer to a [GamePerformance_CpuInfo](#gameperformance_cpuinfo) instance. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_INTERNAL_ERROR** = **1010300001**: internal system error. [Submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/add/101704353566310877?level2=101704353626565886&level3=101704354579010004&keyWord=Game Service Kit) **GAME_PERFORMANCE_INVALID_REQUEST** = **1010300003**: invalid request. Call the [HMS_GamePerformance_Init](#hms_gameperformance_init) API first. **GAME_PERFORMANCE_PARAM_ERROR** = **1010300004**: incorrect parameter. The parameter cannot be a null pointer. |

#### HMS_GamePerformance_QueryGpuInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_QueryGpuInfo (GamePerformance_GpuInfo **gpuInfo)
```

**Description**

Queries GPU performance information. When the [GamePerformance_GpuInfo](#gameperformance_gpuinfo) instance is no longer used, call [HMS_GamePerformance_DestroyGpuInfo](#hms_gameperformance_destroygpuinfo) to destroy the instance.

Mali series GPUs do not support GPU performance information collection.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| gpuInfo | Level-2 pointer to a [GamePerformance_GpuInfo](#gameperformance_gpuinfo) instance. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. **GAME_PERFORMANCE_INTERNAL_ERROR** = **1010300001**: internal system error. **GAME_PERFORMANCE_INVALID_REQUEST** = **1010300003**: invalid request. |

#### HMS_GamePerformance_QueryThermalInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_QueryThermalInfo (GamePerformance_ThermalInfoQueryParameters *parameters, GamePerformance_ThermalInfo **thermalInfo)
```

**Description**

Queries temperature information. When the [GamePerformance_ThermalInfo](#gameperformance_thermalinfo) instance is no longer used, call [HMS_GamePerformance_DestroyThermalInfo](#hms_gameperformance_destroythermalinfo) to destroy the instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| parameters | Pointer to a [GamePerformance_ThermalInfoQueryParameters](#gameperformance_thermalinfoqueryparameters) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| thermalInfo | Level-2 pointer to a [GamePerformance_ThermalInfo](#gameperformance_thermalinfo) instance. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. **GAME_PERFORMANCE_INTERNAL_ERROR** = **1010300001**: internal system error. **GAME_PERFORMANCE_INVALID_REQUEST** = **1010300003**: invalid request. |

#### HMS_GamePerformance_RegisterThermalLevelChangedCallback()

```
GamePerformance_ErrorCode HMS_GamePerformance_RegisterThermalLevelChangedCallback (GamePerformance_DeviceInfoType *types[], size_t size, GamePerformance_ThermalLevelChangedCallback callback, void *userData)
```

**Description**

Subscribes to temperature change events by registering the temperature change callback. When the trigger point is reached, this callback will be called.

This callback will be triggered once when the temperature level changes to a level below 3, and will be triggered every 10 seconds when the temperature level changes to level 3 or higher.

Mali series GPUs do not support GPU performance information collection.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| types[] | Device performance information type [GamePerformance_DeviceInfoType](#gameperformance_deviceinfotype) for registration callbacks. |
| size | Length of the **types** array. |
| callback | Callback function [GamePerformance_ThermalLevelChangedCallback](#gameperformance_thermallevelchangedcallback). |
| userData | User-specified data. The value is defined by a user and then passed through a callback. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. **GAME_PERFORMANCE_INTERNAL_ERROR** = **1010300001**: internal system error. **GAME_PERFORMANCE_INVALID_REQUEST** = **1010300003**: invalid request. |

#### HMS_GamePerformance_SceneInfo_SetChannelCount()

```
GamePerformance_ErrorCode HMS_GamePerformance_SceneInfo_SetChannelCount (GamePerformance_SceneInfo *sceneInfo, const int64_t channelCount)
```

**Description**

Sets the number of channels rendered per frame for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| channelCount | Number of channels rendered per frame. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_SceneInfo_SetCurrentFrameRate()

```
GamePerformance_ErrorCode HMS_GamePerformance_SceneInfo_SetCurrentFrameRate (GamePerformance_SceneInfo *sceneInfo, const int64_t currentFrameRate)
```

**Description**

Sets the current frame rate of a scene for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| currentFrameRate | Current frame rate of the scene, in fps. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_SceneInfo_SetDescription()

```
GamePerformance_ErrorCode HMS_GamePerformance_SceneInfo_SetDescription (GamePerformance_SceneInfo *sceneInfo, const char *description)
```

**Description**

Sets the scene description for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| description | Custom game scene description. The value length range is [0, 128]. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_SceneInfo_SetDrawCallCount()

```
GamePerformance_ErrorCode HMS_GamePerformance_SceneInfo_SetDrawCallCount (GamePerformance_SceneInfo *sceneInfo, const int64_t drawCallCount)
```

**Description**

Sets the average number of draw calls per frame for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| drawCallCount | Average number of draw calls per frame. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_SceneInfo_SetImportanceLevel()

```
GamePerformance_ErrorCode HMS_GamePerformance_SceneInfo_SetImportanceLevel (GamePerformance_SceneInfo *sceneInfo, const GamePerformance_SceneImportanceLevel importanceLevel)
```

**Description**

Sets the scene importance level for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| importanceLevel | Scene importance level [GamePerformance_SceneImportanceLevel](#gameperformance_sceneimportancelevel). |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_SceneInfo_SetKeyThread()

```
GamePerformance_ErrorCode HMS_GamePerformance_SceneInfo_SetKeyThread (GamePerformance_SceneInfo *sceneInfo, const char *keyThread)
```

**Description**

Sets the key thread for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| keyThread | Key thread of a scene. - **render**: render thread - **logic**: logic thread - **net**: network thread The value is in render\|xxx\|logic\|xxx format. The value length range is [0, 32]. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_SceneInfo_SetMaxFrameRate()

```
GamePerformance_ErrorCode HMS_GamePerformance_SceneInfo_SetMaxFrameRate (GamePerformance_SceneInfo *sceneInfo, const int64_t maxFrameRate)
```

**Description**

Sets the maximum frame rate of a scene for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| maxFrameRate | Maximum frame rate of the scene, in fps. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_SceneInfo_SetMeshCount()

```
GamePerformance_ErrorCode HMS_GamePerformance_SceneInfo_SetMeshCount (GamePerformance_SceneInfo *sceneInfo, const int64_t meshCount)
```

**Description**

Sets the average number of meshes per frame for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| meshCount | Average number of meshes per frame. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_SceneInfo_SetParticipantCount()

```
GamePerformance_ErrorCode HMS_GamePerformance_SceneInfo_SetParticipantCount (GamePerformance_SceneInfo *sceneInfo, const int64_t participantCount)
```

**Description**

Sets the number of players on the same screen in a scene for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| participantCount | Number of players on the same screen in a scene. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_SceneInfo_SetRecommendedCpuLevel()

```
GamePerformance_ErrorCode HMS_GamePerformance_SceneInfo_SetRecommendedCpuLevel (GamePerformance_SceneInfo *sceneInfo, const GamePerformance_CpuLevel recommendedCpuLevel)
```

**Description**

Sets the recommended CPU level for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| recommendedCpuLevel | Recommended CPU level [GamePerformance_CpuLevel](#gameperformance_cpulevel). |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_SceneInfo_SetRecommendedDdrLevel()

```
GamePerformance_ErrorCode HMS_GamePerformance_SceneInfo_SetRecommendedDdrLevel (GamePerformance_SceneInfo *sceneInfo, const GamePerformance_DdrLevel recommendedDdrLevel)
```

**Description**

Sets the recommended DDR level for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| recommendedDdrLevel | Recommended DDR level [GamePerformance_DdrLevel](#gameperformance_ddrlevel). |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_SceneInfo_SetRecommendedGpuLevel()

```
GamePerformance_ErrorCode HMS_GamePerformance_SceneInfo_SetRecommendedGpuLevel (GamePerformance_SceneInfo *sceneInfo, const GamePerformance_GpuLevel recommendedGpuLevel)
```

**Description**

Sets the recommended GPU level for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| recommendedGpuLevel | Recommended GPU level [GamePerformance_GpuLevel](#gameperformance_gpulevel). |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_SceneInfo_SetSceneFrequency()

```
GamePerformance_ErrorCode HMS_GamePerformance_SceneInfo_SetSceneFrequency (GamePerformance_SceneInfo *sceneInfo, const int64_t sceneFrequency)
```

**Description**

Sets the number of times a scene occurs in a round of a game for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| sceneFrequency | Number of times a scene occurs in a round of a game. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_SceneInfo_SetSceneID()

```
GamePerformance_ErrorCode HMS_GamePerformance_SceneInfo_SetSceneID (GamePerformance_SceneInfo *sceneInfo, const int64_t sceneID)
```

**Description**

Sets the scene ID for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| sceneID | Scene ID. **0**: scene switchback, indicating the end of the current scene **1**: game startup **2**: in-game update **3**: sign-in **4**: home screen **5**: game loading (performed by the player) **6**: game loading (waiting for others after the user has finished loading) **7**: gaming **8**: onlooker mode |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_SceneInfo_SetSceneTime()

```
GamePerformance_ErrorCode HMS_GamePerformance_SceneInfo_SetSceneTime (GamePerformance_SceneInfo *sceneInfo, const int64_t sceneTime)
```

**Description**

Sets the scene duration for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| sceneTime | Duration of a scene, in ms. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_SceneInfo_SetShaderCount()

```
GamePerformance_ErrorCode HMS_GamePerformance_SceneInfo_SetShaderCount (GamePerformance_SceneInfo *sceneInfo, const int64_t shaderCount)
```

**Description**

Sets the average number of shaders per frame for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| shaderCount | Average number of shaders per frame. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_SceneInfo_SetSubDescription()

```
GamePerformance_ErrorCode HMS_GamePerformance_SceneInfo_SetSubDescription (GamePerformance_SceneInfo *sceneInfo, const char *subDescription)
```

**Description**

Sets the sub-scene description for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| subDescription | Custom sub-scene description. The value length range is [0, 128]. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_SceneInfo_SetSubSceneID()

```
GamePerformance_ErrorCode HMS_GamePerformance_SceneInfo_SetSubSceneID (GamePerformance_SceneInfo *sceneInfo, const char *subSceneID)
```

**Description**

Sets the sub-scene ID for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| subSceneID | Game sub-scene ID. The value length range is [0, 128]. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_SceneInfo_SetTextureCount()

```
GamePerformance_ErrorCode HMS_GamePerformance_SceneInfo_SetTextureCount (GamePerformance_SceneInfo *sceneInfo, const int64_t textureCount)
```

**Description**

Sets the average number of textures per frame for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| textureCount | Average number of textures per frame. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_SceneInfo_SetTriangleCount()

```
GamePerformance_ErrorCode HMS_GamePerformance_SceneInfo_SetTriangleCount (GamePerformance_SceneInfo *sceneInfo, const int64_t triangleCount)
```

**Description**

Sets the average number of model triangles per frame for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| triangleCount | Average number of model triangles per frame. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_SceneInfo_SetVertexCount()

```
GamePerformance_ErrorCode HMS_GamePerformance_SceneInfo_SetVertexCount (GamePerformance_SceneInfo *sceneInfo, const int64_t vertexCount)
```

**Description**

Sets the average number of model vertices per frame for a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| vertexCount | Average number of model vertices per frame. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_ThermalInfo_GetNowNormalizedCurrent()

```
GamePerformance_ErrorCode HMS_GamePerformance_ThermalInfo_GetNowNormalizedCurrent (GamePerformance_ThermalInfo *thermalInfo, int32_t *nowCurrent)
```

**Description**

Obtains the current operating current from [GamePerformance_ThermalInfo](#gameperformance_thermalinfo).

**Since:** 6.0.2(22)

**Device behavior differences:** This API is supported on phones, but returns no value on other devices.

**Parameters:**

| Name | Description |
| --- | --- |
| thermalInfo | Pointer to a [GamePerformance_ThermalInfo](#gameperformance_thermalinfo) instance. This parameter cannot be empty. Otherwise, error code 1010300004 will be returned. |
| nowCurrent | Current operating current, in mA. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_ERROR** = **1010300004**: incorrect parameter. The parameter cannot be a null pointer. |

#### HMS_GamePerformance_ThermalInfo_GetRecommendMaxNormalizedCurrent()

```
GamePerformance_ErrorCode HMS_GamePerformance_ThermalInfo_GetRecommendMaxNormalizedCurrent (GamePerformance_ThermalInfo *thermalInfo, int32_t *recommendMaxCurrent)
```

**Description**

Obtains the recommended maximum operating current from [GamePerformance_ThermalInfo](#gameperformance_thermalinfo).

**Since:** 6.0.2(22)

**Device behavior differences:** This API is supported on phones, but returns no value on other devices.

**Parameters:**

| Name | Description |
| --- | --- |
| thermalInfo | Pointer to a [GamePerformance_ThermalInfo](#gameperformance_thermalinfo) instance. This parameter cannot be empty. Otherwise, error code 1010300004 will be returned. |
| recommendMaxCurrent | Recommended maximum operating current, in mA. If the current operating current is higher than this value, the device will immediately heat up. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_ERROR** = **1010300004**: incorrect parameter. The parameter cannot be a null pointer. |

#### HMS_GamePerformance_ThermalInfo_GetRecommendNormalizedCurrent()

```
GamePerformance_ErrorCode HMS_GamePerformance_ThermalInfo_GetRecommendNormalizedCurrent (GamePerformance_ThermalInfo *thermalInfo, int32_t *recommendCurrent)
```

**Description**

Obtains the recommended operating current from [GamePerformance_ThermalInfo](#gameperformance_thermalinfo).

**Since:** 6.0.2(22)

**Device behavior differences:** This API is supported on phones, but returns no value on other devices.

**Parameters:**

| Name | Description |
| --- | --- |
| thermalInfo | Pointer to a [GamePerformance_ThermalInfo](#gameperformance_thermalinfo) instance. This parameter cannot be empty. Otherwise, error code 1010300004 will be returned. |
| recommendCurrent | Recommended operating current, in mA. If the current operating current is higher than the recommended value, the temperature trend **thermalTrend** will be greater than 0, indicating a risk of device overheating. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_ERROR** = **1010300004**: incorrect parameter. The parameter cannot be a null pointer. |

#### HMS_GamePerformance_ThermalInfo_GetThermalLevel()

```
GamePerformance_ErrorCode HMS_GamePerformance_ThermalInfo_GetThermalLevel (GamePerformance_ThermalInfo *thermalInfo, int32_t *thermalLevel)
```

**Description**

Obtains the temperature level from [GamePerformance_ThermalInfo](#gameperformance_thermalinfo).

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| thermalInfo | Pointer to a [GamePerformance_ThermalInfo](#gameperformance_thermalinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| thermalLevel | Temperature level, that is, the temperature control level. The suggestions for different levels are as follows: **1**: No action is required. **2**: You are advised to lower the specifications for services that are not perceivable to users, such as slowing down background updates or deferring execution. **3**: You are advised to suspend services that are not perceivable to users and lower the specifications for the game's non-core services, such as slowing down foreground updates. **4**: You are advised to lower the game effects, resolution, and image quality. **5**: You are advised to lower the specifications in all scenes, and further lower the resolution and image quality. **6**: You are advised to lower the game specifications to the minimum level. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_ThermalInfo_GetThermalMargin()

```
GamePerformance_ErrorCode HMS_GamePerformance_ThermalInfo_GetThermalMargin (GamePerformance_ThermalInfo *thermalInfo, int32_t *thermalMargin)
```

**Description**

Obtains the temperature time margin from the temperature information [GamePerformance_ThermalInfo](#gameperformance_thermalinfo).

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| thermalInfo | Pointer to a [GamePerformance_ThermalInfo](#gameperformance_thermalinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| thermalMargin | Time margin, that is, the time needed for the temperature to reach the specified level. A negative value indicates that the time margin cannot be predicted. Unit: second. **NOTE** - If the value exceeds **60**, the reliability decreases. - **0**: The queried temperature control level is reached. - **-1**: The queried level cannot be reached. - **-2**: The queried level is lower than the current level. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_ThermalInfo_GetThermalTrend()

```
GamePerformance_ErrorCode HMS_GamePerformance_ThermalInfo_GetThermalTrend (GamePerformance_ThermalInfo *thermalInfo, int32_t *thermalTrend)
```

**Description**

Obtains the temperature trend from the temperature information [GamePerformance_ThermalInfo](#gameperformance_thermalinfo).

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| thermalInfo | Pointer to a [GamePerformance_ThermalInfo](#gameperformance_thermalinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| thermalTrend | Temperature trend. The value range is [–100, 100]. A negative value indicates a decrease in temperature, and a larger absolute value indicates a faster rate of temperature change. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_ThermalInfoQueryParameters_SetNeedsPrediction()

```
GamePerformance_ErrorCode HMS_GamePerformance_ThermalInfoQueryParameters_SetNeedsPrediction (GamePerformance_ThermalInfoQueryParameters *parameters, const bool needsPrediction)
```

**Description**

Sets whether to predict the temperature trend for a [GamePerformance_ThermalInfoQueryParameters](#gameperformance_thermalinfoqueryparameters) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| parameters | Pointer to a [GamePerformance_ThermalInfoQueryParameters](#gameperformance_thermalinfoqueryparameters) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| needsPrediction | Indicates whether predicting temperature trend is required. If predicting temperature trend is required, the temperature time margin and temperature trend will be returned. - **true**: yes - **false**: no The default value is **false**. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_ThermalInfoQueryParameters_SetTargetThermalLevel()

```
GamePerformance_ErrorCode HMS_GamePerformance_ThermalInfoQueryParameters_SetTargetThermalLevel (GamePerformance_ThermalInfoQueryParameters *parameters, const int32_t targetThermalLevel)
```

**Description**

Sets the target temperature level for predicting the temperature trend for a [GamePerformance_ThermalInfoQueryParameters](#gameperformance_thermalinfoqueryparameters) instance.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| parameters | Pointer to a [GamePerformance_ThermalInfoQueryParameters](#gameperformance_thermalinfoqueryparameters) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |
| targetThermalLevel | Target temperature level for predicting the temperature trend. If **needsPrediction** is set to **true**, that is, temperature trend prediction is required, the temperature time margin and temperature trend are calculated based on the target temperature level. For details about the value, please refer to [Temperature Level](#hms_gameperformance_thermalinfo_getthermallevel). |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. |

#### HMS_GamePerformance_UnregisterAllThermalLevelChangedCallbacks()

```
GamePerformance_ErrorCode HMS_GamePerformance_UnregisterAllThermalLevelChangedCallbacks (void)
```

**Description**

Deregisters all the temperature change callbacks.

**Since:** 5.0.2(14)

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_INTERNAL_ERROR** = **1010300001**: internal system error. **GAME_PERFORMANCE_INVALID_REQUEST** = **1010300003**: invalid request. |

#### HMS_GamePerformance_UnregisterThermalLevelChangedCallback()

```
GamePerformance_ErrorCode HMS_GamePerformance_UnregisterThermalLevelChangedCallback (GamePerformance_ThermalLevelChangedCallback callback)
```

**Description**

Deregisters specified callbacks for temperature changes.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| callback | Callback function [GamePerformance_ThermalLevelChangedCallback](#gameperformance_thermallevelchangedcallback). |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. **GAME_PERFORMANCE_INTERNAL_ERROR** = **1010300001**: internal system error. **GAME_PERFORMANCE_INVALID_REQUEST** = **1010300003**: invalid request. |

#### HMS_GamePerformance_UpdateConfigInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_UpdateConfigInfo (GamePerformance_ConfigInfo *configInfo)
```

**Description**

Updates game configuration.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| configInfo | Pointer to a [GamePerformance_ConfigInfo](#gameperformance_configinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. **GAME_PERFORMANCE_INTERNAL_ERROR** = **1010300001**: internal system error. **GAME_PERFORMANCE_INVALID_REQUEST** = **1010300003**: invalid request. |

#### HMS_GamePerformance_UpdateNetInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_UpdateNetInfo (GamePerformance_NetInfo *netInfo)
```

**Description**

Updates game network information.

Before calling **HMS_GamePerformance_UpdateNetInfo**, you must call [HMS_GamePerformance_NetInfo_SetTotalLatency](#hms_gameperformance_netinfo_settotallatency) to set **totalLatency**.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| netInfo | Pointer to a [GamePerformance_NetInfo](#gameperformance_netinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. **GAME_PERFORMANCE_INTERNAL_ERROR** = **1010300001**: internal system error. **GAME_PERFORMANCE_INVALID_REQUEST** = **1010300003**: invalid request. |

#### HMS_GamePerformance_UpdatePackageInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_UpdatePackageInfo (GamePerformance_PackageInfo *packageInfo)
```

**Description**

Updates game package information.

Before calling **HMS_GamePerformance_UpdatePackageInfo**, you must call [HMS_GamePerformance_InitParameters_SetBundleName](#hms_gameperformance_initparameters_setbundlename) and [HMS_GamePerformance_InitParameters_SetAppVersion](#hms_gameperformance_initparameters_setappversion) to set **bundleName** and **appVersion**, respectively.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| packageInfo | Pointer to a [GamePerformance_PackageInfo](#gameperformance_packageinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. **GAME_PERFORMANCE_INTERNAL_ERROR** = **1010300001**: internal system error. **GAME_PERFORMANCE_INVALID_REQUEST** = **1010300003**: invalid request. |

#### HMS_GamePerformance_UpdatePlayerInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_UpdatePlayerInfo (GamePerformance_PlayerInfo *playerInfo)
```

**Description**

Updates game player information.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| playerInfo | Pointer to a [GamePerformance_PlayerInfo](#gameperformance_playerinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. **GAME_PERFORMANCE_INTERNAL_ERROR** = **1010300001**: internal system error. **GAME_PERFORMANCE_INVALID_REQUEST** = **1010300003**: invalid request. |

#### HMS_GamePerformance_UpdateSceneInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_UpdateSceneInfo (GamePerformance_SceneInfo *sceneInfo)
```

**Description**

Updates game scene information.

Before calling **HMS_GamePerformance_UpdateSceneInfo**, you must call [HMS_GamePerformance_SceneInfo_SetSceneID](#hms_gameperformance_sceneinfo_setsceneid) and [HMS_GamePerformance_SceneInfo_SetImportanceLevel](#hms_gameperformance_sceneinfo_setimportancelevel) to set **sceneID** and **importanceLevel**, respectively.

**Since:** 5.0.2(14)

**Parameters:**

| Name | Description |
| --- | --- |
| sceneInfo | Pointer to a [GamePerformance_SceneInfo](#gameperformance_sceneinfo) instance. This parameter cannot be empty. Otherwise, error code 401 will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_INVALID** = **401**: invalid parameter. **GAME_PERFORMANCE_INTERNAL_ERROR** = **1010300001**: internal system error. **GAME_PERFORMANCE_INVALID_REQUEST** = **1010300003**: invalid request. |

#### HMS_GamePerformance_CreateTouchArea()

```
GamePerformance_ErrorCode HMS_GamePerformance_CreateTouchArea (GamePerformance_TouchArea **touchArea)
```

**Description**

Creates a [GamePerformance_TouchArea](#gameperformance_toucharea) instance, which will be used in the [HMS_GamePerformance_TouchInfo_AddTouchArea](#hms_gameperformance_touchinfo_addtoucharea) method.

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| touchArea | Double pointer to a [GamePerformance_TouchArea](#gameperformance_toucharea) instance. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_INTERNAL_ERROR** = **1010300001**: internal system error. |

#### HMS_GamePerformance_DestroyTouchArea()

```
GamePerformance_ErrorCode HMS_GamePerformance_DestroyTouchArea (GamePerformance_TouchArea **touchArea)
```

**Description**

Destroys the [GamePerformance_TouchArea](#gameperformance_toucharea) instance when it is no longer in use.

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| touchArea | Double pointer to a [GamePerformance_TouchArea](#gameperformance_toucharea) instance. This parameter cannot be empty. Otherwise, error code 1010300004 will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_ERROR** = **1010300004**: incorrect parameter. |

#### HMS_GamePerformance_TouchArea_SetAreaShape()

```
GamePerformance_ErrorCode HMS_GamePerformance_TouchArea_SetAreaShape (GamePerformance_TouchArea *touchArea, const GamePerformance_TouchAreaShape areaShape)
```

**Description**

Sets the shape of the touch control area for a [GamePerformance_TouchArea](#gameperformance_toucharea) instance.

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| touchArea | Pointer to a [GamePerformance_TouchArea](#gameperformance_toucharea) instance. This parameter cannot be empty. Otherwise, error code 1010300004 will be returned. |
| areaShape | Area shape [GamePerformance_TouchAreaShape](#gameperformance_touchareashape). |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_ERROR** = **1010300004**: incorrect parameter. |

#### HMS_GamePerformance_TouchArea_SetCoordinateType()

```
GamePerformance_ErrorCode HMS_GamePerformance_TouchArea_SetCoordinateType (GamePerformance_TouchArea *touchArea, const GamePerformance_TouchAreaCoordinateType coordinateType)
```

**Description**

Sets the coordinate type of the touch control area for a [GamePerformance_TouchArea](#gameperformance_toucharea) instance.

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| touchArea | Pointer to a [GamePerformance_TouchArea](#gameperformance_toucharea) instance. This parameter cannot be empty. Otherwise, error code 1010300004 will be returned. |
| coordinateType | Coordinate type [GamePerformance_TouchAreaCoordinateType](#gameperformance_touchareacoordinatetype). |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_ERROR** = **1010300004**: incorrect parameter. |

#### HMS_GamePerformance_TouchArea_SetBoundary()

```
GamePerformance_ErrorCode HMS_GamePerformance_TouchArea_SetBoundary (GamePerformance_TouchArea *touchArea, double xMin, double xMax, double yMin, double yMax)
```

**Description**

Sets the boundary for a [GamePerformance_TouchArea](#gameperformance_toucharea) instance.

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| touchArea | Pointer to a [GamePerformance_TouchArea](#gameperformance_toucharea) instance. This parameter cannot be empty. Otherwise, error code 1010300004 will be returned. |
| xMin | Coordinate of the left edge of the bounding box. The value must be strictly smaller than that of **xMax**. The value range is [0.0, 1.0]. |
| xMax | Coordinate of the right edge of the bounding box. The value must be strictly greater than that of **xMin**. The value range is [0.0, 1.0]. |
| yMin | Coordinate of the upper edge of the bounding box. The value must be strictly smaller than that of **yMax**. The value range is [0.0, 1.0]. |
| yMax | Coordinate of the lower edge of the bounding box. The value must be strictly greater than that of **yMin**. The value range is [0.0, 1.0]. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_ERROR** = **1010300004**: incorrect parameter. |

#### HMS_GamePerformance_CreateTouchInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_CreateTouchInfo (GamePerformance_TouchInfo **touchInfo)
```

**Description**

Creates a [GamePerformance_TouchInfo](#gameperformance_touchinfo) instance, which will be used in the [HMS_GamePerformance_UpdateTouchInfo](#hms_gameperformance_updatetouchinfo) method.

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| touchInfo | Double pointer to a [GamePerformance_TouchInfo](#gameperformance_touchinfo) instance. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_INTERNAL_ERROR** = **1010300001**: internal system error. |

#### HMS_GamePerformance_DestroyTouchInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_DestroyTouchInfo (GamePerformance_TouchInfo **touchInfo)
```

**Description**

Destroys the [GamePerformance_TouchInfo](#gameperformance_touchinfo) instance when it is no longer in use.

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| touchInfo | Double pointer to a [GamePerformance_TouchInfo](#gameperformance_touchinfo) instance. This parameter cannot be empty. Otherwise, error code 1010300004 will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_ERROR** = **1010300004**: incorrect parameter. |

#### HMS_GamePerformance_TouchInfo_AddTouchArea()

```
GamePerformance_ErrorCode HMS_GamePerformance_TouchInfo_AddTouchArea (GamePerformance_TouchInfo *touchInfo, GamePerformance_TouchArea *touchArea)
```

**Description**

Adds a touch control area to [GamePerformance_TouchInfo](#gameperformance_touchinfo).

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| touchInfo | Pointer to a [GamePerformance_TouchInfo](#gameperformance_touchinfo) instance. This parameter cannot be empty. Otherwise, error code 1010300004 will be returned. |
| touchArea | Touch control area [GamePerformance_TouchArea](#gameperformance_toucharea). |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_PARAM_ERROR** = **1010300004**: incorrect parameter. |

#### HMS_GamePerformance_UpdateTouchInfo()

```
GamePerformance_ErrorCode HMS_GamePerformance_UpdateTouchInfo (GamePerformance_TouchInfo *touchInfo)
```

**Description**

Updates game touch control information.

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| touchInfo | Pointer to a [GamePerformance_TouchInfo](#gameperformance_touchinfo) instance. This parameter cannot be empty. Otherwise, error code 1010300004 will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| [GamePerformance_ErrorCode](#gameperformance_errorcode) | **GAME_PERFORMANCE_SUCCESS** = **0**: success. **GAME_PERFORMANCE_INTERNAL_ERROR** = **1010300001**: internal system error. **GAME_PERFORMANCE_INVALID_REQUEST** = **1010300003**: invalid request. **GAME_PERFORMANCE_PARAM_ERROR** = **1010300004**: incorrect parameter. |
