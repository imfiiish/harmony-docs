---
title: "Introduction to Scrolling Frame Loss Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-scroll-jank-event
fileName: hiappevent-watcher-scroll-jank-event
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Performance Analysis Kit > Event Subscription > Using HiAppEvent to Subscribe to Events > System Events > Scrolling Frame Loss Event"
updated: "2026-12-02 11:53:34"
---
# Introduction to Scrolling Frame Loss Events

#### Introduction

Scrolling frame loss events occur when frames are lost during list scrolling for a period of time. In this case, HiAppEvent logs are generated for you to analyze.

For details about how to use the HiAppEvent APIs for subscribing to scrolling frame loss events, see:

- Subscribing to Scrolling Frame Loss Events (ArkTS)

The sliding frame loss event can be subscribed to using HiAppEvent in the atomic service scenario. HiAppEvent cannot be used for subscription in the [app clone scenario](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-clone) or [input method application scenario](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/inputmethod-application-guide).

#### Event Detection Principles

For details about the detection principles, see [Scrolling Event Detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/perf-detection#scrolling-event-detection).

#### params

**params**

| Name | Type | Description |
| --- | --- | --- |
| time | number | Event timestamp, in milliseconds. |
| bundle_version | string | Application version. |
| bundle_name | string | App name. |
| process_name | string | Application Process Name |
| ability_name | string | App UI name |
| begin_time | number | Sliding start time (Unix timestamp), in milliseconds. |
| duration | number | Scrolling duration, in milliseconds. |
| total_app_frames | number | Total number of drawn frames in an application thread. |
| total_app_missed_frames | number | Total number of lost frames in an application thread. |
| max_app_frametime | number | Maximum duration of a single frame in an application thread, in milliseconds. |
| max_app_seq_frames | number | Maximum consecutive frame loss of an application thread. |
| total_render_frames | number | Total number of graphics frames. |
| total_render_missed_frames | number | Total number of frames lost by a graphics thread. |
| max_render_frametime | number | Maximum duration of a single frame in a graphics thread, in milliseconds. |
| max_render_seq_frames | number | Maximum consecutive frame loss of a graphics thread. |
| external_log | string[] | File path of the call stack of the application main thread. The collection is performed once a day within the lifecycle of the application. (The number of collections is reset when the application is restarted.) Detection collection is not triggered within the first 10 seconds after the application is started. To write new log files into the directory successfully, delete the log files after they are processed to prevent the directory space usage from exceeding the limit (for details, see **log_over_limit**). |
| log_over_limit | boolean | Whether the size of generated fault log files and existing log files exceeds the upper limit (10 MB). The value **true** indicates that the upper limit is exceeded and logs fail to be written. The value **false** indicates that the upper limit is not exceeded. |
