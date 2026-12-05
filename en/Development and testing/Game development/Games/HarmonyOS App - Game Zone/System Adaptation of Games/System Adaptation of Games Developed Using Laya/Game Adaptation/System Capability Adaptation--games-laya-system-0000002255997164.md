---
title: "System Capability Adaptation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-laya-system-0000002255997164
fileName: games-laya-system-0000002255997164
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > System Adaptation of Games > System Adaptation of Games Developed Using Laya > Game Adaptation"
updated: "2026-11-17 12:20:06"
---
# System Capability Adaptation

The protocol stack used by HarmonyOS 5.0 or later is different from that used by other systems. Therefore, the original system adaptation method of the game may not be supported by HarmonyOS 5.0 or later. You need to perform adaptation based on the actual situation. The following figure shows the principles for the game service logic to call APIs of HarmonyOS 5.0 or later.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/3Mm3cohqRvatD-IvBUIGPA/en-us_image_0000002348294552.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4E8D813FCD19045A72138FAB5DCE066D740BDC793DBD6F66001F5DCE6807DE4)

Currently, HarmonyOS 5.0 and later versions provide the following two types of system APIs:

- HarmonyOS native APIs: When replacing related capabilities, you can directly use C/C++ to call APIs of HarmonyOS 5.0 or later. For details about the native APIs, please refer to Native API Reference.
- HarmonyOS ArkTS APIs: When replacing related capabilities, you need to use the Node-API framework to call C/C++ and JS code. For details about the ArkTS APIs, please refer to ArkTS API Reference.

#### Interaction Between Games and ArkTS APIs

Only Laya1 and Laya2 support the following reflection communication. Laya3 does not support it.

1. Add an .ets script to a project of HarmonyOS 5.0 or later.
2. Add the static method to be called in the .ets script. The following is the sample code:
  ```
  // src/main/ets/AccountDemo.ets
  // Initialization
  function gameServiceInit(cb: Function): void {
    // TODO: Add your implementation code.
  }
  // Sign-in
  function login(cb: Function): void {
    // TODO: Add your implementation code.
  }
  // Export method
  export { gameServiceInit, login };
  ```
3. Add the .ets script to the build-profile.json5 file of the module. The following is the sample code:
  ```
  // build-profile.json5
  {
    "apiType": 'stageMode',
    "buildOption": {
      "arkOptions": {
        "runtimeOnly": {
          "sources": [
            "./src/main/ets/AccountDemo.ets"
          ]
        }
      },
      ...
    }
  }
  ```
4. Call the static method added to the HarmonyOS 5.0 or later project in the game. The following sample code shows how to call the static method added to AccountDemo.ets:
  ```
  // Click the sign-in button.
  onClickLogin() {
    let bridge = Laya.Browser.window.PlatformClass.createClass("entry/src/main/ets/AccountDemo");
    bridge.callWithBack((result: string) => {
      bridge.callWithBack((result: string) => {
        // TODO: Add your game logic.
      }, "login");
    }, "gameServiceInit");
  }
  ```
5. Proactively execute the game JS script method in the ArkTS code. The following sample code shows how to execute alert ('hello world') in the game:
  ```
  // Library file for importing Laya
  import laya from "liblaya.so";
  function arkTsFunc(): void {
    // Call the Laya engine method to execute the JS script on the game side.
    laya.ConchNAPI_RunJS("alert('hello world')");
  }
  export {
    arkTsFunc
  };
  ```
