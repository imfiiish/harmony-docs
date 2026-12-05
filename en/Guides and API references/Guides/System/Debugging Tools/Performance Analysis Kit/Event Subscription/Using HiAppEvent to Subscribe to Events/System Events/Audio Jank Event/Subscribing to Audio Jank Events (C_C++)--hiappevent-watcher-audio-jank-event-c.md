---
title: "Subscribing to Audio Jank Events (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-audio-jank-event-c
fileName: hiappevent-watcher-audio-jank-event-c
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Performance Analysis Kit > Event Subscription > Using HiAppEvent to Subscribe to Events > System Events > Audio Jank Event"
updated: "2026-12-02 11:53:34"
---
# Subscribing to Audio Jank Events (C/C++)

#### API Description

This section describes how to use the C/C++ APIs provided by HiAppEvent to subscribe to the audio jank event. For details, see the [HiAppEvent C API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent-h).

| API | Description |
| --- | --- |
| int OH_HiAppEvent_AddWatcher(HiAppEvent_Watcher *watcher) | Adds a watcher to listen for application events. |
| int OH_HiAppEvent_RemoveWatcher(HiAppEvent_Watcher *watcher) | Removes a watcher to unsubscribe from application events. |

#### Development Procedure

1. Obtain the dependency **jsoncpp** of the sample project.
  Specifically, obtain the **jsoncpp.cpp**, **json.h**, and **json-forwards.h** files by referring to **Amalgamated source** in the **README** file of [JsonCpp](https://github.com/open-source-parsers/jsoncpp).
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
  - Watcher of the **onReceive** type.
    In the **napi_init.cpp** file, define **onReceive()** as follows:
    ```
    // Define a variable to cache the pointer to the created watcher.
    static HiAppEvent_Watcher *systemEventWatcher;
    
    static void OnReceive(const char *domain, const struct HiAppEvent_AppEventGroup *appEventGroups, uint32_t groupLen) {
        for (int i = 0; i < groupLen; ++i) {
            for (int j = 0; j < appEventGroups[i].infoLen; ++j) {
                OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.domain=%{public}s", appEventGroups[i].appEventInfos[j].domain);
                OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.name=%{public}s", appEventGroups[i].appEventInfos[j].name);
                OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.eventType=%{public}d", appEventGroups[i].appEventInfos[j].type);
                if (strcmp(appEventGroups[i].appEventInfos[j].domain, DOMAIN_OS) == 0 &&
                    strcmp(appEventGroups[i].appEventInfos[j].name, EVENT_AUDIO_JANK_FRAME) == 0) {
                    Json::Value params;
                    Json::Reader reader(Json::Features::strictMode());
                    Json::FastWriter writer;
                    if (reader.parse(appEventGroups[i].appEventInfos[j].params, params)) {
                        auto time = params["time"].asInt64();
                        auto bundleVersion = params["bundle_version"].asString();
                        auto bundleName = params["bundle_name"].asString();
                        auto faultType = params["fault_type"].asString();
                        auto happenTime = params["happen_time"].asInt64();
                        auto maxFrameTime = params["max_frame_time"].asInt64();
                        
                        OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.time=%{public}ld", time);
                        OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.bundle_version=%{public}s", bundleVersion.c_str());
                        OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.bundle_name=%{public}s", bundleName.c_str());
                        OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.fault_type=%{public}s", faultType.c_str());
                        OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.happen_time=%{public}ld", happenTime);
                        OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.max_frame_time=%{public}ld", maxFrameTime);
                    }
                }
            }
        }
    }
    
    static napi_value RegisterWatcher(napi_env env, napi_callback_info info) {
        // Set the watcher name. The system identifies different watchers based on their names.
        systemEventWatcher = OH_HiAppEvent_CreateWatcher("onReceiverWatcher");
        // Set the event to watch to AUDIO_JANK_FRAME.
        const char *names[] = {EVENT_AUDIO_JANK_FRAME};
        // Subscribe to the system event AUDIO_JANK_FRAME.
        OH_HiAppEvent_SetAppEventFilter(systemEventWatcher, DOMAIN_OS, 0, names, 1);
        // Call the OH_HiAppEvent_SetWatcherOnReceive function to set the implemented callback. After the watcher receives an event, the OnReceive callback is triggered.
        OH_HiAppEvent_SetWatcherOnReceive(systemEventWatcher, OnReceive);
        // Start the watcher to listen for events.
        OH_HiAppEvent_AddWatcher(systemEventWatcher);
        return {};
    }
    ```
  - Watcher of the **onTrigger** type:
    Define **OnTrigger()** in the **napi_init.cpp** file.
    ```
    // Implement the callback function used to return the listened events. The content pointed to by the events pointer is valid only in this function.
    static void OnTake(const char *const *events, uint32_t eventLen) {
        Json::Reader reader(Json::Features::strictMode());
        Json::FastWriter writer;
        for (int i = 0; i < eventLen; ++i) {
            Json::Value eventInfo;
            if (reader.parse(events[i], eventInfo)) {
                auto domain =  eventInfo["domain_"].asString();
                auto name = eventInfo["name_"].asString();
                auto type = eventInfo["type_"].asInt();
                OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.domain=%{public}s", domain.c_str());
                OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.name=%{public}s", name.c_str());
                OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.eventType=%{public}d", type);
                if (domain ==  DOMAIN_OS && name == EVENT_AUDIO_JANK_FRAME) {
                    auto time = eventInfo["time"].asInt64();
                    auto bundleVersion = eventInfo["bundle_version"].asString();
                    auto bundleName = eventInfo["bundle_name"].asString();
                    auto faultType = eventInfo["fault_type"].asString();
                    auto happenTime = eventInfo["happen_time"].asInt64();
                    auto maxFrameTime = eventInfo["max_frame_time"].asInt64();
                    OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.time=%{public}ld", time);
                    OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.bundle_version=%{public}s", bundleVersion.c_str());
                    OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.bundle_name=%{public}s", bundleName.c_str());
                    OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.fault_type=%{public}s", faultType.c_str());
                    OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.happen_time=%{public}ld", happenTime);
                    OH_LOG_INFO(LogType::LOG_APP, "HiAppEvent eventInfo.params.max_frame_time=%{public}ld", maxFrameTime);
                }
            }
        }
    }
    
    // Implement the subscription callback function to apply custom processing to the obtained event logging data.
    static void OnTrigger(int row, int size) {
        // After the callback is received, obtain the specified number of received events.
        OH_HiAppEvent_TakeWatcherData(systemEventWatcher, row, OnTake);
    }
    
    static napi_value RegisterWatcher(napi_env env, napi_callback_info info) {
        // Set the watcher name. The system identifies different watchers based on their names.
        systemEventWatcher = OH_HiAppEvent_CreateWatcher("onTriggerWatcher");
        // Set the event to watch to EVENT_AUDIO_JANK_FRAME.
        const char *names[] = {EVENT_AUDIO_JANK_FRAME};
        
        // Add the events to watch, for example, system events.
        OH_HiAppEvent_SetAppEventFilter(systemEventWatcher, DOMAIN_OS, 0, names, 1);
        // Set the implemented callback function. The callback function will be triggered when the conditions set by OH_HiAppEvent_SetTriggerCondition are met.
        OH_HiAppEvent_SetWatcherOnTrigger(systemEventWatcher, OnTrigger);
        // Set the conditions for triggering the subscription callback. For example, trigger this onTrigger callback when the number of new event logs is 1.
        OH_HiAppEvent_SetTriggerCondition(systemEventWatcher, 1, 0, 0);
        // Add a watcher to listen for the specified event.
        OH_HiAppEvent_AddWatcher(systemEventWatcher);
        return {};
    }
    ```
6. Register **RegisterWatcher** as an ArkTS API.
  In the **napi_init.cpp** file, register **RegisterWatcher** as an ArkTS API.
  ```
  static napi_value Init(napi_env env, napi_value exports)
  {
      napi_property_descriptor desc[] = {
          { "registerWatcher", nullptr, RegisterWatcher, nullptr, nullptr, nullptr, napi_default, nullptr }
      };
  napi_define_properties(env, exports, sizeof(desc) / sizeof(desc[0]), desc);
  return exports;
  }
  ```
  Define the ArkTS API in the **index.d.ts** file.
  ```
  export const registerWatcher: () => void;
  ```
7. In the **EntryAbility.ets** file, add the following APIs to **onCreate()**.
  ```
  // Import the dependent module.
  import testNapi from 'libentry.so';
  // Add the interface invocation to onCreate().
  // Register the system event watcher at startup.
  testNapi.registerWatcher();
  ```
8. Edit the **entry** > **src** > **main** > **ets** > **pages** > **Index.ets** file in the project and add **normalCallback**, a callback that simulates writing audio data. In this callback, simulate an audio jank by returning **INVALID** without providing data, thereby triggering an audio jank fault event.
  ```
  let g_invalidCount = 0;
  function normalCallback(buffer: ArrayBuffer) {
    if (g_invalidCount > 0) {
      g_invalidCount--;
      return audio.AudioDataCallbackResult.INVALID;
    }
    // Add the data writing logic here.
    return audio.AudioDataCallbackResult.VALID;
  }
  ```
9. Edit the **entry** > **src** > **main** > **ets** > **pages** > **Index.ets** file in the project and add a button for triggering audio jank events. Change the number of times **INVALID** is returned to simulate the corresponding audio jank event.
  ```
  Row() {
    Button("Jank").onClick(async () => {
      g_invalidCount = 30;
    })
  }
  ```
10. Edit the **entry** > **src** > **main** > **ets** > **pages** > **Index.ets** file in the project and perform a time-consuming operation in the callback when creating an AudioRender instance.
  ```
  audio.createAudioRenderer(audioRendererOptions, (err, renderer) => { // Create an AudioRenderer instance.
    if (!err) {
      console.info(`${TAG}: creating AudioRenderer success`);
      this.renderModel = renderer;
      if (this.renderModel !== undefined) {
        this.renderModel.on('writeData', normalCallback);
      }
    } else {
      console.info(`${TAG}: creating AudioRenderer failed, error: ${err.message}`);
    }
  });
  ```
11. When the audio rendering is normal, click the jank button to trigger the time-consuming callback and the audio jank event.
12. Each time the audio jank event is triggered, you can view the logs of processing system event data in the log window.
  ```
  HiAppEvent eventInfo.domain=OS
  HiAppEvent eventInfo.name=AUDIO_JANK_FRAME
  HiAppEvent eventInfo.eventType=1
  HiAppEvent eventInfo.params.time=1762739184665
  HiAppEvent eventInfo.params.bundle_version=1.0.0
  HiAppEvent eventInfo.params.bundle_name=com.samples.audio
  HiAppEvent eventInfo.params.fault_type=application
  HiAppEvent eventInfo.params.happen_time=176273918
  HiAppEvent eventInfo.params.max_frame_time=220
  ```
