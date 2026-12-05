---
title: "Introduction to HiAppEvent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-intro
fileName: hiappevent-intro
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Performance Analysis Kit > Event Subscription"
updated: "2026-12-02 11:53:00"
---
# Introduction to HiAppEvent

#### Overview

HiAppEvent is an event subscription and event recording mechanism provided by the system for app developers. It supports recording fault, statistical, security, and behavior events during app running, helping you locate issues, analyze app running status, and collect statistics on visits, user activity, operation habits, and other key factors that affect user experience.

#### Basic Concepts

**Logging**: a function that logs changes caused by user operations to provide service data for development, product, and O&M analysis.

- Event domain: identifies the domain of an event. You are advised to set this parameter to the service domain name to differentiate service domains.
- Event name: specifies the name of an event. You are advised to set this parameter to a specific service name to differentiate services.
- Event type: specifies the type of an event. Four event types are supported:
  - Behavior event: used to record the daily operation behavior of a user, for example, button click and page redirection.
  - Fault event: used to locate and analyze application faults, for example, frame freezes and network interruption.
  - Statistical event: used to collect statistics on key application behaviors, for example, usage duration and number of visits.
  - Security event: used to record events related to application security, for example, user authorization.
- Event parameter: specifies the parameters of an event. Each event can contain a group of parameters. You are advised to set this parameter to an event attribute or event context to depict the event details.

**Event subscription**: You can use the [addWatcher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#hiappeventaddwatcher) API of HiAppEvent to register a watcher for system events or application events that you concern. In this way, when the subscribed event occurs, you can receive and process the event callback information.

#### Implementation Principles

#### System Event Subscription Mechanism

In the current system application sandbox mechanism, an application process can access only its own application sandbox directory. For details, see [Application Sandbox](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory). However, the system event information is not stored in the application sandbox directory. As a result, the information cannot be directly obtained.

The application calls the **addWatcher** API of HiAppEvent to subscribe to system events and create a shared directory. When the application process is faulty, the DFX system captures the related information, generates events and logs, and writes them to the shared directory. After detecting an event, HiAppEvent sends the event to the application.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/Qt7GTmWLQQ61r_2BTawT5w/en-us_image_0000002800269886.png?HW-CC-KV=V1&HW-CC-Date=20261205T130443Z&HW-CC-Expire=31536000000&HW-CC-Sign=87FB31D5BB310BB1C92F5C87CDE26D52C8A1E7EA95CE0EE0B3FCA3087691221F)

#### Application Event Subscription Mechanism

After calling the addWatcher API to subscribe to the application event, the application must call the [write](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#hiappeventwrite-1) API to log application events.

HiAppEvent associates application events based on the event domain and event name, and sends the events to the application using the callback set through the **addWatcher** API.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/m4F-00yeTJy4r6-rmXnEZQ/en-us_image_0000002800109950.png?HW-CC-KV=V1&HW-CC-Date=20261205T130443Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B4AC0F6C5B48C08751964388D06C0ACAAC50530F02761491853C71319850E86)

If an application has subscribed to an event but exits before the callback is triggered, the callback of the event will be executed after the application calls **addWatcher** at the next startup. For example, if an application subscribes to the crash event and exits due to a crash, the event callback is executed after **addWatcher** is called upon the next startup.

#### Constraints

- The **addWatcher** API is a synchronous API and involves I/O operations. For modules that have high requirements on performance, you are advised to call the API on a non-main thread.
- The name passed to the **addWatcher** API should be unique. If the same name is passed, the previous subscription will be overwritten.

Currently, apps include various types such as standard apps, [app clones](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-clone), atomic services, and [input method apps](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/inputmethod-application-guide). The subscription specifications for system events vary across different app types. Starting from API version 22, the HiAppEvent system event subscription capability supports input method apps. For details, see the following table:

| System Event Name | Application Clone Subscription | Atomic Service Subscription | Input Method Application Subscription |
| --- | --- | --- | --- |
| Crash event | Supported | Supported | Supported |
| Application freeze event | Supported | Supported | Supported |
| Application freeze warning event | Supported | Supported | Supported |
| Resource leak event | Supported | Supported | Supported |
| Address sanitizer event | Supported | Not supported | Supported |
| Main thread jank event | Supported | Supported | Supported |
| Task execution timeout event | Supported | Not supported | Supported |
| Application killed event | Supported | Supported | Supported |
| Time-consuming launch event | Not supported | Supported | Not supported |
| Scrolling frame loss event | Not supported | Supported | Not supported |
| High CPU usage event | Not supported | Not supported | Supported |
| Battery usage statistics event | Not supported | Not supported | Supported |
| Audio jank event | Not supported | Not supported | Not supported |
| ArkWeb scrolling frame loss event | Supported | Supported | Supported |

#### System Event Fault Log Directory Specifications

HiAppEvent supports subscribing to system events. Some event information contains the **external_log** and **page_switch_log** fields, which include log path information. The current fault log directory specifications are as follows. Note that the directory specifications may be updated with version evolution.

| Fault Log File Directory | Directory Contents | Directory Space Limit |
| --- | --- | --- |
| /data/storage/el2/log/hiappevent | Crash event logs, application freeze logs, address boundary violation event logs, task execution timeout event logs, and CPU high-load event logs. | Default: 5 MB. **Note:** When minidump is enabled, the limit is adjusted to 35 MB. When minidump is disabled, the limit is restored to 5 MB. |
| /data/storage/el2/log/watchdog | Main thread timeout event logs and frame drop event logs. | 10 MB |
| /data/storage/el2/log/resourcelimit | Resource leak event logs. | 2048 MB |
| /data/storage/el2/log/page_switch | Page switch logs. | 18320 KB. Page switch logs are automatically aged by the system when the limit is reached. |
