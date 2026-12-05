---
title: "APM Capability Building"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-operate-apm
fileName: bpta-stability-operate-apm
lang: en
section: "Best practices > Application Quality > Stability  > Stability O&M"
updated: "2026-11-23 13:53:31"
---
# APM Capability Building

As an app performance management platform, APM can monitor app quality online. The system provides the capability of collecting quality data. You can collect such data to build the APM platform.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/byY7F7g6REayY2Gjlz1OPw/en-us_image_0000002795405370.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=86FBB8C2409E41FD2C33E540E0C7B08E1B6155A4528FB1E99D432291B9D6D553)

This topic describes how to collect system events through the HiAppEvent subscription API. System events occur during app running, such as performance, power consumption, and stability issues. HiAppEvent returns these issues to you through events.

#### HiAppEvent System Event Subscription Capability

For details about the system events supported by HiAppEvent, detection principles, and fields in **params**, see the related topics.

[Crash Event Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-crash-events)

[Application Freeze Event Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-freeze-events)

[Resource Leak Event Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-resourceleak-events)

[Address Sanitizer Event Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-address-sanitizer-events)

[Main Thread Jank Event Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-mainthreadjank-events)

[Task Execution Timeout Event Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-apphicollie-events)

[Application Killed Event Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-app-killed-events)

[Introduction to Time-Consuming Launch Events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-app-launch-event)

[Introduction to Scrolling Frame Loss Events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-scroll-jank-event)

[Introduction to High CPU Load Events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-cpu-usage-high-event)

[Introduction to Battery Usage Statistics Events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-battery-usage-event)

[Introduction to Audio Jank Events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-audio-jank-event)

The path of **external_log** is the app sandbox directory, not the actual physical path. The app has the permission to access its own sandbox directory. For details, see [Application Sandbox](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory). The **external_log** space is limited. After processing log files, delete them in a timely manner.

#### System Event Subscription Mechanism

The app calls a HiAppEvent API to subscribe to system events and create a shared directory. When the app process is faulty, the DFX system captures the related information, generates events and logs, and shares them to the shared directory. After detecting an event, HiAppEvent sends the event to the app.

The following figure shows the implementation principle.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/pl1cditLTc2QICa4syHP8w/en-us_image_0000002823965353.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0691DC078A769EC3F0954F39D6D73C887DBCFD5A8E87824C0C1D29034442294)

When a crash, suspension, or out-of-bounds access fault occurs, the app exits. Therefore, the corresponding system event can be obtained only when the app is started next time.

#### HiAppEvent System Event Subscription Method

#### Using Subscription APIs

HiAppEvent provides the **addWatcher()** API for subscribing to system events using any of the following methods:

Method 1: Set **triggerCondition** to implement the **onTrigger()** callback. The callback is automatically triggered when the callback condition is met.

Method 2: If the **triggerCondition** parameter is not set, use the **holder** object returned by the event subscription to obtain the system event.

When you proactively obtain a system event, the query result may be empty because the system event may not be generated or the log information may not be captured completely. In this case, you can call the query API for multiple times.

Method 3: Implement the **onReceive()** callback, which is triggered in real time when the subscribed event occurs.

For details about the ArkTS APIs, see [hiAppEvent.addWatcher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#hiappeventaddwatcher). For details about the C/C++ APIs, see [OH_HiAppEvent_AddWatcher()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent-h#oh_hiappevent_addwatcher).

#### Using Parameter Extension APIs

HiAppEvent provides the **setEventParam()** API to add custom parameters to system events. Currently, custom parameters can be added to crash and suspension events. For details about the ArkTS APIs, see [hiAppEvent.setEventParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#hiappeventseteventparam12).

Use the API to assign a value to the parameter key-value pair. The following is the ArkTS sample code for adding a custom parameter to the crash event to subscribe:

```
import { hiAppEvent, hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

let params: Record<string, hiAppEvent.ParamType> = {
  "test_data": 100,
};
/* Add a custom parameter to the crash event. */
// domain.OS indicates an OS-level event.
// event.APP_CRASH specifies the type of the crash event to be subscribed to.
hiAppEvent.setEventParam(params, hiAppEvent.domain.OS, hiAppEvent.event.APP_CRASH).then(() => {
  hilog.info(0x0000, 'testTag', `HiAppEvent success to set event param`);
}).catch((err: BusinessError) => {
  hilog.error(0x0000, 'testTag', `HiAppEvent code: ${err.code}, message: ${err.message}`);
});
```

#### HiAppEvent System Event Subscription Solution

The following uses crash collection as an example:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/4nZzOWjpT9-bvzDIcFyr0A/en-us_image_0000002795405368.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=140707656BC0B0528CFEA363539D2F585CB8AC1BCD70683A4EABB0982C882817)

1. The APM code is executed before the service code.
2. Register an ErrorManager during app startup to capture JS exceptions. When a JsError crash occurs, the process does not exit. For details, see How do I use ErrorManager to capture exceptions?
3. Call the takeNext API in the ErrorManager callback to obtain the JsError crash event.
4. If the app exits abnormally due to a CPP crash, obtain the NativeCrash event upon the next startup.
5. The obtained crash information can be stored persistently. After the information is uploaded, it can be deleted to prevent data loss caused by upload failures.
6. Manage logs. Clear external_log logs in a timely manner after they are processed (for example, after they are uploaded).
