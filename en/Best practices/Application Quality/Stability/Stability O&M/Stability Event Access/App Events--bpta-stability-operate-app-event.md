---
title: "App Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-operate-app-event
fileName: bpta-stability-operate-app-event
lang: en
section: "Best practices > Application Quality > Stability  > Stability O&M > Stability Event Access"
updated: "2026-11-23 13:53:34"
---
# App Events

#### Overview

HiAppEvent is an event logging mechanism provided at the system level. It allows apps to record fault, statistical, security, and behavior events that occur during app running. This helps you locate faults and analyze app running status, facilitating further analysis of the number of visits, daily active users, user operation habits, and other key factors that affect user experience.

This topic describes how to subscribe to subscribe to and trigger app events using HiAppEvent.

#### Subscribing to App Events (ArkTS)

HiAppEvent provides APIs for subscribing to app events locally.

#### API Description

For details about how to use the API (such as parameter usage restrictions and value ranges), see [@ohos.hiviewdfx.hiAppEvent (Application Event Logging)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent).

**APIs for watcher management**

| API | Description |
| --- | --- |
| addWatcher(watcher: Watcher): AppEventPackageHolder | Adds a watcher to listen for app events. |
| removeWatcher(watcher: Watcher): void | Removes a watcher to unsubscribe from app events. |

**APIs for app event logging**

| API | Description |
| --- | --- |
| write(info: AppEventInfo, callback: AsyncCallback<void>): void | Logs app events in asynchronous mode. This API uses an asynchronous callback to return the result. |
| write(info: AppEventInfo): Promise<void> | Logs app events in asynchronous mode. This API uses a promise to return the result. |

#### How to Develop

The following describes how to log and subscribe to button onclick events.

1. Create an ArkTS application project. In the **entry/src/main/ets/entryability/EntryAbility.ets** file, import the dependent modules.
  ```
  import { hiAppEvent, hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. In the **entry/src/main/ets/entryability/EntryAbility.ets** file, add a watcher in **onCreate()** to subscribe to button onclick events. The sample code is as follows:
  ```
  hiAppEvent.addWatcher({
    // Developers can customize observer names, and the system will use these names to identify different observers.
    name: "watcher1",
    appEventFilters: [{ domain: "button" }],
    triggerCondition: { row: 1 },
     onTrigger: (curRow: number, curSize: number, holder: hiAppEvent.AppEventPackageHolder) => {
      if (holder == null) {
        hilog.error(0x0000, 'testTag', "HiAppEvent holder is null");
        return;
      }
      hilog.info(0x0000, 'testTag', `HiAppEvent onTrigger: curRow=%{public}d, curSize=%{public}d`, curRow, curSize);
      let eventPkg: hiAppEvent.AppEventPackage | null = null;
      let maxRetry = 10; 
      while (maxRetry-- > 0 && (eventPkg = holder.takeNext()) != null){
        hilog.info(0x0000, 'testTag', `HiAppEvent eventPkg.packageId=%{public}d`, eventPkg.packageId);
        hilog.info(0x0000, 'testTag', `HiAppEvent eventPkg.row=%{public}d`, eventPkg.row);
        hilog.info(0x0000, 'testTag', `HiAppEvent eventPkg.size=%{public}d`, eventPkg.size);
        for (const eventInfo of eventPkg.data) {
          hilog.info(0x0000, 'testTag', `HiAppEvent eventPkg.info=%{public}s`, eventInfo);
        }
      }
    }
  });
  ```
3. In the **entry/src/main/ets/pages/Index.ets** file, import the dependent modules.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hiAppEvent, hilog } from '@kit.PerformanceAnalysisKit';
  ```
4. In the **entry/src/main/ets/pages/index.ets** file, add a button with **onClick()** to enable an event to be logged when the button is clicked. The sample code is as follows:
  ```
  Button("writeTest").onClick(() => {
    let eventParams: Record<string, number> = { 'clickTime': 100 };
    let eventInfo: hiAppEvent.AppEventInfo = {
       domain: "button",
      name: "click",
      eventType: hiAppEvent.EventType.BEHAVIOR,
      params: eventParams,
    };
    hiAppEvent.write(eventInfo).then(() => {
      hilog.info(0x0000, 'testTag', `HiAppEvent success to write event`)
    }).catch((err: BusinessError) => {
      hilog.error(0x0000, 'testTag', `HiAppEvent err.code: ${err.code}, err.message: ${err.message}`)
    });
  })
  ```
5. In DevEco Studio, click the **Run** button to run the project. Then, click the **writeTest** button to trigger logging of a button onclick event.
6. View the information printed in the **Log** window. If logging of the button click event is successful, you will see a message indicating successful event logging as well as the log information specific to processing of the event logging data in the subscription callback.
  ```
  HiAppEvent success to write event
  HiAppEvent eventPkg.packageId=0
  HiAppEvent eventPkg.row=1
  HiAppEvent eventPkg.size=124
  HiAppEvent eventPkg.info={"domain_":"button","name_":"click","type_":4,"time_":1670268234523,"tz_":"+0800","pid_":3295,"tid_":3309,"click_time":100}
  ```

#### Subscribing to App Events (C/C++)

#### API Description

For details about how to use the API (such as parameter usage restrictions and value ranges), see [HiAppEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent).

**APIs for watcher management**

| API | Description |
| --- | --- |
| int OH_HiAppEvent_AddWatcher(HiAppEvent_Watcher * watcher) | Adds a watcher to listen for app events. |
| int OH_HiAppEvent_RemoveWatcher(HiAppEvent_Watcher * watcher) | Removes a watcher to unsubscribe from app events. |

**APIs for app event logging**

| API | Description |
| --- | --- |
| int OH_HiAppEvent_Write(const char * domain, const char * name, enum EventType type, const ParamList list) | Logs app events whose parameters are of the list type. |

#### How to Develop

The following describes how to log and subscribe to button onclick events.

1. Download the source code package from [JsonCpp](https://github.com/open-source-parsers/jsoncpp) and obtain the **jsoncpp.cpp**, **json.h**, and **json-forwards.h** files by following the procedure described in **Amalgamated source** in the **README** file. Create a native C++ project and import the **jsoncpp** file to the project. The directory structure is as follows:
  ```
  entry
  └── src
      └── main
          ├── cpp
          │   ├── CMakeLists.txt
          │   ├── json
          │   │   ├── json-forwards.h
          │   │   └── json.h
          │   ├── jsoncpp.cpp
          │   ├── napi_init.cpp
          │   └── types
          │       └── libentry
          │           ├── Index.d.ts
          │           └── oh-package.json5
          └── ets
              ├── entryability
              │   └── EntryAbility.ets
              └── pages
                  └── Index.ets
  ```
2. In the **CMakeLists.txt** file, add the source file and dynamic libraries.
  ```
  Add the jsoncpp.cpp file, which is used to parse the JSON strings in the subscription events.
  add_library(entry SHARED napi_init.cpp jsoncpp.cpp)
  # Add libhiappevent_ndk.z.so and libhilog_ndk.z.so (log output).
  target_link_libraries(entry PUBLIC libace_napi.z.so libhilog_ndk.z.so libhiappevent_ndk.z.so)
  ```
3. Import the dependencies to the **napi_init.cpp** file, and define **LOG_TAG**.
  ```
  #include "napi/native_api.h"
  #include "json/json.h"
  #include "hilog/log.h"
  #include "hiappevent/hiappevent.h"
  
  #undef LOG_TAG
  #define LOG_TAG "testTag"
  ```
4. Subscribe to app events.
  - OnReceive() watcher: In the napi_init.cpp file, define the methods related to OnReceive().
  ```
  static HiAppEvent_Watcher *appEventWatcher;
  
  static void OnReceive(const char *domain, const struct HiAppEvent_AppEventGroup *appEventGroups, uint32_t groupLen) {
      for (int i = 0; i < groupLen; ++i) {
          for (int j = 0; j < appEventGroups[i].infoLen; ++j) {
              OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.domain=%{public}s", appEventGroups[i].appEventInfos[j].domain);
              OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.name=%{public}s", appEventGroups[i].appEventInfos[j].name);
              OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.eventType=%{public}d", appEventGroups[i].appEventInfos[j].type);
              if (strcmp(appEventGroups[i].appEventInfos[j].domain, "button") == 0 &&
                  strcmp(appEventGroups[i].appEventInfos[j].name, "click") == 0) {
                  Json::Value params;
                  Json::Reader reader(Json::Features::strictMode());
                  if (reader.parse(appEventGroups[i].appEventInfos[j].params, params)) {
                      auto time = params["click_time"].asInt64();
                      OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.click_time=%{public}lld", time);
                  }
              }
          }
      }
  }
  
  static napi_value RegisterWatcher(napi_env env, napi_callback_info info) {
      appEventWatcher = OH_HiAppEvent_CreateWatcher("onReceiverWatcher");
      const char *names[] = {"click"};
      OH_HiAppEvent_SetAppEventFilter(appEventWatcher, "button", 0, names, 1);
      OH_HiAppEvent_SetWatcherOnReceive(appEventWatcher, OnReceive);
      OH_HiAppEvent_AddWatcher(appEventWatcher);
      return {};
  }
  ```
  - OnTrigger() watcher: In the napi_init.cpp file, define the methods related to OnTrigger().
  ```
  static HiAppEvent_Watcher *appEventWatcher;
  
  static void OnTake(const char *const *events, uint32_t eventLen) {
      Json::Reader reader(Json::Features::strictMode());
      for (int i = 0; i < eventLen; ++i) {
          OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo=%{public}s", events[i]);
          Json::Value eventInfo;
          if (reader.parse(events[i], eventInfo)) {
              auto domain = eventInfo["domain_"].asString();
              auto name = eventInfo["name_"].asString();
              auto type = eventInfo["type_"].asInt();
              OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.domain=%{public}s", domain.c_str());
              OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.name=%{public}s", name.c_str());
              OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.eventType=%{public}d", type);
              if (domain == "button" && name == "click") {
                  auto clickTime = eventInfo["click_time"].asInt64();
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.click_time=%{public}lld", clickTime);
              }
          }
      }
  }
  
  static void OnTrigger(int row, int size) {
      OH_HiAppEvent_TakeWatcherData(appEventWatcher, row, OnTake);
  }
  
  static napi_value RegisterWatcher(napi_env env, napi_callback_info info) {
      appEventWatcher = OH_HiAppEvent_CreateWatcher("onTriggerWatcher");
      const char *names[] = {"click"};
       OH_HiAppEvent_SetAppEventFilter(appEventWatcher, "button", 0, names, 1);
      OH_HiAppEvent_SetWatcherOnTrigger(appEventWatcher, OnTrigger);
      OH_HiAppEvent_SetTriggerCondition(appEventWatcher, 1, 0, 0);
      OH_HiAppEvent_AddWatcher(appEventWatcher);
      return {};
  }
  ```
5. In the **napi_init.cpp** file, add an API for logging button onclick events.
  ```
  static napi_value WriteAppEvent(napi_env env, napi_callback_info info) {
      auto params = OH_HiAppEvent_CreateParamList();
      OH_HiAppEvent_AddInt64Param(params, "click_time", time(nullptr));
      OH_HiAppEvent_Write("button", "click", EventType::BEHAVIOR, params);
      OH_HiAppEvent_DestroyParamList(params);
      return {};
  }
  ```
6. In the **napi_init.cpp** file, register **RegisterWatcher** and **WriteAppEvent** as ArkTS APIs.
  ```
  static napi_value Init(napi_env env, napi_value exports)
  {
      napi_property_descriptor desc[] = {
          {"registerWatcher", nullptr, RegisterWatcher, nullptr, nullptr, nullptr, napi_default, nullptr},
          {"writeAppEvent", nullptr, WriteAppEvent, nullptr, nullptr, nullptr, napi_default, nullptr}
      };
      napi_define_properties(env, exports, sizeof(desc) / sizeof(desc[0]), desc);
      return exports;
  }
  ```
  In the **index.d.ts** file, define the ArkTS API.
  ```
  export const registerWatcher: () => void;
  export const writeAppEvent: () => void;
  ```
7. In the **EntryAbility.ets** file, add the following API to **onCreate()**.
  ```
  import testNapi from 'libentry.so'
  
  testNapi.registerWatcher();
  ```
8. In the **Index.ets** file, add a button to trigger the button onclick event.
  ```
  import testNapi from 'libentry.so'
  
  Button("button_click").onClick(() => {
    testNapi.writeAppEvent();
  })
  ```
9. You can view the processing logs of app event data in the **Log** window.
  ```
  HiAppEvent eventInfo.domain=button
  HiAppEvent eventInfo.name=click
  HiAppEvent eventInfo.eventType=4
  HiAppEvent eventInfo.params.click_time=1502031843
  ```
10. Remove the app event watcher.
  ```
  static napi_value RemoveWatcher(napi_env env, napi_callback_info info) {
      OH_HiAppEvent_RemoveWatcher(appEventWatcher);
      return {};
  }
  ```
11. Destroy the app event watcher.
  ```
  static napi_value DestroyWatcher(napi_env env, napi_callback_info info) {
      OH_HiAppEvent_DestroyWatcher(appEventWatcher);
      appEventWatcher = nullptr;
      return {};
  }
  ```
