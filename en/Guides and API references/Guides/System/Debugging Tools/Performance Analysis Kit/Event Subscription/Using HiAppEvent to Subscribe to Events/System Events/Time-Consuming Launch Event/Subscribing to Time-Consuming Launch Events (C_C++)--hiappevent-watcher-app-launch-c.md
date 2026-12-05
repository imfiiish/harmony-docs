---
title: "Subscribing to Time-Consuming Launch Events (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-app-launch-c
fileName: hiappevent-watcher-app-launch-c
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Performance Analysis Kit > Event Subscription > Using HiAppEvent to Subscribe to Events > System Events > Time-Consuming Launch Event"
updated: "2026-12-02 11:53:34"
---
# Subscribing to Time-Consuming Launch Events (C/C++)

#### API Description

This section describes how to use the C/C++ APIs provided by HiAppEvent to subscribe to time-consuming launch events. For details, see the [HiAppEvent C API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent-h).

| API | Description |
| --- | --- |
| int OH_HiAppEvent_AddWatcher(HiAppEvent_Watcher *watcher) | Adds a watcher to listen for application events. |
| int OH_HiAppEvent_RemoveWatcher(HiAppEvent_Watcher *watcher) | Removes a watcher to unsubscribe from application events. |

#### Development Procedure

1. Obtain the **jsoncpp** file on which the sample project depends. Specifically, download the source code package from [JsonCpp](https://github.com/open-source-parsers/jsoncpp) and obtain the **jsoncpp.cpp**, **json.h**, and **json-forwards.h** files by following the procedure described in **Amalgamated source** in the **README** file.
2. Create a native C++ project and import the preceding files to the project. The directory structure is as follows:
  ```
  entry:
    src:
      main:
        cpp:
          - json:
              - json.h
              - json-forwards.h
          - types:
              libentry:
                - index.d.ts
          - CMakeLists.txt
          - napi_init.cpp
          - jsoncpp.cpp
        ets:
          - entryability:
              - EntryAbility.ets
          - pages:
              - Index.ets
  ```
3. In the **CMakeLists.txt** file, add the source file and dynamic libraries.
  ```
  # Add the **jsoncpp.cpp** file, which is used to parse the JSON strings in the subscription events.
  add_library(entry SHARED napi_init.cpp jsoncpp.cpp)
  # Add libhiappevent_ndk.z.so and libhilog_ndk.z.so (log output).
  target_link_libraries(entry PUBLIC libace_napi.z.so libhilog_ndk.z.so libhiappevent_ndk.z.so)
  ```
4. In the **napi_init.cpp** file, import the dependency files and define **LOG_TAG**.
  ```
  #include "napi/native_api.h"
  #include "json/json.h"
  #include "hilog/log.h"
  #include "hiappevent/hiappevent.h"
  
  #undef LOG_TAG
  #define LOG_TAG "testTag"
  ```
5. Subscribe to system events.
  - In the napi_init.cpp file, define the onReceive observer as follows:
  ```
  static void OnReceive(const char *domain, const struct HiAppEvent_AppEventGroup *appEventGroups, uint32_t groupLen)
  {
      for (int i = 0; i < groupLen; ++i) {
          for (int j = 0; j < appEventGroups[i].infoLen; ++j) {
              OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.WatcherType=OnReceive");
              OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.domain=%{public}s", appEventGroups[i].appEventInfos[j].domain);
              OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.name=%{public}s", appEventGroups[i].appEventInfos[j].name);
              OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.eventType=%{public}d", appEventGroups[i].appEventInfos[j].type);
              if (strcmp(appEventGroups[i].appEventInfos[j].domain, DOMAIN_OS) != 0 || strcmp(appEventGroups[i].appEventInfos[j].name, EVENT_APP_LAUNCH) != 0) {
                  continue;
              }
              Json::Value params;
              Json::Reader reader(Json::Features::strictMode());
              if (reader.parse(appEventGroups[i].appEventInfos[j].params, params)) {
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.time=%{public}lld", params["time"].asInt64());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.bundle_version=%{public}s", params["bundle_version"].asString().c_str());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.bundle_name=%{public}s", params["bundle_name"].asString().c_str());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.process_name=%{public}s", params["process_name"].asString().c_str());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.start_type=%{public}d", params["start_type"].asInt());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.icon_input_time=%{public}lld", params["icon_input_time"].asInt64());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.animation_finish_time=%{public}d", params["animation_finish_time"].asInt());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.extend_time=%{public}d", params["extend_time"].asInt());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.response_latency=%{public}d", params["response_latency"].asInt());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.laun_to_start_ability_dur=%{public}d", params["laun_to_start_ability_dur"].asInt());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.startability_processstart_dur=%{public}d", params["startability_processstart_dur"].asInt());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.processstart_to_appattach_dur=%{public}d", params["processstart_to_appattach_dur"].asInt());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.appattach_to_appforeground_dur=%{public}d", params["appattach_to_appforeground_dur"].asInt());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.startability_appforeground_dur=%{public}d", params["startability_appforeground_dur"].asInt());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.appforegr_abilityonforegr_dur=%{public}d", params["appforegr_abilityonforegr_dur"].asInt());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.abilityonforeg_startwindow_dur=%{public}d", params["abilityonforeg_startwindow_dur"].asInt());
              }
          }
      }
  }
  
  // Define a variable to cache the pointer to the created watcher.
  static HiAppEvent_Watcher *systemEventWatcherR;
  
  static napi_value RegisterWatcherReceive(napi_env env, napi_callback_info info)
  {
      // Set the watcher name. The system identifies different watchers based on their names.
      systemEventWatcherR = OH_HiAppEvent_CreateWatcher("AppLaunchWatcherR");
      // Set the name of the event to be subscribed to EVENT_APP_LAUNCH, that is, the time-consuming launch event.
      const char *names[] = {EVENT_APP_LAUNCH};
      // Add the events to watch, for example, system events.
      OH_HiAppEvent_SetAppEventFilter(systemEventWatcherR, DOMAIN_OS, 0, names, 1);
      // Set the implemented callback. After receiving the event, the watcher immediately triggers the OnReceive callback.
      OH_HiAppEvent_SetWatcherOnReceive(systemEventWatcherR, OnReceive);
      // Add a watcher to listen for the specified event.
      OH_HiAppEvent_AddWatcher(systemEventWatcherR);
      return {};
  }
  ```
  - For the observer of the onTrigger type, define the observer in the napi_init.cpp file as follows:
  ```
  // Implement the callback function used to return the listened events. The content pointed to by the events pointer is valid only in this function.
  static void OnTake(const char *const *events, uint32_t eventLen)
  {
      Json::Reader reader(Json::Features::strictMode());
      Json::FastWriter writer;
      for (int i = 0; i < eventLen; ++i) {
          Json::Value eventInfo;
          if (reader.parse(events[i], eventInfo)) {
              auto domain = eventInfo["domain_"].asString();
              auto name = eventInfo["name_"].asString();
              auto type = eventInfo["type_"].asInt();
              OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.WatcherType=OnTrigger");
              OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.domain=%{public}s", domain.c_str());
              OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.name=%{public}s", name.c_str());
              OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.eventType=%{public}d", type);
              if (domain == DOMAIN_OS && name == EVENT_APP_LAUNCH) {
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.time=%{public}lld", eventInfo["time"].asInt64());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.bundle_version=%{public}s", eventInfo["bundle_version"].asString().c_str());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.bundle_name=%{public}s", eventInfo["bundle_name"].asString().c_str());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.process_name=%{public}s", eventInfo["process_name"].asString().c_str());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.start_type=%{public}d", eventInfo["start_type"].asInt());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.icon_input_time=%{public}lld", eventInfo["icon_input_time"].asInt64());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.animation_finish_time=%{public}d", eventInfo["animation_finish_time"].asInt());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.extend_time=%{public}d", eventInfo["extend_time"].asInt());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.response_latency=%{public}d", eventInfo["response_latency"].asInt());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.laun_to_start_ability_dur=%{public}d", eventInfo["laun_to_start_ability_dur"].asInt());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.startability_processstart_dur=%{public}d", eventInfo["startability_processstart_dur"].asInt());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.processstart_to_appattach_dur=%{public}d", eventInfo["processstart_to_appattach_dur"].asInt());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.appattach_to_appforeground_dur=%{public}d", eventInfo["appattach_to_appforeground_dur"].asInt());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.startability_appforeground_dur=%{public}d", eventInfo["startability_appforeground_dur"].asInt());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.appforegr_abilityonforegr_dur=%{public}d", eventInfo["appforegr_abilityonforegr_dur"].asInt());
                  OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.abilityonforeg_startwindow_dur=%{public}d", eventInfo["abilityonforeg_startwindow_dur"].asInt());
              }
          }
      }
  }
  
  // Define a variable to cache the pointer to the created watcher.
  static HiAppEvent_Watcher *systemEventWatcherT;
  
  // Implement the subscription callback function to apply custom processing to the obtained event logging data.
  static void OnTrigger(int row, int size)
  {
      // After the callback is received, obtain the specified number of received events.
      OH_HiAppEvent_TakeWatcherData(systemEventWatcherT, row, OnTake);
  }
  
  static napi_value RegisterWatcherTrigger(napi_env env, napi_callback_info info)
  {
      // Set the watcher name. The system identifies different watchers based on their names.
      systemEventWatcherT = OH_HiAppEvent_CreateWatcher("AppLaunchWatcherT");
      // Set the event to watch to EVENT_APP_LAUNCH.
      const char *names[] = {EVENT_APP_LAUNCH};
      // Add the events to watch, for example, system events.
      OH_HiAppEvent_SetAppEventFilter(systemEventWatcherT, DOMAIN_OS, 0, names, 1);
      // Set the implemented callback function. The callback function will be triggered when the conditions set by OH_HiAppEvent_SetTriggerCondition are met.
      OH_HiAppEvent_SetWatcherOnTrigger(systemEventWatcherT, OnTrigger);
      // Set the conditions for triggering the subscription callback. For example, trigger this OnTrigger callback when the number of new event logs is 1.
      OH_HiAppEvent_SetTriggerCondition(systemEventWatcherT, 1, 0, 0);
      // Add a watcher to listen for the specified event.
      OH_HiAppEvent_AddWatcher(systemEventWatcherT);
      return {};
  }
  ```
6. Register **RegisterWatcher** as an ArkTS API.
  - In the napi_init.cpp file, register RegisterWatcher as an ArkTS API.
  ```
  static napi_value Init(napi_env env, napi_value exports)
  {
      napi_property_descriptor desc[] = {
          { "registerWatcherReceive", nullptr, RegisterWatcherReceive, nullptr, nullptr, nullptr, napi_default, nullptr },
          { "registerWatcherTrigger", nullptr, RegisterWatcherTrigger, nullptr, nullptr, nullptr, napi_default, nullptr },
      };
      napi_define_properties(env, exports, sizeof(desc) / sizeof(desc[0]), desc);
      return exports;
  }
  ```
  - Define the ArkTS API in the index.d.ts file.
  ```
  export const registerWatcherReceive: () => void;
  export const registerWatcherTrigger: () => void;
  ```
7. In the **EntryAbility.ets** file, add the following APIs to **onCreate()**.
  ```
  // Import the dependent module.
  import testNapi from 'libentry.so';
  // Add the interface invocation to onCreate().
  // Register the system event watcher at startup.
  testNapi.registerWatcherReceive();
  testNapi.registerWatcherTrigger();
  ```
8. Click the **Run** button in DevEco Studio to run the application project, add a system event subscriber, and exit the application. Click the application icon on the home screen again to trigger another time-consuming launch event.
9. After restarting the application, you can view the system event processing log in the **Log** window.
  ```
  HiAppEvent eventInfo.domain=OS
  HiAppEvent eventInfo.name=APP_LAUNCH
  HiAppEvent eventInfo.eventType=4
  HiAppEvent eventInfo.params.time=1780919598366
  HiAppEvent eventInfo.params.bundle_version=1.0.0
  HiAppEvent eventInfo.params.bundle_name=com.example.myapplication
  HiAppEvent eventInfo.params.process_name=com.example.myapplication
  HiAppEvent eventInfo.params.start_type=1
  HiAppEvent eventInfo.params.icon_input_time=1780919593178
  HiAppEvent eventInfo.params.animation_finish_time=568
  HiAppEvent eventInfo.params.extend_time=0
  HiAppEvent eventInfo.params.response_latency=61
  HiAppEvent eventInfo.params.laun_to_start_ability_dur=28
  HiAppEvent eventInfo.params.startability_processstart_dur=0
  HiAppEvent eventInfo.params.processstart_to_appattach_dur=0
  HiAppEvent eventInfo.params.appattach_to_appforeground_dur=0
  HiAppEvent eventInfo.params.startability_appforeground_dur=6
  HiAppEvent eventInfo.params.appforegr_abilityonforegr_dur=2
  HiAppEvent eventInfo.params.abilityonforeg_startwindow_dur=0
  ```
