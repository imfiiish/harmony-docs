---
title: "Configuring Game Touch Areas (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-gameperformance-set-touch-area
fileName: gameservice-gameperformance-set-touch-area
lang: en
section: "Guides and API references > Guides > Application Services > Game Service Kit > (Optional) Game Scene Perception > Development Procedure (ArkTS)"
updated: "2026-12-02 11:49:30"
---
# Configuring Game Touch Areas (ArkTS)

Starting from API version 26.0.1, the game scene perception service supports touch area configuration for game touch optimization. By providing game touch area information, you can improve touch responsiveness and reduce input latency in games.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/x0rYC530TGWdp2U6c1CzoA/en-us_image_0000002800110378.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5968D5839B24722255200B3DD8CC0E7DCE0AD3DFCBC8050E10CF5014F5B8F80)

1. The game calls the [gamePerformance.init()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceinit) API to initialize the game scene perception module after being launched.
2. After the initialization is successful, the game calls the [gamePerformance.updateGameInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceupdategameinfo) API to report the game touch information to the game scene perception module.
3. The game scene perception service sets the touch area based on the received touch information reported by the game.

#### API Description

For details about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance).

| API | Description |
| --- | --- |
| [init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceinit)(gamePackageInfo: GamePackageInfo): Promise<void> | Initializes the game scene perception module. This API uses a promise to return the result. |
| [updateGameInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceupdategameinfo)<T extends BaseGameInfo>(gameInfo: T): Promise<void> | Updates game information (including package, configuration, scene, network, and game touch information). This API uses a promise to return the result. |

#### Integration Procedure

#### Importing Modules

Import Game Service Kit and common modules.

```
import { gamePerformance } from '@kit.GameServiceKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';
```

#### Performing Initialization

After importing the required modules, call the [init()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceinit) API to initialize the game scene perception module.

Before calling other APIs, you must first call the **init** API. If the initialization is not performed or fails, other APIs cannot be called.

```
let gamePackageInfo: gamePerformance.GamePackageInfo = {
  messageType: 0,
  bundleName: 'com.example.demo', // Example. Replace it with the actual game package name.
  appVersion: '1.0'
};
try {
  gamePerformance.init(gamePackageInfo).then(() => {
    // Initialization successful.
    hilog.info(0x0001, 'demo', `Succeeded in initializing.`);
  });
} catch (error) {
  // Initialization failed.
  let err = error as BusinessError;
  hilog.error(0x0001, 'demo', `Failed to initialize. Code: ${err.code}, message: ${err.message}`);
}
```

#### Reporting Game Touch Information

After the initialization is successful, you can call the [updateGameInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceupdategameinfo) API to report the game touch information to improve game touch responsiveness.

```
let gameTouchArea: gamePerformance.GameTouchArea = {
  areaShape: gamePerformance.GameTouchAreaShape.RECTANGLE,
  coordinateType: gamePerformance.GameTouchAreaCoordinateType.NORMALIZED,
  xMin: 0.0,
  xMax: 1.0,
  yMin: 0.8,
  yMax: 1
};
let gameTouchInfo: gamePerformance.GameTouchInfo = {
  touchAreas: [gameTouchArea],
  messageType: 5
};
try {
  gamePerformance.updateGameInfo(gameTouchInfo).then(() => {
    console.info(`Update game touch info succeeded.`);
    this.logText = 'Update game touch info succeeded.'
  });
} catch (err) {
  let error = err as BusinessError;
  console.error(`Update game touch info failed. errCode is ${error.code}, errMessage is ${error.message}`);
  this.logText = `Update game touch info failed. errCode is ${error.code}, errMessage is ${error.message}`;
}
```

If an event such as a foldable screen transition or screen rotation occurs, you need to set the touch-sensitive areas again.
