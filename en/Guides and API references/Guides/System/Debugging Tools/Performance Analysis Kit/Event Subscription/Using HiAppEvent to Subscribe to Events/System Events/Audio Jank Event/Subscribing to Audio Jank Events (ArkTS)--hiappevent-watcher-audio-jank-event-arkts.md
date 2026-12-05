---
title: "Subscribing to Audio Jank Events (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-audio-jank-event-arkts
fileName: hiappevent-watcher-audio-jank-event-arkts
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Performance Analysis Kit > Event Subscription > Using HiAppEvent to Subscribe to Events > System Events > Audio Jank Event"
updated: "2026-12-02 11:53:34"
---
# Subscribing to Audio Jank Events (ArkTS)

#### API Description

For details about how to use the APIs, see [@ohos.hiviewdfx.hiAppEvent (App Event Logging) ArkTS API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent).

| API | Description |
| --- | --- |
| addWatcher(watcher: Watcher): AppEventPackageHolder | Adds a watcher to listen for application events. |
| removeWatcher(watcher: Watcher): void | Removes a watcher to unsubscribe from application events. |

#### Development Procedure

The following describes the development procedure using the subscription to the audio jank event generated when frame loss occurs during audio playback as an example.

1. Edit the entry > src > main > ets > entryability > EntryAbility.ets file in the project to subscribe to system events.
  ```
  import { hiAppEvent, hilog } from '@kit.PerformanceAnalysisKit';
  
  hiAppEvent.addWatcher({
     // Set the watcher name. The system identifies different watchers based on their names.
     name: "watcher",
     // You can subscribe to system events that you are interested in. Here, the audio jank event is subscribed to.
     appEventFilters: [
       {
         domain: hiAppEvent.domain.OS,
         names: [hiAppEvent.event.AUDIO_JANK_FRAME]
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
2. Edit the **entry** > **src** > **main** > **ets** > **pages** > **Index.ets** file in the project and add **normalCallback**, a callback that simulates writing audio data. In this callback, simulate an audio jank by returning **INVALID** without providing data, thereby triggering an audio jank fault event.
  ```
  import { audio } from '@kit.AudioKit';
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
3. Edit the **entry** > **src** > **main** > **ets** > **pages** > **Index.ets** file in the project and add a button for triggering audio jank events. Change the number of times **INVALID** is returned to simulate the corresponding audio jank event.
  ```
  Row() {
    Button("Jank").onClick(async () => {
      g_invalidCount = 30;
    })
  }
  ```
4. Edit the entry > src > main > ets > pages > Index.ets file in the project and perform callback for time-consuming operations when creating an AudioRender instance.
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
5. When the audio is being played normally, click the jank button to trigger the time-consuming callback and trigger the audio jank event.
6. After each audio jank event is triggered, you can view the log of processing system event data in the log window.
  ```
  HiAppEvent onReceive: domain=OS
  HiAppEvent eventName=AUDIO_JANK_FRAME
  HiAppEvent eventInfo={"domain":"OS","name":"AUDIO_JANK_FRAME","eventType":1,"params":{"bundle_name":"com.samples.audio","bundle_version":"1.0.0","fault_type":"application","happen_time":3240511783,"max_frame_time":260,"process_name":"","time":1755587168818}}
  ```
