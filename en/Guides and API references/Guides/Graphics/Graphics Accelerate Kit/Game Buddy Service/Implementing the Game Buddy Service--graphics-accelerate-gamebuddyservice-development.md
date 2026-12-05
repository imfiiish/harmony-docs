---
title: "Implementing the Game Buddy Service"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-gamebuddyservice-development
fileName: graphics-accelerate-gamebuddyservice-development
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Buddy Service"
updated: "2026-12-02 11:47:08"
---
# Implementing the Game Buddy Service

Since API version 26.0.0, the game companion service is supported. The game buddy service provides basic capabilities such as game app status awareness and game app screenshot for game buddy apps.

- Game app status awareness: Detects game status changes in real time, such as process creation, foreground/background switching, or termination, and notifies the app.
- Game app screenshot: Captures game images in real time and transfers them to the app as file descriptors to implement functions such as game image sharing.

#### Constraints

1. Since API version 26.0.0, only phones are supported.
2. Currently, one screenshot is taken every second.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/tuVPzxFdRzCJDwpxmY3iDA/en-us_image_0000002828670061.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5199A49301A4C5E1C26DA6748FD44F3320AD655B345EAAFB3CF37C74B1C55BD)

1. A user starts a game buddy app.
2. The user launches a game.
3. The game process is created.
4. The game buddy app calls the [onGameApplicationStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-gamebuddyservice#ongameapplicationstatus) API to register a game app status listener to listen for changes in the game's foreground and background status.
5. The game buddy app calls the [onGameSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-gamebuddyservice#ongamesnapshot) API to register a game app screenshot listener for receiving game screenshots.
6. The game status changes (switched to the foreground, background, or terminated).
7. The game buddy service notifies the registered game buddy app through the [onGameApplicationStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-gamebuddyservice#ongameapplicationstatus) callback.
8. The game buddy service sends game screenshot data (file descriptor mode) to the game buddy app through the [onGameSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-gamebuddyservice#ongamesnapshot) API.
9. When the user exits all games, the game buddy service notifies the game buddy app of the **BUDDY_TERMINATED** status through the [onGameApplicationStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-gamebuddyservice#ongameapplicationstatus) API, indicating that the game buddy service has been terminated.

#### API Description

For details about the APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-gamebuddyservice) of the game companion service.

| API | Description |
| --- | --- |
| [onGameApplicationStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-gamebuddyservice#ongameapplicationstatus)(callback: Callback<[GameApplicationStatusInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-gamebuddyservice#gameapplicationstatusinfo)>): void | Registers a listener for game app status change events. |
| [offGameApplicationStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-gamebuddyservice#offgameapplicationstatus)(callback?: Callback<[GameApplicationStatusInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-gamebuddyservice#gameapplicationstatusinfo)>): void | Deregisters a listener for game app status change events. |
| [onGameSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-gamebuddyservice#ongamesnapshot)(callback: Callback<number>): void | Registers a listener for game app screenshot events. |
| [offGameSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-gamebuddyservice#offgamesnapshot)(callback?: Callback<number>): void | Deregisters a listener for game app screenshot events. |

#### Development Procedure

1. Import the required modules.
  ```
   import { gameBuddyService } from '@kit.GraphicsAccelerateKit';
   import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Register the callback function.
  ```
  private statusCallback: (statusInfo: gameBuddyService.GameApplicationStatusInfo) => void = (statusInfo) => {
    hilog.info(0x0000, 'gameBuddyService', `Game application status changed: ` + statusInfo.status);
  };
  private snapshotCallback: (fd: number) => void = (fd) => {
    hilog.info(0x0000, 'gameBuddyService', `Game snapshot fd: ${fd}`);
  };
  ```
3. Call the onGameApplicationStatus API to register a game app status listener.
  ```
  try {
    gameBuddyService.onGameApplicationStatus(this.statusCallback);
  } catch (err) {
    hilog.error(0x0000, 'gameBuddyService',
      `failed to register listener, errorCode: ${err.code}, errorMessage: ${err.message}`);
  }
  ```
4. Call the onGameSnapshot API to register a listener for game app screenshots.
  ```
  try {
    gameBuddyService.onGameSnapshot(this.snapshotCallback);
  } catch (err) {
    hilog.error(0x0000, 'gameBuddyService',
      `failed to register listener, errorCode: ${err.code}, errorMessage: ${err.message}`);
  }
  ```
5. Call the offGameApplicationStatus API to deregister the game app status listener.
  ```
  try {
    gameBuddyService.offGameApplicationStatus(this.statusCallback);
  } catch (err) {
    hilog.error(0x0000, 'gameBuddyService',
      `failed to cancel register listener, errorCode: ${err.code}, errorMessage: ${err.message}`);
  }
  ```
6. Call the offGameSnapshot API to deregister the game app screenshot listener.
  ```
  try {
    gameBuddyService.offGameSnapshot(this.snapshotCallback);
  } catch (err) {
    hilog.error(0x0000, 'gameBuddyService', `failed to cancel register listener, errorCode: ${err.code}, errorMessage: ${err.message}`);
  }
  ```
