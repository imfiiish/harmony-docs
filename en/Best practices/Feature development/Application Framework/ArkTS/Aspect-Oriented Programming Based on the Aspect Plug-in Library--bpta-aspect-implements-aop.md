---
title: "Aspect-Oriented Programming Based on the Aspect Plug-in Library"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-aspect-implements-aop
fileName: bpta-aspect-implements-aop
lang: en
section: "Best practices > Feature development > Application Framework > ArkTS"
updated: "2026-11-23 13:48:50"
---
# Aspect-Oriented Programming Based on the Aspect Plug-in Library

#### Overview

[Aspect](https://gitcode.com/CPF-ApplicationTPC/aspect/blob/master/README.md) is an aspect-oriented programming (AOP) plug-in library for HarmonyOS app projects. It allows developers to enhance code without modifying core service code. In actual development, you can use Aspect to modularly implement common features such as lifecycle function instrumentation, event listening, and API call replacement. This topic describes the best practices of the Aspect plug-ins in various development scenarios. For details about how to install and configure the Aspect plug-ins and get started quickly, see the [guide for Aspect quick start](https://gitcode.com/CPF-ApplicationTPC/aspect/blob/master/README.md#quick-start).

The bottom layer of the Aspect plug-in library encapsulates the

AbcKit

bytecode tool library, helping you reduce the focus on bytecode search and detail modification and improve instrumentation development efficiency. The plug-in library has the following features:

- Decorators: mark custom aspect classes and methods and configure instrumentation tasks to implement bytecode instrumentation.
- Instrumentation at method definition sites: supports pre- and post-instrumentation at method definition sites.
- Instrumentation at API call sites: supports pre-, post-, and replacement instrumentation at API call sites.
- Instrumentation for UI component interaction events: supports pre- and post-instrumentation of callback functions for UI component interaction events.
- Instrumentation for API asynchronous callback: supports pre-, post-, and replacement instrumentation of API asynchronous callback functions.

Before getting started, you are advised to understand the basics of HarmonyOS app development and prepare the HarmonyOS development environment and project.

This topic covers the following content:

- Development Procedure: describes the development procedure applicable to all scenarios.
- Aspect Class Development in Different Scenarios: describes how to use the Aspect plug-ins in different scenarios.
  - Code Insertion to Lifecycle Functions of ArkUI Components
  - Privacy API Call Monitoring
  - Enhanced Replacement at API Call Sites
  - Replacement for the Callback Function of the Promise.then API
  - Listening for UI Component Events

#### Development Procedure

To use the Aspect plug-ins to perform instrumentation on a HarmonyOS project, you need to write and register aspect classes. The writing of aspect classes varies slightly depending on the scenario, which will be described in detail in [Aspect Class Development for Different Application Scenarios](#section7558828115214).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/Y9_bOZwIQcmkYi_ZKV1cVw/en-us_image_0000002795565152.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=9681EDDF7EADF95FBA7E796AE6C2B2EF5E2C65E83A4B078229907F2278E921E8)

#### Writing an Aspect Class

The aspect class can be written in the module of the project source code or in another custom module. In this example, the aspect classes are written in a custom

MyAspect

module.

```
.
├──entry/src/main/ets                 // Entry module
│  └──... 
├──MyAspect/src/main/ets              // MyAspect module
│  ├──aop                             // Implementation of various AOP logic
│  │  ├──call 
│  │  │  └──MyCallAspect.ets          // Aspect of the method call site
│  │  ├──callback 
│  │  │  └──MyCallbackAspect.ets      // Aspect of the Promise.then callback
│  │  ├──definition 
│  │  │  └──MyDefinitionAspect.ets    // Aspect of the method definition site
│  │  └──eventcallback 
│  │     └──MyEventCallbackAspect.ets // Aspect of the event callback
│  └──AspectRegistryUtil.ets          // Aspect registration utility
├──aspect.json                        // Aspect configuration file
├──...
└──README.md
```

#### Registering the Aspect Class

After writing an aspect class, you must register it to take effect. This is because during the compilation and build process of the source code, if the file (the aspect class declared here) is not referenced, the compiler's optimization operations will result in the bytecode not containing the file's content.

The registration procedure is as follows:

1. Add **AspectRegistryUtil.ets** to the same module as the aspect class file.
2. Define an **aspectRegister()** function in **AspectRegistryUtil.ets**.
3. In **aspectRegister()**, use **AspectRegistry.register()** to register the aspect class.
  ```
  // Step 1: Create file MyAspect/src/main/ets/AspectRegistryUtil.ets
  import { AspectRegistry } from '@hadss/aspect';
  import { MyCallAspect } from './aop/call/MyCallAspect';
  import { MyCallbackAspect } from './aop/callback/MyCallbackAspect';
  import { MyDefinitionAspect } from './aop/definition/MyDefinitionAspect';
  import { MyEventCallbackAspect } from './aop/eventcallback/MyEventCallbackAspect';
  
  // Step 2: Declare a function aspectRegister()
  export function aspectRegister(): void {
    // Step 3: Register Aspect classes
    AspectRegistry.register(MyDefinitionAspect);
    AspectRegistry.register(MyCallAspect);
    AspectRegistry.register(MyCallbackAspect);
    AspectRegistry.register(MyEventCallbackAspect);
  }
  ```
4. Import **aspectRegister()** to **EntryAbility.ets** of the target module and call it in **onCreate()**.
  This ensures that the aspect classes that are not referenced during compilation and build can be compiled into the bytecode file.
  ```
  onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
    aspectRegister(); // Step 4: call aspectRegister
    try {
      this.context.getApplicationContext().setColorMode(ConfigurationConstant.ColorMode.COLOR_MODE_NOT_SET);
    } catch (err) {
      Logger.error(TAG, `Failed to set colorMode. Cause: ${JSON.stringify(err)}`);
    }
    HMRouterMgr.init({ context: this.context });
    Logger.info(TAG, 'Ability onCreate');
  }
  ```
5. Configure **aspect.json** in the root directory of the project. If the file does not exist, create it manually.
  ```
  . 
  ├──... 
  ├──build-profile.json5 
  ├──oh-package.json5 
  └──aspect.json
  ```
  The **key** value is the name of the target module to be instrumented (usually the entry or HSP module), and the **value** value is the list of aspect class paths.
  ```
  { 
    "entry": [ 
      "MyAspect/src/main/ets/aop" 
    ] 
  }
  ```

#### Aspect Class Development for Different Application Scenarios

#### Code Insertion to Lifecycle Functions of ArkUI Components

**Scenario**

You can insert the call of an aspect method at the definition site of the target method. For example, perform pre-instrumentation for the lifecycle function **aboutToAppear()** of the custom component **CompA**. After the instrumentation, the **MyDefinitionAspect.addBefore(joinPoint)** call statement is inserted before the first line of the **aboutToAppear()** method body.

The following is an example of the ArkTS source code for the definition site:

```
@Component
struct CompA {
  @StorageLink('logList') logList: string[] = [];

  aboutToAppear(): void {
    // Aspect will insert here: MyDefinitionAspect.addBefore(joinPoint)
    this.logList.push(ResourceUtil.getFormatString(this.getUIContext(), $r('app.string.card_definition_aboutToAppear'),
      TimeUtil.getNowWithHMS()));
  }

  build() {
    Column() {
      Button(`CompA`)
        .attributeModifier(new ButtonStyles());
    };
  }
}
```

**How to develop**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/GbxhRCWAQ-yWgR83O4ueDQ/en-us_image_0000002823965203.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=D14E32E2F4179DCCFD846F040375CBCB619EF021FEDEC054C9C9E1C763E93DEC)

1. Define the **MyDefinitionAspect** class and add the **@Aspect** decorator to mark it as an aspect class.
2. Define the **addBefore()** method in the aspect class **MyDefinitionAspect** and use **@Before** to mark it as an aspect function to be inserted in pre-instrumentation.
3. Set the input parameters of the decorator so that the aspect logic can be inserted into the first line of the target API method body.
  The input parameter settings of the decorator are as follows:
  - insertType: Set it to InsertType.DEFINITION, indicating that the aspect insertion type is a definition site.
  - scan: Set the scanning scope of the definition site, including the module, path, class, and method.
  The code is as follows:
  ```
  @Before({
    insertType: InsertType.DEFINITION,
    scan: {
      module: 'entry',
      path: 'src/main/ets/pages/definition/DefinitionBefore',
      className: 'CompA',
      methodName: 'aboutToAppear'
    }
  })
  static addBefore(joinPoint: JoinPoint): void {
    let logList: string[] = AppStorage.get<Array<string>>('logList') ?? [];
    logList.push(ResourceUtil.getFormatStringWithoutContext($r('app.string.card_definition_before'),
      TimeUtil.getNowWithHMS()));
    logList.push(ResourceUtil.getFormatStringWithoutContext($r('app.string.card_location_params_list'),
      joinPoint?.className ?? '', joinPoint.moduleName ?? ''));
    MyDefinitionAspect.logListLink = AppStorage.link('logList');
    MyDefinitionAspect.logListLink.set(logList);
  }
  ```

#### Privacy API Call Monitoring

**Scenario**

You can insert the call of an aspect method at the call site of the target API. For example, perform pre-instrumentation on the call site of the privacy API **geoLocationManager.getCurrentLocation()** to monitor the call of location information. After the instrumentation, **MyCallAspect.addBefore(joinPoint)** is inserted before the code line that calls the API.

The following is an example of the ArkTS source code for the call site:

```
getLocation(): void {
  const request: geoLocationManager.SingleLocationRequest = {
    locatingPriority: geoLocationManager.LocatingPriority.PRIORITY_LOCATING_SPEED,
    locatingTimeoutMs: CommonConstants.LOCATING_TIMEOUT_MS
  };
  this.logList.push(ResourceUtil.getFormatString(this.getUIContext(), $r('app.string.card_location_start'),
    TimeUtil.getNowWithHMS()));
  // Aspect will insert here: MyCallAspect.addBefore(joinPoint)
  geoLocationManager.getCurrentLocation(request).then((location: geoLocationManager.Location) => {
    this.longitude = location.longitude;
    this.latitude = location.latitude;
    this.logList.push(ResourceUtil.getFormatString(this.getUIContext(), $r('app.string.card_location_then'),
      TimeUtil.getNowWithHMS()));
  }).catch((err: BusinessError) => {
    Logger.error(TAG, `getLocation failed, code: ${err.code}, message: ${err.message}`);
    LocationErrorUtil.locationFailedAlert(this.getUIContext(), err.code);
  });
  this.logList.push(ResourceUtil.getFormatString(this.getUIContext(), $r('app.string.card_location_end'),
    TimeUtil.getNowWithHMS()));
}
```

**How to develop**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/kBCi2P02QHWeDq_WolEwZQ/en-us_image_0000002824005187.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DF50674C3FCCB5A72206B10CE144CF3AEE488A3248B0DA6DCB9F53BB6131EF0)

1. Define the **MyCallAspect** class and add the **@Aspect** decorator to mark it as an aspect class.
2. Define the **addBefore()** method in the aspect class **MyCallAspect** and use **@Before** to mark it as an aspect method to be inserted in pre-instrumentation.
3. Set the input parameters of the decorator so that the aspect logic can be inserted before the code line that calls the target API.
  The input parameter settings of the decorator are as follows:
  - insertType: Set it to InsertType.CALL, indicating that the aspect insertion type is a call site.
  - scan: Set the scanning scope of the call site, including the module and path.
  - api: Set the target API, including the module, import name, and method name.
  The code is as follows:
  ```
  @Before({
    insertType: InsertType.CALL,
    scan: {
      module: 'entry',
      path: 'src/main/ets/pages/call/CallBefore',
    },
    api: {
      module: '@ohos:geoLocationManager',
      importName: 'geoLocationManager',
      functionName: 'getCurrentLocation',
    }
  })
  static addBefore(joinPoint: JoinPoint): void {
    let logList: string[] = AppStorage.get<Array<string>>('logList') ?? [];
    logList.push(ResourceUtil.getFormatStringWithoutContext($r('app.string.card_location_before'),
      TimeUtil.getNowWithHMS()));
    logList.push(ResourceUtil.getFormatStringWithoutContext($r('app.string.card_location_params_list'),
      joinPoint?.className ?? '', joinPoint.moduleName ?? ''));
    MyCallAspect.logListLink = AppStorage.link('logList');
    MyCallAspect.logListLink.set(logList);
  }
  ```

#### Enhanced Replacement at API Call Sites

**Scenario**

You can replace the target API with an aspect method based on the original API call site as a join point without modifying the service code.

For example, replace **geoLocationManager.getCurrentLocation()** in the **getLocation()** method of the **CallbackReplacePage** class. After the replacement, the code of the **geoLocationManager.getCurrentLocation()** method is replaced with that of the **MyCallAspect.replaceGetLocation()** method.

The following is an example of the ArkTS source code for the call site:

```
getLocationAddress(): void {
  this.logList.push(ResourceUtil.getFormatString(this.getUIContext(), $r('app.string.card_location_start'),
    TimeUtil.getNowWithHMS()));
  // Aspect will replace: entire statement geoLocationManager.getCurrentLocation
  // with MyCallAspect.replaceGet(this.request)
  geoLocationManager.getCurrentLocation(this.request).then((location: geoLocationManager.Location) => {
    this.longitude = location.longitude;
    this.latitude = location.latitude;
    this.logList.push(ResourceUtil.getFormatString(this.getUIContext(), $r('app.string.card_location_then'),
      TimeUtil.getNowWithHMS()));
  }).catch((err: BusinessError) => {
    Logger.error(TAG, `getLocationAddress failed, code: ${err.code}, message: ${err.message}`);
    LocationErrorUtil.locationFailedAlert(this.getUIContext(), err.code);
  });
  this.logList.push(ResourceUtil.getFormatString(this.getUIContext(), $r('app.string.card_location_end'),
    TimeUtil.getNowWithHMS()));
}
```

**How to develop**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/lPHv_3I2QuOGxmAOdE1yew/en-us_image_0000002824005193.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=CFAEC652ACF5A93601FF81578185D66E8542B3E9F6FF5CD52C5811A9DD780C0E)

1. Define the **MyCallAspect** class and add the **@Aspect** decorator to mark it as an aspect class.
2. Define the **replaceGetLocation()** method in the aspect class **MyCallAspect** and use **@Replace** to mark it as an aspect method to be inserted in replacement instrumentation.
  The parameters and return types of the aspect method must be the same as those of the target method.
3. Set the input parameters of the decorator so that the target API call can be replaced with the aspect method.
  The input parameter settings of the decorator are as follows:
  - insertType: Set it to InsertType.CALL, indicating that the aspect insertion type is a call site.
  - scan: Set the scanning scope of the call site, including the module and path.
  - api: Set the target API, including the module, import name, and method name.
  The code is as follows:
  ```
  @Replace({
    insertType: InsertType.CALL,
    scan: {
      module: 'entry',
      path: 'src/main/ets/pages/call/CallReplace',
    },
    api: {
      module: '@ohos:geoLocationManager',
      importName: 'geoLocationManager',
      functionName: 'getCurrentLocation',
    }
  })
  static async replaceGetLocation(request?: geoLocationManager.CurrentLocationRequest
    | geoLocationManager.SingleLocationRequest): Promise<geoLocationManager.Location> {
    let logList: string[] = AppStorage.get<Array<string>>('logList') ?? [];
    logList.push(ResourceUtil.getFormatStringWithoutContext($r('app.string.card_location_replace'),
      TimeUtil.getNowWithHMS(), 31.2304, 121.4737));
    // Return sample data
    return Promise.resolve({
      longitude: 121.4737,
      latitude: 31.2304,
      altitude: 5.0,
      accuracy: 10.0,
      timeStamp: new Date().getTime(),
      direction: 0,
      speed: 0
    } as geoLocationManager.Location);
  }
  ```

#### Replacement for the Callback Function of the Promise.then API

**Scenario**

You can replace the **then()** or **catch()** callback function that is asynchronously invoked by the **Promise** object with an aspect method. For example, perform replacement instrumentation on **then()** in **geoLocationManager.getCurrentLocation()**. After the instrumentation, the code logic of the callback function is replaced with that of **MyCallbackAspect.getAddress()**.

The following is an example of the ArkTS source code:

```
getLocation(): void {
  // Aspect will replace: entire statement in getCurrentLocation.then() with MyCallbackAspect.getAddress(location)
  geoLocationManager.getCurrentLocation(this.request).then((location: geoLocationManager.Location) => {
    this.longitude = location.longitude;
    this.latitude = location.latitude;
    this.logList.push(ResourceUtil.getFormatString(this.getUIContext(), $r('app.string.card_location_get'),
      TimeUtil.getNowWithHMS()));
  }).catch((err: BusinessError) => {
    Logger.error(TAG, `getLocationAddress failed, code: ${err.code}, message: ${err.message}`);
    LocationErrorUtil.locationFailedAlert(this.getUIContext(), err.code);
  });
}
```

**How to develop**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/jR0X9P1zStugZHUIFRo2tw/en-us_image_0000002824005185.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=8664EFEE716FD2D764C4036EF5161773E250C4AE214015FFB61C9DA7AB239437)

1. Define the **MyCallbackAspect** class and add the **@Aspect** decorator to mark it as an aspect class.
2. Define the **getAddress()** method in the aspect class **MyCallbackAspect** and use **@Replace** to mark it as an aspect method to be inserted in replacement instrumentation.
  The parameters and return types of the aspect method must be the same as those of the target method.
3. Set the input parameters of the decorator so that the target asynchronous callback function can be replaced with the aspect method.
  The input parameter settings of the decorator are as follows:
  - insertType: Set it to InsertType.CALLBACK, indicating that the aspect insertion type is an asynchronous callback function.
  - scan: Set the scanning scope of the asynchronous callback function, including the module and path.
  - api: Set the target API, including the module, import name, and method name.
  The code is as follows:
  ```
  @Replace({
    insertType: InsertType.CALLBACK,
    scan: {
      module: 'entry',
      path: 'src/main/ets/pages/callback/CallbackReplace',
    },
    api: {
      module: '@ohos:geoLocationManager',
      importName: 'geoLocationManager',
      functionName: 'getCurrentLocation.then',
    }
  })
  static getAddress(location: geoLocationManager.Location): void {
    let logList: string[] = AppStorage.get<Array<string>>('logList') ?? [];
    logList.push(ResourceUtil.getFormatStringWithoutContext($r('app.string.card_location_callback_replace'),
      TimeUtil.getNowWithHMS()));
    try {
      const reverseGeocodeRequest: geoLocationManager.ReverseGeoCodeRequest = {
        latitude: location.latitude,
        longitude: location.longitude,
        maxItems: 1
      };
      geoLocationManager.getAddressesFromLocation(reverseGeocodeRequest, (err, data) => {
        if (data) {
          const address: string = data[FIRST_RESULT_INDEX]?.placeName || '';
          logList.push(ResourceUtil.getFormatStringWithoutContext($r('app.string.card_location_callback_replace_address'),
            address));
        } else {
          hilog.error(HILOG_DOMAIN, 'MyAspect',
            `getAddressesFromLocation failed, code: ${err?.code}, message: ${err?.message}`);
        }
      });
    } catch (error) {
      hilog.error(HILOG_DOMAIN, 'MyAspect', `getAddress failed, code: ${error.code}, message: ${error.message}`);
    }
  }
  ```

#### Listening for UI Component Events

**Scenario**

You can insert the call of an aspect method into the event callback function (for example, **onClick()** or **onTouch()**) of an ArkUI-based component (for example, **Button** or **Text**).

For example, perform pre-instrumentation on the **onClick()** event of the **Button** component of the **EventCallbackBeforePage** class, which is equivalent to inserting **MyEventCallbackAspect.addBefore(JoinPoint)** into the first line of the **onClick()** callback function.

The ArkTS source code is as follows:

```
Button($r('app.string.event_onclick'))
  .attributeModifier(new ButtonStyles())
  .onClick(() => {
    // Aspect will insert here: MyEventCallbackAspect.addBefore(joinPoint)
    this.logList.push(ResourceUtil.getFormatString(this.getUIContext(), $r('app.string.card_callback_click'),
      TimeUtil.getNowWithHMS()));
  });
```

**How to develop**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/ifHM02jZT5eLIC4zt23jjA/en-us_image_0000002795565154.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=12707A3431B6D7B0A5B802EBC01E8DB02C4759691B5F613670AD70322899095D)

1. Define the **MyEventCallbackAspect** class and add the **@Aspect** decorator to mark it as an aspect class.
2. Define the **addBefore()** method in the aspect class **MyEventCallbackAspect** and use **@Before** to mark it as an aspect method to be inserted in pre-instrumentation. The aspect method is the actual service code to be listened to.
3. Set the input parameters of the decorator so that the aspect logic can be inserted before the code line that calls the target API.
  The input parameter settings of the decorator are as follows:
  - insertType: Set it to InsertType.EVENT_CALLBACK, indicating that the aspect insertion type is an event callback.
  - scan: Set the scanning scope of the call site, including the module and path.
  - event: Set the target event, including the component name and event name.
  The code is as follows:
  ```
  @Before({
    insertType: InsertType.EVENT_CALLBACK,
    scan: {
      module: 'entry',
      path: 'src/main/ets/pages/eventcallback/EventCallbackBefore',
    },
    event: {
      component: 'Button',
      eventFunction: 'onClick',
    }
  })
  static addBefore(joinPoint: JoinPoint): void {
    let logList: string[] = AppStorage.get<Array<string>>('logList') ?? [];
    logList.push(ResourceUtil.getFormatStringWithoutContext($r('app.string.card_event_callback_before'),
      TimeUtil.getNowWithHMS()));
    logList.push(ResourceUtil.getFormatStringWithoutContext($r('app.string.card_location_params_list'),
      joinPoint?.className ?? '', joinPoint.moduleName ?? ''));
    MyEventCallbackAspect.logListLink = AppStorage.link('logList');
    MyEventCallbackAspect.logListLink.set(logList);
  }
  ```

#### Summary

This topic describes how to use the Aspect plug-in library to implement bytecode instrumentation in different scenarios by writing and registering aspect classes. The core is to write aspect classes and methods based on the requirements of different scenarios and set the corresponding decorator input parameters. For details about how to use the Aspect plug-in library, see the following documents:

- Decorator Usage Guide
- FAQs
- Get Join Point Context Information

#### Sample Code

[Aspect-Oriented Programming Based on the Aspect Plug-in Library](https://gitcode.com/HarmonyOS_Samples/aspect/blob/master/README.en.md)
