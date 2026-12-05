---
title: "System Capability Adaptation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-creator-system-0000002318337730
fileName: games-creator-system-0000002318337730
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > System Adaptation of Games > System Adaptation of Games Developed Using Cocos Creator > Game Adaptation"
updated: "2026-11-17 12:20:05"
---
# System Capability Adaptation

This section describes how to adapt Cocos Creator 2.X games to system capabilities.

HarmonyOS 5.0 or later uses a different protocol stack from other systems. Therefore, the original system methods of games, such as obtaining the clipboard and battery level, may not be supported on HarmonyOS 5.0 or later. You need to replace the methods based on the primary use of the game for adaptation.

#### API Calling Principles

The following figure shows the principles for the game service logic to call APIs of HarmonyOS 5.0 or later.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/IGIlQV0jRfC__e1UQcDHng/en-us_image_0000002682653761.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=315D751B44964DC4006543273144D3897A342B9E2E4B12A3005F0A8B8FC2E7B3)

- HarmonyOS ArkTS APIs: When replacing corresponding capabilities, you can use C++/JavaScript to call system APIs through the Node-API framework. For details about ArkTS APIs, please refer to ArkTS APIs.
  - Direct Calling of the ArkTS Method in JavaScript
  - Direct Calling of the JavaScript Method in ArkTS
- HarmonyOS native APIs: When replacing corresponding capabilities, you can directly use C++ to call native APIs of the system.

#### Direct Calling of the ArkTS Method in JavaScript

In games packaged using Cocos Creator, you can directly call the ArkTS static method in JavaScript through the reflection mechanism.

#### Instructions

```
let result = jsb.reflection.callStaticMethod(isSyn, clsPath, methodName, paramStr);
```

| callStaticMethod parameter | Description |
| --- | --- |
| isSyn | Indicates whether the method is synchronous. **true**: synchronous method**false**: asynchronous method |
| clsPath | Script path, for example, **entry/src/main/ets/test**. |
| methodName | Module name or static method name, for example, **entry/test**. |
| paramStr | Input parameter of the method, for example, a JSON string. |

In the **callStaticMethod** method, you can pass the parameter indicating whether the ArkTS method is synchronous, module path, dependency package name, remote library name, method name, and input parameter to directly call the static method of ArkTS and obtain the return value of the ArkTS method.

This section describes two scenarios of local project modules. For details about other scenarios, please refer to

Scenarios Supported by napi_load_module_with_info

.

| Scenario | Detailed Classification | Description |
| --- | --- | --- |
| Local project module | Load a module from a local project file using the relative path to a HAP. | The file path must start with **moduleName**. |
| Local project module | Load a HAR module to a HAP. | - |
| Remote package | Load a remote HAR module to a HAP. | - |
| Remote package | Load an ohpm package to a HAP. | - |
| API | Load **@ohos.** or **@system.** to a HAP. | - |
| Native library module | Load **libNativeLibrary.so** to a HAP. | - |

#### Sample Code

- Load a module from a local project file using the relative path to a HAP.
  1. The following is the ArkTS sample code for loading a module from a local project file:
    ```
    function test(param: string): string {
      console.log("param::", param);
      return param;
    }
    
    function syncTest(param: string, cb: Function): void {
      console.log("param::", param);
      setTimeout(() => {
        cb(param);
      }, 1000)
    }
    
    export { test, syncTest };
    ```
  2. Perform the following configuration in the module-level build-profile.json5 file:
    ```
     "buildOption": {
      "arkOptions": {
        "runtimeOnly": {
          "sources": [
            "./src/main/ets/test.ts"
          ]
        }
      }
    }
    ```
  3. Call the method in the game.
    ```
    let param = {
        a:1,
        b:2
    }
    let o1 = jsb.reflection.callStaticMethod(true,"entry/src/main/ets/test","entry/test",JSON.stringify(param));
    console.log("result::", o1, typeof o1, JSON.parse(o1).a);
    
    let o2 =jsb.reflection.callStaticMethod(false,"entry/src/main/ets/test","entry/syncTest",JSON.stringify(param));
    console.log("result::", o2, typeof o2, JSON.parse(o2).a);
    ```

- Load a HAR module to a HAP.
  1. The Index.ets file in a HAR is as follows:
    ```
    function test(param: string): string {
      console.log("param::", param);
      return param;
    }
    
    function syncTest(param: string, cb: Function): void {
      console.log("param::", param);
      setTimeout(() => {
        cb(param);
      }, 1000)
    }
    
    export { test, syncTest };
    ```
  2. Before loading a local HAR, configure dependencies in the oh-package.json5 file.
    ```
    {
        "dependencies": {
            "library": "file:../library"
        }
    }
    ```
  3. Configure the following in the build-profile.json5 file:
    ```
    "buildOption": {
      "arkOptions": {
        "runtimeOnly": {
          "packages": [
            "library"
          ]
        }
      }
    }
    ```
  4. Call the method in the game.
    ```
    let param = {
        a:1,
        b:2
    }
    let o1 = jsb.reflection.callStaticMethod(true,"library","entry/test",JSON.stringify(param));
    console.log("result::", o1, typeof o1, JSON.parse(o1).a);
    
    let o2 =jsb.reflection.callStaticMethod(false,"library","entry/syncTest",JSON.stringify(param));
    console.log("result::", o2, typeof o2, JSON.parse(o2).a);
    ```

#### Direct Calling of the JavaScript Method in ArkTS

When using Cocos Creator to package a game, C++ encapsulates the **evalString** method for you to directly execute JavaScript code from ArkTS.

#### Notes

- This method can be executed only in the worker thread. If there is a service requiring calling of this method after execution of the main thread, the main thread needs to send the result to the worker thread before calling evalString.
- This method can be called only after the JS engine of the worker thread is initialized, that is, after renderContext.nativeEngineInit() is executed.
- This method is valid only in the V8 and jsvm JS engines and is not supported by the Ark engine. This is because the JS interaction of the Ark engine can be directly accessed after an object is bound to globalThis.
- This method can return only numbers, strings, booleans, and JSON objects.

#### Sample Code

- Game side
  ```
  // Game side
  window.test1 = (a,b) => {
      return a + b;
  }
  
  window.test2 = (a,b) => {
      if(a === b)
          return true;
      else
          return false;
  }
  
  window.test3 = (a,b)=>{
      return (a + b) + "";
  }
  
  window.person = {
      name: "zhangSan",
      age: 18
  }
  ```
- ArkTS side
  ```
  // ArkTS side
  import cocos from 'libcocos.so';
  
  let test1 = cocos.evalString("test1(1,2)");
  console.log("Returned result:", test1, typeof test1);
  
  let test2 = cocos.evalString("test2(2,3)");
  console.log("Returned result:", test2, typeof test2);
  
  let test3 = cocos.evalString("test3(3,4)");
  console.log("Returned result:", test3, typeof test3);
  
  let test4 = cocos.evalString("person");
  console.log("Returned result:", test4.name, typeof test4);
  ```
- Printed result
  ```
  48604-48719   A03D00/com.coc...harmony/JSAPP  pid-48604             I     Returned result: 3 number
  48604-48719   A03D00/com.coc...harmony/JSAPP  pid-48604             I     Returned result: false boolean
  48604-48719   A03D00/com.coc...harmony/JSAPP  pid-48604             I     Returned result: 7 string
  48604-48719   A03D00/com.coc...harmony/JSAPP  pid-48604             I     Returned result: zhangSan object
  ```
