---
title: "Subscribing to Scrolling Frame Loss Events (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-scroll-jank-arkts
fileName: hiappevent-watcher-scroll-jank-arkts
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Performance Analysis Kit > Event Subscription > Using HiAppEvent to Subscribe to Events > System Events > Scrolling Frame Loss Event"
updated: "2026-12-02 11:53:34"
---
# Subscribing to Scrolling Frame Loss Events (ArkTS)

#### API Description

For details about how to use the APIs, see [@ohos.hiviewdfx.hiAppEvent (Application Event Logging)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent).

| API | Description |
| --- | --- |
| addWatcher(watcher: Watcher): AppEventPackageHolder | Adds a watcher to listen for application events. |
| removeWatcher(watcher: Watcher): void | Removes a watcher to unsubscribe from application events. |

#### Development Procedure

The following describes how to subscribe to the frame loss events during list-scrolling.

1. Edit the entry > src > main > ets > entryability > EntryAbility.ets file in the project to subscribe to system events. The sample code is as follows:
  ```
  import { hiAppEvent, hilog } from '@kit.PerformanceAnalysisKit';
  
  hiAppEvent.addWatcher({
    // Set the watcher name. The system identifies different watchers based on their names.
    name: "watcher",
    // Add the system events to watch, for example, the scrolling frame loss event.
    appEventFilters: [
      {
        domain: hiAppEvent.domain.OS,
        names: [hiAppEvent.event.SCROLL_JANK]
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
2. Edit the entry > src > main > ets > pages > Index.ets file in the project, add a list component, and add time-consuming operations to the scrolling event of the list. The sample code is as follows:
  ```
  struct Index {
    private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9,10,11,12,13,14,15,16,17,18,19,20,21,22,23]
    build() {
      List({ space: 10 }) {
        ForEach(this.arr, (item: number) => {
          ListItem() {
            Text(`${item}`)
              .width('100%')
              .height(100)
              .fontSize(20)
              .fontColor(Color.White)
              .textAlign(TextAlign.Center)
              .borderRadius(10)
              .backgroundColor(0x007DFF)
          }
        })
      }
      .onScrollIndex((firstIndex: number) => {
        let i = 1;
        while (i<20000) { // Perform some time-consuming operations in the list scrolling event.
          hilog.info(0x0000, 'testTag', `do something...`);
          i++;
        }
      })
    }
  }
  ```
3. In DevEco Studio, click the **Run** button to run the project. Then, scroll the list on the page. When the system detects a fault, a frame loss event is triggered.
4. If the frame freeze lasts for more than 50 ms during scrolling operations, you can view the processing logs of system event data in the **Log** window after 5 to 35 seconds.
  ```
  HiAppEvent onReceive: domain=OS
  HiAppEvent eventName=SCROLL_JANK
  HiAppEvent eventInfo={"domain":"OS","name":"SCROLL_JANK","eventType":1,"params":{"ability_name":"EntryAbility","begin_time":1710322495739,"bundle_name":"com.example.myapplication1","bundle_version":"1.0.0","duration":801,"external_log":["/data/storage/el2/log/watchdog/SCROLL_JANK_20250402192812_6033.txt"],"log_over_limit":false,"max_app_frametime":3,"max_app_seq_frames":0,"max_render_frametime":8,"max_render_seq_frames":0,"process_name":"com.example.myapplication1","time":1710322497495,"total_app_frames":98,"total_app_missed_frames":0,"total_render_frames":80,"total_render_missed_frames":0}}
  ```

#### Sample Code

- Subscribing to scrolling frame loss events
