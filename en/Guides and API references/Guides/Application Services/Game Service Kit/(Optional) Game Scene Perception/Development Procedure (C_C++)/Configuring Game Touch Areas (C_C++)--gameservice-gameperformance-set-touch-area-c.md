---
title: "Configuring Game Touch Areas (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-gameperformance-set-touch-area-c
fileName: gameservice-gameperformance-set-touch-area-c
lang: en
section: "Guides and API references > Guides > Application Services > Game Service Kit > (Optional) Game Scene Perception > Development Procedure (C/C++)"
updated: "2026-12-02 11:49:31"
---
# Configuring Game Touch Areas (C/C++)

Starting from API version 26.0.1, the game scene perception service supports touch area configuration for game touch optimization. By providing game touch area information, you can improve touch responsiveness and reduce input latency in games.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/YpCom6czSE2uXLQkJf9MYg/en-us_image_0000002800110378.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=8339BA780DA81FED8563E66429DC6413C98D6C0A82E30EB719AB17B2088CB0D8)

1. The game calls the [HMS_GamePerformance_Init()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_init) API to initialize the game scene perception module after being launched.
2. After the initialization is successful, the game calls the [HMS_GamePerformance_UpdateTouchInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_updatetouchinfo) API to report the game touch information to the game scene perception module.
3. The game scene perception service sets the touch area based on the received touch information reported by the game.

#### API Description

For details about the APIs, please refer to [GamePerformance](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance).

| API | Description |
| --- | --- |
| [HMS_GamePerformance_Init()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_init) | Initializes the game scene perception module. |
| [HMS_GamePerformance_UpdateTouchInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_updatetouchinfo) | Updates and reports game touch information. |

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
GamePerformance_ErrorCode appVersionSetCode =
    HMS_GamePerformance_InitParameters_SetAppVersion(initParameters, "1.0");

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

#### Reporting Game Touch Information

After the initialization is successful, you can call the [HMS_GamePerformance_UpdateTouchInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_updatetouchinfo) API to report the game touch information to improve game touch responsiveness.

```
// Create touch information.
GamePerformance_TouchInfo *touchInfo = NULL;
HMS_GamePerformance_CreateTouchInfo(&touchInfo);
 
// Create touch area 1.
GamePerformance_TouchArea *area1 = NULL;
HMS_GamePerformance_CreateTouchArea(&area1);
 
// Set the shape of touch area 1.
HMS_GamePerformance_TouchArea_SetAreaShape(area1, static_cast<GamePerformance_TouchAreaShape>(0));
// Set the coordinate type of touch area 1.
HMS_GamePerformance_TouchArea_SetCoordinateType(area1, static_cast<GamePerformance_TouchAreaCoordinateType>(0));
// Set the scope of touch area 1.
HMS_GamePerformance_TouchArea_SetBoundary(area1, 0.0, 1.0, 0.8, 1.0);
 
// Add touch area 1 to the touch information.
HMS_GamePerformance_TouchInfo_AddTouchArea(touchInfo, area1);
 
// Create touch area 2.
GamePerformance_TouchArea *area2 = NULL;
HMS_GamePerformance_CreateTouchArea(&area2);
 
// Set the shape of touch area 2.
HMS_GamePerformance_TouchArea_SetAreaShape(area2, static_cast<GamePerformance_TouchAreaShape>(0));
// Set the coordinate type of touch area 2.
HMS_GamePerformance_TouchArea_SetCoordinateType(area2, static_cast<GamePerformance_TouchAreaCoordinateType>(0));
// Set the scope of touch area 2.
HMS_GamePerformance_TouchArea_SetBoundary(area2, 0.8, 1.0, 0.0, 1.0);
 
// Add touch area 2 to the touch information.
HMS_GamePerformance_TouchInfo_AddTouchArea(touchInfo, area2);
 
// Update the touch area.
HMS_GamePerformance_UpdateTouchInfo(touchInfo);
 
// Free up the memory.
HMS_GamePerformance_DestroyTouchArea(&area1);
HMS_GamePerformance_DestroyTouchArea(&area2);
HMS_GamePerformance_DestroyTouchInfo(&touchInfo);
```

If an event such as a foldable screen transition or screen rotation occurs, you need to set the touch-sensitive areas again.
