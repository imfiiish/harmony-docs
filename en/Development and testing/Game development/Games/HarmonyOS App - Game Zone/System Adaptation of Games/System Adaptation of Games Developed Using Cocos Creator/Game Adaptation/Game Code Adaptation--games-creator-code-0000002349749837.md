---
title: "Game Code Adaptation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-creator-code-0000002349749837
fileName: games-creator-code-0000002349749837
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > System Adaptation of Games > System Adaptation of Games Developed Using Cocos Creator > Game Adaptation"
updated: "2026-11-17 12:20:05"
---
# Game Code Adaptation

Due to security concerns, some original functions and methods in game projects are shielded on HarmonyOS 5.0 or later. If you use these functions and methods, you need to manually modify the unmatched functions and methods in the game code for adaptation.

#### Cocos Creator 2.X

#### Adding the cc.sys.OS_OPENHARMONY Platform

The game code may contain the judgment and processing logic of multiple platforms such as Android and iOS. The processing of HarmonyOS 5.0 or later needs to be added to the platform judgment branch. You can search for the keyword **cc.sys.os** globally and modify the content based on the actual situation.

For example:

```
if(cc.sys.os == cc.sys.OS_ANDROID){
// Game logic
}
```

Modify the code as follows:

```
if(cc.sys.os == cc.sys.OS_ANDROID || cc.sys.os == cc.sys.OS_OPENHARMONY){
// Game logic
}
```

#### Supporting the WebAssembly Function

The HarmonyOS platform does not support the WebAssembly function. Modify the underlying code of the engine as follows to support the WebAssembly function on the HarmonyOS platform:

```
// Modify the file in the following path: resources\cocos2d-x\cocos\scripting\js-bindings\jswrapper\jsvm\ScriptEngine.cpp.
void ScriptEngine::mainLoopUpdate() {
    // empty implementation
    // Run all tasks
    JSVM_Status status{};
    for (bool runTasks = true; runTasks;) {
        // Execute one foreground task (if one exists), then microtasks.
        NODE_API_CALL(status, _env, OH_JSVM_PumpMessageLoop(_vm, &runTasks));
        if (runTasks) {
            NODE_API_CALL(status, _env, OH_JSVM_PerformMicrotaskCheckpoint(_vm));
        }
    }
}

// Modify the file in the following path: resources\cocos2d-x\cocos\platform\openharmony\OpenHarmonyPlatform.cpp.
void OpenHarmonyPlatform::tick() {
    EventDispatcher::dispatchTickEvent(dt);	
    se::ScriptEngine::getInstance()->mainLoopUpdate(); // Add this line.
}
```

#### Cocos Creator 3.X

#### Adding the sys.OS_OPENHARMONY Platform

The game code may contain the judgment and processing logic of multiple platforms such as Android and iOS. The processing of HarmonyOS 5.0 or later needs to be added to the platform judgment branch. You can search for the keyword **sys.os** globally and modify the content based on the actual situation.

For example:

```
if(sys.os == sys.OS_ANDROID){
// Game logic
}
```

Modify the code as follows:

```
if(sys.os == sys.OS_ANDROID || sys.os == sys.OS_OPENHARMONY){
// Game logic
}
```

#### Supporting the WebAssembly Function

- Cocos Creator 3.8.8 and later versions support the WebAssembly function.
- Cocos Creator 3.8.7 does not support the WebAssembly function. Add the following code to support the WebAssembly function:
  ```
  // Modify the file in the following path: native/cocos/bindings/jswrapper/jsvm/ScriptEngine.cpp.
  void ScriptEngine::mainLoopUpdate() {
      // empty implementation
      // Run all tasks
      JSVM_Status status{};
      for (bool runTasks = true; runTasks;) {
          // Execute one foreground task (if one exists), then microtasks.
          NODE_API_CALL(status, _env, OH_JSVM_PumpMessageLoop(_vm, &runTasks));
          if (runTasks) {
              NODE_API_CALL(status, _env, OH_JSVM_PerformMicrotaskCheckpoint(_vm));
          }
      }
  }
  ```
