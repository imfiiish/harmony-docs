---
title: "Keeping a Game Alive in the Background with the Live View Feature (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-gameperformance-keep-alive-c
fileName: gameservice-gameperformance-keep-alive-c
lang: en
section: "Guides and API references > Guides > Application Services > Game Service Kit > (Optional) Game Scene Perception > Development Procedure (C/C++)"
updated: "2026-12-02 11:49:35"
---
# Keeping a Game Alive in the Background with the Live View Feature (C/C++)

Starting from API version 26.0.0, the game scene perception service supports background keep-alive through the live view feature. Starting from API version 26.0.1, this capability supports local debugging. When a game moves to the background, it continues running and reporting information about its current scene. The live view content configured for the corresponding scene ID is then displayed to show the current game status.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/eNWXEobXQKSp90Hjwu5kqA/en-us_image_0000002828550273.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=283B71DB366133EFB923452EDB6A982F63187754448651725203C239C36B96AF)

1. The game calls the [HMS_GamePerformance_Init()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_init) API to initialize the game scene perception module after being launched.
2. After the initialization is successful, the game calls the [HMS_GamePerformance_UpdateSceneInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_updatesceneinfo) API to report the game touch information to the game scene perception module.
3. When the game moves to the background, the live view keep-alive template corresponding to the reported game scene ID is displayed.

#### API Description

For details about the APIs, please refer to [GamePerformance](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance).

| API | Description |
| --- | --- |
| [HMS_GamePerformance_Init()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_init) | Initializes the game scene perception module. |
| [HMS_GamePerformance_UpdateSceneInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_updatesceneinfo) | Updates and reports game scene information. |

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

#### Initializing the Game Scene Perception Service

After importing the required modules, call the [HMS_GamePerformance_Init()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_init) API to initialize the game scene perception module. If the initialization is not performed or fails, other APIs cannot be called.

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

#### Reporting Game Scene Information

After the initialization is successful, you can call the [HMS_GamePerformance_UpdateSceneInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-game-performance#hms_gameperformance_updatesceneinfo) API to report game scene information. When the game is switched to the background, the game scene perception service displays the live view content configured for the corresponding scene ID based on the reported scene ID. For details about the live view configuration, please refer to [Live View Configuration Templates](#live-view-configuration-templates).

```
// The second parameter of the HMS_GamePerformance_SceneInfo_SetXXX API is an example. Replace it with the actual one.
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

#### Performing Local Debugging

The game scene perception service is connected to [hidumper](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hidumper), and you can use hidumper commands to configure a local keep-alive template, facilitating local debugging. If both a local template and a cloud template exist for the game scene, the local template is preferentially used to display the live view. After Game Service is restarted, the local template is automatically cleared.

The basic format of the hidumper command used for local debugging is as follows:

```
hdc shell hidumper -s 66006 -a "<Command parameters>"
```

The command parameters following **-a** must be enclosed in quotation marks.

The local debugging procedure is as follows:

1. Store a JSON configuration file in the **/data/local/tmp/** directory of the device. This file will be read when the local keep-alive configuration is used. The required content of the file is as follows. For more scenario-specific configuration templates, please refer to [Live View Configuration Templates](#live-view-configuration-templates).
  ```
   [
     {
       "enterSceneId": 1,
       "templateId": 0,
       "maxKeepAliveTime": 300,
       "enterTitle": {"zh": "游戏运行中", "en": "Game Running"},
       "enterDesc": {"zh": "正在%key1%", "en": "%key1% in progress"},
       "exitTitle": {"zh": "游戏已退出", "en": "Game Exited"},
       "exitDesc": {"zh": "已退出游戏", "en": "Game exited"},
       "exitExtendData": {"zh": "扩展数据", "en": "Extend data"},
       "isAlarmOnExit": false
     }
   ]
  ```
  | Parameter | Type | Optional | Description |
  | --- | --- | --- | --- |
  | enterSceneId | int64 | No | ID of the scene to enter. |
  | templateId | int32 | No | Type of the live view template to be used. The options are as follows: **0**: common live view. The live view automatically stops when the game scene is switched or updated. The scene content is updated based on updates reported by the game. This type can be used for game matchmaking scenarios. **1**: countdown live view. The live view automatically stops when the game scene is switched or the countdown ends. The countdown is updated by the system. This type can be used for character respawn countdown scenarios. **2**: positive timing live view. The live view automatically stops when the game scene is switched. The timer is updated by the system. This type can be used for game matchmaking scenarios. **3**: progress live view. The progress ranges from 0 to 100. The live view automatically stops when the progress reaches 100 or the game scene is switched. This type can be used for game resource update scenarios. |
  | maxKeepAliveTime | int32 | No | Maximum keep-alive duration, in minutes. |
  | enterTitle | map | No | Title displayed in the live view when the player enters a scene. Pass it as a key-value pair, where each key is a language code, such as **zh** or **en**. |
  | enterDesc | map | Yes | Content displayed in the live view when the player enters a scene. Pass it as a key-value pair, where each key is a language code, such as **zh** or **en**. |
  | exitTitle | map | No | Title displayed in the live view when the player exits a scene. Pass it as a key-value pair, where each key is a language code, such as **zh** or **en**. |
  | exitDesc | map | Yes | Content displayed in the live view when the player exits a scene. Pass it as a key-value pair, where each key is a language code, such as **zh** or **en**. |
  | exitExtendData | map | Yes | Content displayed in the auxiliary area when the player exits a scene. Pass it as a key-value pair, where each key is a language code, such as **zh** or **en**. |
  | isAlarmOnExit | boolean | No | Whether to notify the player when the game exits a scene. The options are as follows: - **true**: yes - **false**: no |
2. Push the locally configured JSON configuration file to the device.
  ```
  hdc file send config.json /data/local/tmp/config.json
  ```
3. Enable the local keep-alive template to switch from the cloud-side configuration to the local configuration.
  ```
  hdc shell hidumper -s 66006 -a "-se keepLiveTemplate <bundleName> -f <fileName>"
  ```
  The following is an example:
  ```
  # Enable the local keep-alive template for **com.game.test**, using **config.json** as the configuration file.
  hdc shell hidumper -s 66006 -a "-se keepLiveTemplate com.game.test -f config.json"
  ```
  The results are described in the following table.
  | Result | Description |
  | --- | --- |
  | Enable local template success for com.game.test | The local keep-alive template is successfully enabled. |
  | bundleName invalid | Invalid bundle name. |
  | fileName invalid | Invalid file name. The file name contains slashes (/), backslashes (), and two consecutive periods (..). |
  | Failed to read or parse config file | The local keep-alive template file does not exist or the JSON format is incorrect. |
  - The configuration file size cannot exceed 512 KB.
  - After the local template is enabled, the local configuration is preferentially used. After the local template is disabled, the cloud-side configuration is used.
  - Enabling the template will overwrite the existing local configuration with the same package name.
4. Switch the game to the background and check whether the live view for the corresponding scene is displayed on the device to verify that the keep-alive feature is working.
5. You can export the keep-alive template currently in effect for the package to a specified JSON file for inspection.
  ```
  hdc shell hidumper -s 66006 -a "-xp keepLiveTemplate <bundleName> -f <fileName>"
  ```
  The following is an example:
  ```
  # Export the keep-alive template currently in effect for **com.game.test** to **output.json**.
  hdc shell hidumper -s 66006 -a "-xp keepLiveTemplate com.game.test -f output.json"
  ```
  The results are described in the following table.
  | Result | Description |
  | --- | --- |
  | Export keepalive template success to /data/local/tmp/output.json | The keep-alive template is successfully exported. |
  | bundleName invalid | Invalid bundle name. |
  | fileName invalid | Invalid file name. The file name contains a path separator or two consecutive periods (..). |
  | No effective keepalive template for com.game.test | No valid configuration was found for this package name in either the local configuration or the database cache. |
  | File already exists: /data/local/tmp/output.json | The target file already exists. Be careful not to overwrite it. |
  After the keep-alive template is successfully exported, you can run the following command to pull the exported JSON file to your local path:
  ```
  hdc file recv /data/local/tmp/output.json ./output.json
  ```
6. If the local keep-alive template is updated, you can choose to refresh the exported local keep-alive template configuration to the cloud.
  ```
  hdc shell hidumper -s 66006 -a "-sr keepLiveTemplate <bundleName>"
  ```
  The following is an example:
  ```
  # Update the cloud-side keep-alive configuration for com.game.test.
  hdc shell hidumper -s 66006 -a "-sr keepLiveTemplate com.game.test"
  ```
  The results are described in the following table.
  | Result | Description |
  | --- | --- |
  | Refresh cloud config success | The cloud-side keep-alive configuration is refreshed successfully. |
  | bundleName invalid | Invalid bundle name. |
  | Operation too frequent, please try again later | Repeated operations within 1 minute. Please try again later. |
  | Refresh cloud config failed for com.game.test | The cloud-side refresh request failed. |
  | Refresh cloud config failed for com.game.test: no local config and cloud request failed | The cloud side has no keep-alive configuration for the current game. |
  - The minimum interval between refresh operations is 1 minute. If you refresh too frequently, a rate limit message will be returned.
  - The keep-alive configuration refreshed is the cloud-side configuration. If a local template exists, the local template will still take priority.
  - To use the refreshed cloud-side configuration, you must first disable the local template.
7. After the debugging is complete, disable the local template to resume using the cloud-side configuration.
  ```
  hdc shell hidumper -s 66006 -a "-sd keepLiveTemplate <bundleName>"
  ```
  The following is an example:
  ```
  # Disable the local keep-alive template for com.game.test to resume using the cloud-side configuration.
  hdc shell hidumper -s 66006 -a "-sd keepLiveTemplate com.game.test"
  ```
  The results are described in the following table.
  | Result | Description |
  | --- | --- |
  | Disable local template success for com.game.test | Disabled successfully. |
  | bundleName invalid | Invalid bundle name. |
  | No local template found for com.game.test | No local configuration is available for this package name. |

#### Live View Configuration Templates

#### Game Matchmaking

```
{
  "enterDesc": {
    "en": "%key1% finding a match ...",
    "zh": "%key1%开始匹配，请稍后..."
  },
  "enterSceneId": "0",
  "enterTitle": {
    "en": "Matching",
    "zh": "正在匹配中"
  },
  "exitDesc": {
    "en": "Match complete",
    "zh": "匹配完成"
  },
  "exitTitle": {
    "en": "Match complete",
    "zh": "已匹配到玩家"
  },
  "isAlarmOnExit": true,
  "keys": [
    "key1"
  ],
  "exitExtendData": {
    "en": "",
    "zh": ""
  },
  "maxKeepAliveTime": 30,
  "templateId": 0
}
```

#### Respawn Countdown

```
{
  "enterDesc": {
    "zh": "%39%"
  },
  "enterSceneId": "7",
  "enterTitle": {
    "zh": "复活中"
  },
  "exitTitle": {
    "zh": "已复活"
  },
  "isAlarmOnExit": true,
  "keys": [
    "39"
  ],
  "exitExtendData": {
    "zh": "返回游戏"
  },
  "maxKeepAliveTime": 30,
  "templateId": 1
}
```

#### Game in Progress

```
{
  "enterDesc": {
    "en": "%key1% in game1...",
    "zh": "%key1%正在对局中，请继续..."
  },
  "enterSceneId": "3",
  "enterTitle": {
    "en": "In game",
    "zh": "正在对局中"
  },
  "exitDesc": {
    "en": "game over",
    "zh": "对局结束"
  },
  "exitTitle": {
    "en": "Game over",
    "zh": "退出对局"
  },
  "isAlarmOnExit": false,
  "keys": [
    "key1"
  ],
  "maxKeepAliveTime": 1,
  "templateId": 2
}
```

#### Resource Update

```
{
  "enterDesc": {
    "en": "%key1% downloading...",
    "zh": "%key1%正在下载中，请稍后..."
  },
  "enterSceneId": "4",
  "enterTitle": {
    "en": "Downloading",
    "zh": "资源下载中"
  },
  "exitDesc": {
    "en": "download complete",
    "zh": "资源已下载完成，可打开游戏"
  },
  "exitTitle": {
    "en": "Download complete",
    "zh": "资源下载完成"
  },
  "isAlarmOnExit": true,
  "keys": [
    "key1"
  ],
  "maxKeepAliveTime": 30,
  "templateId": 3
}
```
