---
title: "System Capability Adaptation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-2dx-system-0000002290574297
fileName: games-2dx-system-0000002290574297
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > System Adaptation of Games > System Adaptation of Games Developed Using Cocos2d-x > Game Adaptation"
updated: "2026-11-17 12:20:06"
---
# System Capability Adaptation

After a game is ported to HarmonyOS, the original system methods (such as battery, vibrator, and network) of the game may not be supported on the HarmonyOS platform because HarmonyOS is a brand-new system. Therefore, you need to replace and adapt the methods based on the actual usage of the game, and integrate application services to implement functions such as player sign-in and payment. Official documents provide corresponding samples. This section mainly describes the following two points involved in the integration process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/-Eh5tz9rR5e7wkgJcRDNKg/en-us_image_0000002348454112.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B60D6371524225579AF165DAEEDE10480DDD38548A149156D31E7687A52E572)

#### Interaction Between C++ and ArkTS

The following figure shows the principles for the game service logic to call APIs of HarmonyOS 5.0 or later.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/yCyO4DFAT3qKkhtPweV3Ag/en-us_image_0000002348454108.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=6BDE165BE94ECAB3A68EC51EA414CD28C58A6CD682E07B8AF3AC02424C441FEE)

Currently, HarmonyOS 5.0 and later versions provide the following two types of system APIs:

- HarmonyOS native APIs: When replacing related capabilities, you can directly use C/C++ to call APIs of HarmonyOS 5.0 or later. For details about the native APIs, please refer to Native API Reference.
- HarmonyOS ArkTS APIs: When replacing related capabilities, you need to use the Node-API framework to call C/C++ and JS code. For details about the ArkTS APIs, please refer to ArkTS API Reference.

This section describes how to use the NAPI framework to implement cross-language calling between C/C++ and JS when using ArkTS APIs. Currently, it is recommended that you use the open-source [Alpha Kernel Interacting (AKI) development framework](https://gitee.com/openharmony-sig/aki) for the NAPI framework. This framework supports simplified syntactic sugar, allowing for seamless cross-language calling between JS and C/C++ with just one line of code.

#### Example of Calling ArkTS by C++

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/QweDk7SAQMqtaS5nPkHOeQ/en-us_image_0000002382174521.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C5A97628A75A3C562E42966239AB8FFE40865AC0C3F8852ACD7829124FAAD54)

The following example shows how to obtain the current language:

1. Declare the JS method.
  ```
  // DeviceUtils.ts:
  import i18n from '@ohos.i18n';
  
  export class DeviceUtils{
      static getSystemLanguage(): string {
          return i18n.System.getSystemLanguage();
      }
  }
  ```
2. Register the JS method. (This method will be registered with the Worker thread when the game is started.)
  ```
  // CocosWorker.ts:
  ...
  NapiHelper.registerFunctions(napiContext.registerFunction);
  ...
  
  // NapiHelper.ts:
  import { DeviceUtils } from '/system/device/DeviceUtils'
  export class NapiHelper{
      static registerFunctions(registerFunc : Function) {
          NapiHelper.registerDeviceUtils(registerFunc);
      }
      private static registerDeviceUtils(registerFunc : Function){
          registerFunc('DeviceUtils.getSystemLanguage', DeviceUtils.getSystemLanguage);
      }
  }
  ```
3. Call the JS method by C++.
  ```
  // CCApplication-ohos.cpp:
  #include "napi/helper/NapiHelper.h"
  
  const char * Application::getCurrentLanguageCode() {
      static char code[3]={0};
      std::string systemLanguage = JSFunction::getFunction("DeviceUtils.getSystemLanguage").invoke<std::string>();
      strncpy(code, systemLanguage.c_str(), 2);
      code[2]='\0';
      return code;
  }
  ```

#### Example of Calling C++ by JS

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/kFI8KqKWQoe6BtOQIeZKAQ/en-us_image_0000002348294336.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=902D7DE0079C68F6A2BE71CFF5AED35335FF11B5BD8EE05FB70373BAC71A3A57)

The following uses the **editbox** callback function as an example:

1. Register the C++ method with the NAPI and expose it to JS.
  ```
  // InputNapi.cpp:
  napi_value InputNapi::editBoxOnFocusCB(napi_env env, napi_callback_info info) {
      ...
  }
  ...
  
  // plugin_manager.cpp:
  OHOS_LOGD("NapiManager::GetContext INPUT_NAPI");
  napi_property_descriptor desc[] = {
      DECLARE_NAPI_FUNCTION("editBoxOnFocusCB", InputNapi::editBoxOnFocusCB)
      };
  NAPI_CALL(env, napi_define_properties(env, exports, sizeof(desc) / sizeof(desc[0]), desc));
  ...
  ```
2. Call the C++ method by JS.
  ```
  // CocosWorker.ts:
  ...
  const inputNapi: nativeRender.CPPFunctions = nativeRender.getContext(ContextType.INPUT_NAPI);
  ...
  workerPort.onmessage = function(e) : void {
      let data = e.data:
      switch(data.type) {
          case "editBoxOnFocus":
              inputNapi.editBoxOnFocusCB(data.viewTag);
              break;
          ...
  ```

#### Thread Model Description

The current HarmonyOS thread model features inter-thread isolation and no memory sharing. As a result, the basic modules and services developed at the Ark layer need to be designed in single-thread mode. This involves scenarios such as cross-thread API calls, data access, and thread switching.

The following uses the calling of the application service sign-in initialization API as an example to describe how to call system methods that can be executed only in the UI thread and how to return the UI thread result to the child thread. For details about the thread principles, please refer to [@ohos.worker (Starting the Worker)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-worker).

#### Method of Calling the UI Thread in a Worker Thread

- When the game is launched, the Worker thread in the corresponding TS code is initialized.
  ```
  // CocosWorker.ts:
  ...
  workerPort.onmessage = function(e) : void {
      let data = e.data:
      switch(data.type) {
          case "onXCload":
              LoginSDK.init(workerPort);
              ...
          ...
  
  // SDKManager.ts:
  export class LoginSDK {
      ...
      static init(workerPort: ThreadWorkerGlobalScope) : void {
          LoginSDK.workerPort= workerPort;
      }
      ...
  }
  ```
- The Worker thread sends a message to the UI thread.
  ```
  // SDKManager.ts:
  ...
  static loginInit(): string {
      LoginSDK.workerPort.postMessage({
          'module': LoginSDK.MODULE_NAME, 'function': 'loginInit', 'viewTag': "1"
      });
      ...
  }
  ```
- The UI thread receives and processes the message.
  ```
  // Index.ets:
  ...
  .onLoad((context) => {
      ...
      cocosWorker.onmessage = async (event: MessageEvents) => {
         let eventData: EventData = event.data;
         switch (eventData.module) {
              case 'LoginSDK':
                  let result: string;
                  try {
                      result = await sdkManagerMsg.handlePullSDK(eventData as EventData);
                  } catch(e) {
                      ...
                  }
                  ...
  // SDKManagerMsg.ts:
  ...
  async handlePullSDK(eventData: EventData): Promise<string> {
      let context: common.UIAbilityContext = GlobalContext.loadGlobalThis(GlobalContextConstants.COCOS2DX_ABILITY_CONTEXT);
      switch (eventData.function) {
        case "loginInit":
          return await this.handleLoginInit(context);
        ...
       }
  }
  ```

#### Method of Returning the UI Thread Result to the Worker Thread

- After the sign-in initialization result is returned, the Worker thread needs to be notified to execute the callback function at the native layer.
  ```
  // Index.ets:
  ...
  .onLoad((context) => {
      ...
      cocosWorker.onmessage = async (event: MessageEvents) => {
          let eventData: EventData = event.data;
         switch (eventData.module) {
              case 'LoginSDK':
                  ...
              if (result != null || result != undefined) {
                    try{
                      cocosWorker.postMessage({type:"syncLoginSDKResult", data: result});
                    }catch (e){
                      ...
                    }
              }
              ...
  ```
- The Worker thread receives and processes the message.
  ```
  // CocosWorker.ts:
  ...
  workerPort.onmessage = function(e) : void {
      let data = e.data;
      switch(data.typd) {
          case "syncLoginSDKResult":
              loginSDKNapi.syncLoginSDKResult(data.data);
              break;
          ...
  ```
