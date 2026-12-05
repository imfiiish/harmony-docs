---
title: "Configuring Adaptive Game Load Management (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-gameperformance-load-adaptation-c
fileName: gameservice-gameperformance-load-adaptation-c
lang: en
section: "Guides and API references > Guides > Application Services > Game Service Kit > (Optional) Game Scene Perception > Development Procedure (C/C++)"
updated: "2026-12-02 11:49:25"
---
# Configuring Adaptive Game Load Management (C/C++)

Starting from version 5.0.0(12), the game scene perception service supports adaptive game load management.

- Based on granular game scene information, configuration information, and network information provided by the game, together with information about the current workload, the service applies different strategies to optimize system resource scheduling.
- The service obtains system status information from the game device, including temperature trend data and GPU performance information, and provides this information for the game app. The game app can then adjust its settings based on the current device status to optimize the gaming experience when system resources are limited.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/RYRYFXufQ3SGAmblsYBRNQ/en-us_image_0000002828670203.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD28E261BE42111D28CB023C7153C48D1008237C141F5F45831B3D32B45311DB)

1. The game calls the [HMS_GamePerformance_Init()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_init) API to initialize the game scene perception module after being launched.
2. After the initialization is successful, the game calls the [HMS_GamePerformance_RegisterThermalLevelChangedCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_registerthermallevelchangedcallback) API to register a listener for the device status change event and subscribe to device status change notifications.
3. The game calls the following APIs to report relevant information to the game scene perception module:
  - Package information: HMS_GamePerformance_UpdatePackageInfo()
  - Configuration: HMS_GamePerformance_UpdateConfigInfo()
  - Scene information: HMS_GamePerformance_UpdateSceneInfo()
  - Network information: HMS_GamePerformance_UpdateNetInfo()
  - Player information: HMS_GamePerformance_UpdatePlayerInfo()
4. The game scene perception module sends the game information to the device system.
5. The device system schedules system resources based on the game information.
6. The device system notifies the game scene perception module of device status changes.
7. The game scene perception module reports the device status changes to the game client.
8. If the subscription is no longer required, the game can call the [HMS_GamePerformance_UnregisterThermalLevelChangedCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_unregisterthermallevelchangedcallback) API or [HMS_GamePerformance_UnregisterAllThermalLevelChangedCallbacks()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_unregisterallthermallevelchangedcallbacks) API to cancel the listener for the device status change event.
9. The game calls the following APIs to proactively query device status information from the game scene perception module:
  - GPU performance information: HMS_GamePerformance_QueryGpuInfo()
  - CPU performance information: HMS_GamePerformance_QueryCpuInfo()
  - Device temperature information: HMS_GamePerformance_QueryThermalInfo()

Mali series GPUs do not support GPU performance information collection. GPU performance information cannot be obtained if you call the API for subscribing to or querying device status information.

#### API Description

For details about the APIs, please refer to [GamePerformance](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance).

| API | Description |
| --- | --- |
| [HMS_GamePerformance_Init()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_init) | Initializes the game scene perception module. |
| [HMS_GamePerformance_RegisterThermalLevelChangedCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_registerthermallevelchangedcallback) | Registers a temperature change callback. When the trigger point is reached, this callback will be called. |
| [HMS_GamePerformance_UpdatePackageInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_updatepackageinfo) | Updates and reports game package information. |
| [HMS_GamePerformance_UpdateConfigInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_updateconfiginfo) | Updates and reports game configuration. |
| [HMS_GamePerformance_UpdateSceneInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_updatesceneinfo) | Updates and reports game scene information. |
| [HMS_GamePerformance_UpdateNetInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_updatenetinfo) | Updates and reports game network information. |
| [HMS_GamePerformance_UpdatePlayerInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_updateplayerinfo) | Updates and reports game player information. |
| [HMS_GamePerformance_UnregisterThermalLevelChangedCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_unregisterthermallevelchangedcallback) | Unregisters a specified temperature change callback. |
| [HMS_GamePerformance_UnregisterAllThermalLevelChangedCallbacks()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_unregisterallthermallevelchangedcallbacks) | Unregisters all temperature change callbacks. |
| [HMS_GamePerformance_QueryThermalInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_querythermalinfo) | Queries temperature information. |
| [HMS_GamePerformance_QueryGpuInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_querygpuinfo) | Queries GPU performance information. |
| [HMS_GamePerformance_QueryCpuInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_querycpuinfo) | Queries CPU performance information. |

#### Integration Procedure

#### Linking the Dynamic Library in the CMake Script

```
target_include_directories(entry PUBLIC ${HMOS_SDK_NATIVE}/sysroot/usr/include)
target_link_directories(entry PUBLIC ${HMOS_SDK_NATIVE}/sysroot/usr/lib/aarch64-linux-ohos)
target_link_libraries(entry PUBLIC libgame_performance.z.so)
```

#### Importing Modules

Import Game Service Kit.

```
#include <GameServiceKit/game_performance.h>
#include <cstdlib>
```

#### Performing Initialization

After importing the required modules, call the [HMS_GamePerformance_Init()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_init) API to initialize the game scene perception module.

Before calling other APIs, you must first call the **HMS_GamePerformance_Init** API. If the initialization is not performed or fails, other APIs cannot be called.

```
// Create initialization parameters.
GamePerformance_InitParameters *initParameters = NULL;
HMS_GamePerformance_CreateInitParameters(&initParameters);

// Set parameters. The second parameter of all SetXXX APIs is an example. Replace it with the actual one.
GamePerformance_ErrorCode appVersionSetCode = HMS_GamePerformance_InitParameters_SetAppVersion(initParameters, "1.0");

// If a parameter of a SetXXX API is incorrect, error code 401 will be returned. To ensure the correct parameter settings, you are advised to obtain the return value and check the error code.
if (appVersionSetCode != GAME_PERFORMANCE_SUCCESS) {
    // Handle exceptions.
}
HMS_GamePerformance_InitParameters_SetBundleName(initParameters, "com.example.demo");
 
// Perform initialization.
GamePerformance_ErrorCode ret = HMS_GamePerformance_Init(initParameters);
if (ret != GAME_PERFORMANCE_SUCCESS) {
    // Handle exceptions.
}

// Free up memory after use.
HMS_GamePerformance_DestroyInitParameters(&initParameters);
```

#### Registering a Temperature Change Callback

You can call the [HMS_GamePerformance_RegisterThermalLevelChangedCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_registerthermallevelchangedcallback) API to register a temperature change callback to obtain notifications about the device status, including the temperature information, GPU load, and CPU load.

```
// Define a callback.
static void onThermalLevelChanged(GamePerformance_DeviceInfo *deviceInfo, void *userData) {
    // Obtain the GPU load level. (You need to subscribe to the device information type GAME_PERFORMANCE_DEVICEINFO_TYPE_GPU.)
    (void) userData;
    GamePerformance_GpuInfo *gpuInfo = NULL;
    HMS_GamePerformance_DeviceInfo_GetGpuInfo(deviceInfo, &gpuInfo);
    int32_t gpuloadLevel = -1;
    int32_t vertexLevel = -1;
    int32_t fragmentLoadLevel = -1;
    int32_t bandwidthLoadLevel = -1;
    int32_t textureLoadLevel = -1;
    int32_t currentFrequency = -1;
    HMS_GamePerformance_GpuInfo_GetGpuLoadLevel(gpuInfo, &gpuloadLevel);
    HMS_GamePerformance_GpuInfo_GetVertexLoadLevel(gpuInfo, &vertexLevel);
    HMS_GamePerformance_GpuInfo_GetFragmentLoadLevel(gpuInfo, &fragmentLoadLevel);
    HMS_GamePerformance_GpuInfo_GetBandwidthLoadLevel(gpuInfo, &bandwidthLoadLevel);
    HMS_GamePerformance_GpuInfo_GetTextureLoadLevel(gpuInfo, &textureLoadLevel);
    HMS_GamePerformance_GpuInfo_GetCurrentFrequency(gpuInfo, &currentFrequency);

    // Obtain temperature information. (You need to subscribe to the device information type GAME_PERFORMANCE_DEVICEINFO_TYPE_THERMAL.)
    GamePerformance_ThermalInfo *thermalInfo = NULL;
    HMS_GamePerformance_DeviceInfo_GetThermalInfo(deviceInfo, &thermalInfo);
    int32_t margin = INT32_MIN;
    int32_t trend = INT32_MIN;
    int32_t level = -1;
    int32_t recommendNormalizedCurrent = 0;
    int32_t nowNormalizedCurrent = 0;
    int32_t recommendMaxNormalizedCurrent = 0;
    HMS_GamePerformance_ThermalInfo_GetThermalMargin(thermalInfo, &margin);
    HMS_GamePerformance_ThermalInfo_GetThermalTrend(thermalInfo, &trend);
    HMS_GamePerformance_ThermalInfo_GetThermalLevel(thermalInfo, &level);
    HMS_GamePerformance_ThermalInfo_GetRecommendNormalizedCurrent(thermalInfo, &recommendNormalizedCurrent);
    HMS_GamePerformance_ThermalInfo_GetNowNormalizedCurrent(thermalInfo, &nowNormalizedCurrent);
    HMS_GamePerformance_ThermalInfo_GetRecommendMaxNormalizedCurrent(thermalInfo, &recommendMaxNormalizedCurrent);

    // Obtain the CPU usage. (You need to subscribe to the device information type GAME_PERFORMANCE_DEVICEINFO_TYPE_CPU.)
    GamePerformance_CpuInfo *cpuInfo = NULL;
    HMS_GamePerformance_DeviceInfo_GetCpuInfo(deviceInfo, &cpuInfo);
    int32_t cpuLoadLevel = 0;
    int32_t singleThreadLoadLevel = 0;
    HMS_GamePerformance_CpuInfo_GetCpuLoadLevel(cpuInfo, &cpuLoadLevel);
    HMS_GamePerformance_CpuInfo_GetSingleThreadLoadLevel(cpuInfo, &singleThreadLoadLevel);

    // Free up memory after use.
    HMS_GamePerformance_DestroyGpuInfo(&gpuInfo);
    HMS_GamePerformance_DestroyThermalInfo(&thermalInfo);
    HMS_GamePerformance_DestroyCpuInfo(&cpuInfo);
}

// Register a callback.
void registerCallback() {
    // Subscribe to the desired types of device information as required.
    int size = 2; // Number of device information types to subscribe to, that is, the length of the array below.
    GamePerformance_DeviceInfoType **array = (GamePerformance_DeviceInfoType **)malloc(sizeof(GamePerformance_DeviceInfoType *) * size);
    if (array == NULL) {
        // Handle exceptions.
    }
    array[0] = (GamePerformance_DeviceInfoType *)malloc(sizeof(GamePerformance_DeviceInfoType));
    array[1] = (GamePerformance_DeviceInfoType *)malloc(sizeof(GamePerformance_DeviceInfoType));
    if (!array[0] || !array[1]) {
        // Handle exceptions.
    }
    *(array[0]) = GAME_PERFORMANCE_DEVICEINFO_TYPE_GPU;
    *(array[1]) = GAME_PERFORMANCE_DEVICEINFO_TYPE_THERMAL;
    void *userData = (void *)"mydata"; // Custom data of any type, which is passed back to the callback.
    GamePerformance_ErrorCode ret =
        HMS_GamePerformance_RegisterThermalLevelChangedCallback(array, size, onThermalLevelChanged, userData);
    free(array);
    if (ret != GAME_PERFORMANCE_SUCCESS) {
        // Handle exceptions.
    }
}
```

#### Unregistering a Specified Temperature Change Callback

You can call the [HMS_GamePerformance_UnregisterThermalLevelChangedCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_unregisterthermallevelchangedcallback) API to unregister a specified temperature change callback.

```
// Unregister the callback.
GamePerformance_ErrorCode ret = HMS_GamePerformance_UnregisterThermalLevelChangedCallback(onThermalLevelChanged);
if (ret != GAME_PERFORMANCE_SUCCESS) {
    // Handle exceptions.
}
```

#### Unregistering All Temperature Change Callbacks

You can call the [HMS_GamePerformance_UnregisterAllThermalLevelChangedCallbacks()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_unregisterallthermallevelchangedcallbacks) API to unregister all temperature change callbacks.

```
// Unregister all callbacks.
GamePerformance_ErrorCode ret = HMS_GamePerformance_UnregisterAllThermalLevelChangedCallbacks();
if (ret != GAME_PERFORMANCE_SUCCESS) {
    // Handle exceptions.
}
```

#### Reporting Game Package Information

After the initialization is successful, you can call the [HMS_GamePerformance_UpdatePackageInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_updatepackageinfo) API to report game package information.

```
GamePerformance_PackageInfo *packageInfo = NULL;
HMS_GamePerformance_CreatePackageInfo(&packageInfo);

// The second parameter of SetXXX APIs is an example. Replace it with the actual one.
// Set mandatory parameters.
HMS_GamePerformance_PackageInfo_SetBundleName(packageInfo, "com.example.demo");
HMS_GamePerformance_PackageInfo_SetAppVersion(packageInfo, "1.0");

// Set optional parameters based on your needs.
HMS_GamePerformance_PackageInfo_SetEngineType(packageInfo, GAME_PERFORMANCE_ENGINE_TYPE_COCOS);
HMS_GamePerformance_PackageInfo_SetEngineVersion(packageInfo, "2.0");
HMS_GamePerformance_PackageInfo_SetGameType(packageInfo, GAME_PERFORMANCE_GAME_TYPE_FPS);

// Report game package information.
GamePerformance_ErrorCode ret = HMS_GamePerformance_UpdatePackageInfo(packageInfo);
if (ret != GAME_PERFORMANCE_SUCCESS) {
    // Handle exceptions.
}

// Free up memory after use.
HMS_GamePerformance_DestroyPackageInfo(&packageInfo);
```

#### Reporting Game Configuration

After the initialization is successful, you can call the [HMS_GamePerformance_UpdateConfigInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_updateconfiginfo) API to report game configuration.

```
GamePerformance_ConfigInfo *configInfo = NULL;
HMS_GamePerformance_CreateConfigInfo(&configInfo);

// If you need to report information multiple times using the same instance, simply update the parameters by calling the set methods. The instance retains the values that were previously set.
// The second parameter of SetXXX APIs is an example. Replace it with the actual one.
// Set the following optional parameters based on your needs:
HMS_GamePerformance_ConfigInfo_SetMaxPictureQualityLevel(configInfo, GAME_PERFORMANCE_PQL_BALANCED);
HMS_GamePerformance_ConfigInfo_SetCurrentPictureQualityLevel(configInfo, GAME_PERFORMANCE_PQL_HD);
HMS_GamePerformance_ConfigInfo_SetMaxFrameRate(configInfo, 120);
HMS_GamePerformance_ConfigInfo_SetCurrentFrameRate(configInfo, 60);
HMS_GamePerformance_ConfigInfo_SetMaxResolution(configInfo, "1260x2720");
HMS_GamePerformance_ConfigInfo_SetCurrentResolution(configInfo, "1260x2720");
HMS_GamePerformance_ConfigInfo_SetAntiAliasingEnabled(configInfo, true);
HMS_GamePerformance_ConfigInfo_SetShadowEnabled(configInfo, true);
HMS_GamePerformance_ConfigInfo_SetMultithreadingEnabled(configInfo, true);
HMS_GamePerformance_ConfigInfo_SetParticleEnabled(configInfo, true);
HMS_GamePerformance_ConfigInfo_SetHdModeEnabled(configInfo, true);

// Report game configuration.
GamePerformance_ErrorCode ret = HMS_GamePerformance_UpdateConfigInfo(configInfo);
if (ret != GAME_PERFORMANCE_SUCCESS) {
    // Handle exceptions.
}

// Free up memory after use.
HMS_GamePerformance_DestroyConfigInfo(&configInfo);
```

#### Reporting Game Scene Information

After the initialization is successful, you can call the [HMS_GamePerformance_UpdateSceneInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_updatesceneinfo) API to report game scene information.

```
// The second parameter of SetXXX APIs is an example. Replace it with the actual one.
GamePerformance_SceneInfo *sceneInfo = NULL;
HMS_GamePerformance_CreateSceneInfo(&sceneInfo);

// If you need to report information multiple times using the same instance, simply update the parameters by calling the set methods. The instance retains the values that were previously set.
// Set mandatory parameters.
HMS_GamePerformance_SceneInfo_SetSceneID(sceneInfo, 1);
HMS_GamePerformance_SceneInfo_SetImportanceLevel(sceneInfo, GAME_PERFORMANCE_SIL_LEVEL1);

// Set the following optional parameters based on your needs:
HMS_GamePerformance_SceneInfo_SetDescription(sceneInfo, "this is description of scene");
HMS_GamePerformance_SceneInfo_SetSubSceneID(sceneInfo, "20101020304");
HMS_GamePerformance_SceneInfo_SetSubDescription(sceneInfo, "this is description of subScene");
HMS_GamePerformance_SceneInfo_SetSceneFrequency(sceneInfo, 2);
HMS_GamePerformance_SceneInfo_SetSceneTime(sceneInfo, 15);
HMS_GamePerformance_SceneInfo_SetRecommendedCpuLevel(sceneInfo, GAME_PERFORMANCE_CPU_LEVEL_HIGH);
HMS_GamePerformance_SceneInfo_SetRecommendedGpuLevel(sceneInfo, GAME_PERFORMANCE_GPU_LEVEL_HIGH);
HMS_GamePerformance_SceneInfo_SetRecommendedDdrLevel(sceneInfo, GAME_PERFORMANCE_DDR_LEVEL_HIGH);
HMS_GamePerformance_SceneInfo_SetKeyThread(sceneInfo, "render");
HMS_GamePerformance_SceneInfo_SetDrawCallCount(sceneInfo, 100);
HMS_GamePerformance_SceneInfo_SetVertexCount(sceneInfo, 100);
HMS_GamePerformance_SceneInfo_SetTriangleCount(sceneInfo, 100);
HMS_GamePerformance_SceneInfo_SetShaderCount(sceneInfo, 100);
HMS_GamePerformance_SceneInfo_SetTextureCount(sceneInfo, 100);
HMS_GamePerformance_SceneInfo_SetMeshCount(sceneInfo, 100);
HMS_GamePerformance_SceneInfo_SetChannelCount(sceneInfo, 100);
HMS_GamePerformance_SceneInfo_SetParticipantCount(sceneInfo, 5);

// Report game scene information.
GamePerformance_ErrorCode ret = HMS_GamePerformance_UpdateSceneInfo(sceneInfo);
if (ret != GAME_PERFORMANCE_SUCCESS) {
    // Handle exceptions.
}

// Free up memory after use.
HMS_GamePerformance_DestroySceneInfo(&sceneInfo);
```

#### Reporting Game Network Information

After the initialization is successful, you can call the [HMS_GamePerformance_UpdateNetInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_updatenetinfo) API to report game network information.

```
// The second parameter of SetXXX APIs is an example. Replace it with the actual one.
GamePerformance_NetInfo *netInfo = NULL;
HMS_GamePerformance_CreateNetInfo(&netInfo);

// If you need to report information multiple times using the same instance, simply update the parameters by calling the set methods. The instance retains the values that were previously set.
// Set mandatory parameters.
HMS_GamePerformance_NetInfo_SetTotalLatency(netInfo, 60);

// Set the following optional parameters based on your needs:
HMS_GamePerformance_NetInfo_SetNetLoad(netInfo, GAME_PERFORMANCE_NET_LOAD_HEAVY);
HMS_GamePerformance_NetInfo_SetUplinkLatency(netInfo, 10);
HMS_GamePerformance_NetInfo_SetDownlinkLatency(netInfo, 20);
HMS_GamePerformance_NetInfo_SetServerLatency(netInfo, 30);

// Report game network information.
GamePerformance_ErrorCode ret = HMS_GamePerformance_UpdateNetInfo(netInfo);
if (ret != GAME_PERFORMANCE_SUCCESS) {
    // Handle exceptions.
}

// Free up memory after use.
HMS_GamePerformance_DestroyNetInfo(&netInfo);
```

#### Reporting Game Player Information

After the initialization is successful, you can call the [HMS_GamePerformance_UpdatePlayerInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_updateplayerinfo) API to report game player information.

```
// The second parameter of SetXXX APIs is an example. Replace it with the actual one.
GamePerformance_PlayerInfo *playerInfo = NULL;
HMS_GamePerformance_CreatePlayerInfo(&playerInfo);

// Set at least one of the following parameters:
HMS_GamePerformance_PlayerInfo_SetGamePlayerId(playerInfo, "43JIOdok74***3980sd9453");
HMS_GamePerformance_PlayerInfo_SetTeamPlayerId(playerInfo, "s2546dgs38***374dgwa5g3");
HMS_GamePerformance_PlayerInfo_SetThirdOpenId(playerInfo, "k854Cs367***937efwhi03");

// Report game player information.
GamePerformance_ErrorCode ret = HMS_GamePerformance_UpdatePlayerInfo(playerInfo);
if (ret != GAME_PERFORMANCE_SUCCESS) {
    // Handle exceptions.
}

// Free up memory after use.
HMS_GamePerformance_DestroyPlayerInfo(&playerInfo);
```

#### Querying GPU Performance Information

In addition to subscribing to device status changes, you can also call the [HMS_GamePerformance_QueryGpuInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_querygpuinfo) API to proactively query GPU performance information.

```
// Query GPU performance information.
GamePerformance_GpuInfo *gpuInfo = NULL;
GamePerformance_ErrorCode ret = HMS_GamePerformance_QueryGpuInfo(&gpuInfo);
if (ret != GAME_PERFORMANCE_SUCCESS) {
    // Handle exceptions.
}

// Obtain indicator data.
int32_t gpuloadLevel = -1;
int32_t bandwidth = -1;
int32_t currentFrequency = -1;
int32_t fragmentLoadLevel = -1;
int32_t textureLoadLevel = -1;
int32_t vertexLoadLevel = -1;
HMS_GamePerformance_GpuInfo_GetGpuLoadLevel(gpuInfo, &gpuloadLevel);
HMS_GamePerformance_GpuInfo_GetBandwidthLoadLevel(gpuInfo, &bandwidth);
HMS_GamePerformance_GpuInfo_GetCurrentFrequency(gpuInfo, &currentFrequency);
HMS_GamePerformance_GpuInfo_GetFragmentLoadLevel(gpuInfo, &fragmentLoadLevel);
HMS_GamePerformance_GpuInfo_GetTextureLoadLevel(gpuInfo, &textureLoadLevel);
HMS_GamePerformance_GpuInfo_GetVertexLoadLevel(gpuInfo, &vertexLoadLevel);

// Free up memory after use.
HMS_GamePerformance_DestroyGpuInfo(&gpuInfo);
```

#### Querying CPU Performance Information

In addition to subscribing to device status changes, you can also call the [HMS_GamePerformance_QueryCpuInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_querycpuinfo) API to proactively query CPU performance information.

```
// Query CPU performance information.
GamePerformance_CpuInfo *cpuInfo = NULL;
GamePerformance_ErrorCode ret = HMS_GamePerformance_QueryCpuInfo(&cpuInfo);
if (ret != GAME_PERFORMANCE_SUCCESS) {
    // Handle exceptions.
}

int32_t cpuLoadLevel = 0;
int32_t singleThreadLoadLevel = 0;
HMS_GamePerformance_CpuInfo_GetCpuLoadLevel(cpuInfo, &cpuLoadLevel);
HMS_GamePerformance_CpuInfo_GetSingleThreadLoadLevel(cpuInfo, &singleThreadLoadLevel);

// Free up memory after use.
HMS_GamePerformance_DestroyCpuInfo(&cpuInfo);
```

#### Querying Temperature Information

In addition to subscribing to device status changes, you can also call the [HMS_GamePerformance_QueryThermalInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_querythermalinfo) API to proactively query the device temperature control level, temperature trend, operating current in use, recommended operating current, and recommended maximum operating current.

```
// Query the temperature level and temperature trend.
GamePerformance_ThermalInfo *thermalInfo = NULL;
GamePerformance_ThermalInfoQueryParameters *parameters = NULL;

// Create query parameters.
HMS_GamePerformance_CreateThermalInfoQueryParameters(&parameters);

// Set whether to predict the temperature trend. The value true indicates yes and the value false indicates no. The default value is false.
HMS_GamePerformance_ThermalInfoQueryParameters_SetNeedsPrediction(parameters, true);

// This parameter is optional when needsPrediction is true. It specifies the target temperature level for temperature rise trend prediction. If set, this level will be used as the target; otherwise, the system default level will be used.
HMS_GamePerformance_ThermalInfoQueryParameters_SetTargetThermalLevel(parameters, 4);

// Query temperature information.
GamePerformance_ErrorCode ret = HMS_GamePerformance_QueryThermalInfo(parameters, &thermalInfo);
if (ret != GAME_PERFORMANCE_SUCCESS) {
    // Handle exceptions.
}
int32_t margin = INT32_MIN;
int32_t trend = INT32_MIN;
int32_t level = -1;
int32_t recommendNormalizedCurrent = 0;
int32_t nowNormalizedCurrent = 0;
int32_t recommendMaxNormalizedCurrent = 0;
HMS_GamePerformance_ThermalInfo_GetThermalLevel(thermalInfo, &level);
HMS_GamePerformance_ThermalInfo_GetThermalMargin(thermalInfo, &margin); // A valid value will be returned when needsPrediction is true.
HMS_GamePerformance_ThermalInfo_GetThermalTrend(thermalInfo, &trend); // A valid value will be returned when needsPrediction is true.
HMS_GamePerformance_ThermalInfo_GetRecommendNormalizedCurrent(thermalInfo, &recommendNormalizedCurrent);
HMS_GamePerformance_ThermalInfo_GetNowNormalizedCurrent(thermalInfo, &nowNormalizedCurrent);
HMS_GamePerformance_ThermalInfo_GetRecommendMaxNormalizedCurrent(thermalInfo, &recommendMaxNormalizedCurrent);

// Free up memory after use.
HMS_GamePerformance_DestroyThermalInfo(&thermalInfo);
HMS_GamePerformance_DestroyThermalInfoQueryParameters(&parameters);
```

Querying the temperature change trend requires historical data for calculation. Before calling the [HMS_GamePerformance_QueryThermalInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_querythermalinfo) API, ensure that the device has been running for at least 1 minute. Otherwise, error code 1010300003 will be returned.
