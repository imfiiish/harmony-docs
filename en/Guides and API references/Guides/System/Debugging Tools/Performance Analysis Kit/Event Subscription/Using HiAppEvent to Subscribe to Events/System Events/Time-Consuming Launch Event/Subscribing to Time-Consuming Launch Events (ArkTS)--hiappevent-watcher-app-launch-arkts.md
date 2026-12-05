---
title: "Subscribing to Time-Consuming Launch Events (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-app-launch-arkts
fileName: hiappevent-watcher-app-launch-arkts
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Performance Analysis Kit > Event Subscription > Using HiAppEvent to Subscribe to Events > System Events > Time-Consuming Launch Event"
updated: "2026-12-02 11:53:34"
---
# Subscribing to Time-Consuming Launch Events (ArkTS)

#### API Description

For details about how to use the APIs (including parameter restrictions and value ranges), see [@ohos.hiviewdfx.hiAppEvent (Application Event Logging)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent).

| API | Description |
| --- | --- |
| addWatcher(watcher: Watcher): AppEventPackageHolder | Adds a watcher to listen for application events. |
| removeWatcher(watcher: Watcher): void | Removes a watcher to unsubscribe from application events. |

#### Development Procedure

The following describes how to subscribe to the time-consuming launch events generated when a user runs an application project.

1. Edit the entry > src > main > ets > entryability > EntryAbility.ets file in the project to subscribe to system events. The sample code is as follows:
  ```
  import { hiAppEvent, hilog } from '@kit.PerformanceAnalysisKit';
  
  hiAppEvent.addWatcher({
    // Set the watcher name. The system identifies different watchers based on their names.
    name: "watcher",
    // You can subscribe to system events that you are interested in. Here, the time-consuming launch event is subscribed to.
    appEventFilters: [
      {
        domain: hiAppEvent.domain.OS,
        names: [hiAppEvent.event.APP_LAUNCH]
      }
    ],
    // Implement a callback for the registered system event so that you can apply custom processing to the event data obtained.
    onReceive: (domain: string, appEventGroups: Array<hiAppEvent.AppEventGroup>) => {
      hilog.info(0x0000, 'testTag', `HiAppEvent onReceive: domain=${domain}`);
      for (const eventGroup of appEventGroups) {
        // The event name uniquely identifies a system event.
        hilog.info(0x0000, 'testTag', `HiAppEvent eventName=${eventGroup.name}`);
        for (const eventInfo of eventGroup.appEventInfos) {
          // Apply custom processing to the event data obtained, for example, print the event data in the log.
          hilog.info(0x0000, 'testTag', `HiAppEvent eventInfo=${JSON.stringify(eventInfo)}`);
        }
      }
    }
  });
  ```
  - After an app subscribes to the APP_LAUNCH event, the event is generated when app startup is complete. If the app exits or crashes while the callback is being triggered for the APP_LAUNCH event, the onReceive callback may not be invoked, causing event callback processing to fail. When the app restarts, the callback passes the previously unprocessed event to the app. As a result, onReceive **may be invoked multiple times during a single app startup**.
  - **Do not perform any critical service logic in onReceive**, such as removing event observers or releasing resources. Otherwise, the service logic may be executed repeatedly or resources may be released multiple times, potentially causing program errors or even app crashes.
  - It is recommended that you use onReceive only for receiving and recording events.
2. Click the **Run** button in DevEco Studio to run the application project, add a system event subscriber, and exit the application. Click the application icon on the home screen again to trigger another time-consuming launch event.
3. After restarting the application, you can view the system event processing log in the **Log** window.
  ```
  HiAppEvent onReceive: domain=OS
  HiAppEvent eventName=APP_LAUNCH
  HiAppEvent eventInfo={"domain":"OS","name":"APP_LAUNCH","eventType":4,"params":{"animation_finish_time":662,"bundle_name":"com.example.myapplication","bundle_version":"1.0.0","extend_time":0,"icon_input_time":1709367533224,"process_name":"com.example.myapplication","start_type":0,"time":1709367533901}}
  ```

#### Sample Code

- Subscribe to time-consuming launch events
