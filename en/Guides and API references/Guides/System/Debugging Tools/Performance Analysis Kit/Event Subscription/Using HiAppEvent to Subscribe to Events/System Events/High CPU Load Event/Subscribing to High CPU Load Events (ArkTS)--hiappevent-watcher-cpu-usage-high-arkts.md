---
title: "Subscribing to High CPU Load Events (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-cpu-usage-high-arkts
fileName: hiappevent-watcher-cpu-usage-high-arkts
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Performance Analysis Kit > Event Subscription > Using HiAppEvent to Subscribe to Events > System Events > High CPU Load Event"
updated: "2026-12-02 11:53:34"
---
# Subscribing to High CPU Load Events (ArkTS)

#### API Description

For details about how to use the API (parameter usage restrictions and value ranges), see the [@ohos.hiviewdfx.hiAppEvent (Application Event Logging)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent).

| API | Description |
| --- | --- |
| addWatcher(watcher: Watcher): AppEventPackageHolder | Adds a watcher to listen for application events. |
| removeWatcher(watcher: Watcher): void | Removes a watcher to unsubscribe from application events. |

#### Development Procedure

The following describes how to subscribe to the high CPU load event generated when an infinite loop occurs on the multiple threads in an application.

1. Create an ArkTS application project. In the **entry > src > main > ets > entryability > EntryAbility.ets** file of the project, import the dependent modules. The sample code is as follows:
  ```
  import { hiAppEvent, hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Open the **entry > src > main > ets > entryability > EntryAbility.ets** file, and add a watcher in **onCreate()** to subscribe to system events. The sample code is as follows:
  ```
  hiAppEvent.addWatcher({
     // Set the watcher name. The system identifies different watchers based on their names.
     name: "watcher",
     // Add the system events to watch, for example, crash events.
     appEventFilters: [
       {
         domain: hiAppEvent.domain.OS,
         names: [hiAppEvent.event.CPU_USAGE_HIGH]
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
3. (Optional) The following example is used to simulate a configuration policy for a customized CPU high-load event.
  Edit the **entry > src > main > ets > entryability > EntryAbility.ets** file in the project to customize the CPU high load policies. For details, see [CpuUsageHighPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#cpuusagehighpolicy22). The sample code is as follows:
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  let policy: hiAppEvent.EventPolicy = {
    "cpuUsageHighPolicy":{
      "foregroundLoadThreshold" : 10,  // Set the CPU load exception threshold for the app foreground to 10%.
      "backgroundLoadThreshold" : 5,   // Set the CPU load exception threshold for the app in the background to 5%.
      "threadLoadThreshold" : 50,      // Set the thread CPU load exception threshold to 50%.
      "perfLogCaptureCount" : 3,       // Set the maximum number of stack sampling times per day to 3.
      "threadLoadInterval" : 30,       // Set the thread load exception detection interval to 30 seconds.
    }
  };
  hiAppEvent.configEventPolicy(policy).then(() => {
    hilog.info(0x0000, 'hiAppEvent', `Successfully set cpu usage high event policy.`);
  }).catch((err: BusinessError) => {
    hilog.error(0x0000, 'hiAppEvent', `Failed to set cpu usage high event policy. Code: ${err?.code}, message: ${err?.message}`);
  });
  ```
  Capturing the sampling stack consumes memory and affects power consumption. You are advised to use the custom parameter function only during local debugging.
  In addition, for the debug version, the threshold range of the number of daily collection times of the sampling stack is [-1, 100]. For the release version, the threshold range of the number of daily collection times of the sampling stack is [0, 20]. For details, see [CpuUsageHighPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#cpuusagehighpolicy22).
4. Add the **entry > src > main > ets > workers> worker.ets** file to the project to construct an infinite loop. After a message from the main thread is received, the high CPU load event is triggered. The sample code is as follows:
  ```
  import { worker } from '@kit.ArkTS';
  
  let workerPort = worker.workerPort;
  workerPort.onmessage = (message) => {
    eatCpu();
  }
  function eatCpu(): void {
    let val:number = 0;
    while (true) {
      val++;
    }
  }
  ```
5. Add the **entry > src > main > ets > tester> CpuTester.ets** file to the project, and enable the infinite loop of multiple threads in the **start** method of the **CpuTester** class to trigger the high CPU load event of multiple threads. The sample code is as follows:
  ```
  import { worker } from '@kit.ArkTS';
  
  export default class CpuTester {
    workerInstance: worker.ThreadWorker = new worker.ThreadWorker('entry/ets/workers/worker.ets');
    start(threadNum: number) {
      for (let index = 0; index < threadNum; index++) {
        this.workerInstance = new worker.ThreadWorker('entry/ets/workers/worker.ets');
        this.workerInstance.postMessage('msg');
      }
    }
  }
  ```
6. Edit the **entry > src > main > ets > pages > Index.ets** file, add the **CPU Stress** button, and construct a multi-thread infinite loop in the **onClick** function to trigger the high CPU load event. The sample code is as follows:
  ```
  import CpuTester from '../tester/CpuTester';
  
  @Entry
  @Component
  struct Index {
    @State message: string = 'Hello World';
  
    @State enable: boolean = true;
  
    @State threadNum: number = 5;
  
    cpuTester: CpuTester = new CpuTester();
  
  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
        Button ('CPU pressure increase')
          .fontSize(18)
          .margin(12)
          .fontWeight(FontWeight.Bold)
          .enabled(this.enable)
          .onClick(() => {
            this.cpuTester.start(this.threadNum);
            this.enable = false;
            })
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
7. Click the **Run** button in DevEco Studio to run the application project. Then click the **CPU Stress** button on the application page to trigger the high CPU load event. Keep the application running in the foreground with the screen on. Five to ten minutes later, you can view the system event processing log in the **Log** window.
  **Note:**
  By default, the number of CPU high-load events that can be captured is limited .
  If the **external_log** of the CPU high-load event is not captured, restart the test device to capture the log again or customize related configuration policies.
  ```
  HiAppEvent eventInfo={"domain":"OS","eventType":1,"name":"CPU_USAGE_HIGH","params":{"begin_time":1723725541352,"bundle_name":"com.xpower.test","bundle_version":"1.0.0","end_time":1723725843413,"external_log":["/data/storage/el2/log/hiappevent/CPU_USAGE_HIGH_1723725950017_0.log","/data/storage/el2/log/hiappevent/CPU_USAGE_HIGH_1723725950197_0.log"],"fault_type":1,"foreground":false,"log_over_limit":false,"threads":[{"name":"com.xpower.test","tid":60677,"usage":0.070805000000000007},{"name":"WorkerThread","tid":60856,"usage":7.4353600000000002},{"name":"WorkerThread","tid":60855,"usage":7.4645099999999998},{"name":"WorkerThread","tid":60854,"usage":7.4120400000000002},{"name":"WorkerThread","tid":60853,"usage":7.4770099999999999}],"time":1723725949836,"usage":25}}
  ```
