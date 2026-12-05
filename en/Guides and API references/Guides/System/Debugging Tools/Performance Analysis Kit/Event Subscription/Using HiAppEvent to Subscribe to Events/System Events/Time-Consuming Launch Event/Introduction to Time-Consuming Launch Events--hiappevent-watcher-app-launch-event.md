---
title: "Introduction to Time-Consuming Launch Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-app-launch-event
fileName: hiappevent-watcher-app-launch-event
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Performance Analysis Kit > Event Subscription > Using HiAppEvent to Subscribe to Events > System Events > Time-Consuming Launch Event"
updated: "2026-12-02 11:53:34"
---
# Introduction to Time-Consuming Launch Events

#### Introduction

Time-consuming launch events occur when an application launches slower than expected after it is tapped. The system collects the time consumed by related processes and generates HiAppEvent events for you to analyze.

For details about how to use the HiAppEvent APIs for subscribing to time-consuming launch events, see:

- Subscribing to Time-Consuming Launch Events (ArkTS)

Time-consuming launch events can be subscribed to using HiAppEvent in the atomic service scenario. HiAppEvent cannot be used for subscription in the [application clone scenario](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-clone) or [input method application scenario](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/inputmethod-application-guide).

#### Event Detection Principles

For details about the detection principle, see [Time-Consuming Launch Event Detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/perf-detection).

#### Constraints

1. When the system monitors the startup of an application, the system depends on the dotting records of multiple internal system events. If all these events are reported within 5 seconds after the application is started, the system immediately generates a time-consuming launch event and transfers the event content to the application through the callback function. If a non-key event is missing, the system generates a time-consuming launch event based on the received event 5 seconds later.
2. All apps on a single device can report a maximum of 2000 time-consuming launch events on each calendar day. The system resets the statistics at 00:00 every day. If multiple dependent events are triggered in a startup process (for example, [startAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startability-1) is called for multiple times during startup), the number of time-consuming launch events that can be reported is less than the theoretical upper limit.
3. If the startup is terminated before the startup is complete (for example, before the [first frame completion](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-launch-case)), no time-consuming launch event is generated.

#### Optimization Guide

#### params

| Name | Type | Description |
| --- | --- | --- |
| time | number | Event timestamp, in milliseconds. |
| bundle_version | string | Application version. |
| bundle_name | string | App name. |
| process_name | string | Application process name. |
| start_type | number | Startup type 0: cold start; 1: hot start; 4: warm start (applications are started after [preloading](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/preload-application)). |
| icon_input_time | number | Timestamp when a user taps an app icon on the home screen. If the timestamp cannot be obtained (for example, voice wakeup), the system starts to start the app. The unit is ms. |
| animation_finish_time | number | Time required for completing an animation, in milliseconds. If the timestamp cannot be obtained or the number of dotting times of the dependent internal system event exceeds the threshold, the value is 0. |
| extend_time | number | Duration from the time when the finger leaves the screen to the time when the [reportDrawnCompleted](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiextensioncontext#reportdrawncompleted12) API is called, in milliseconds. If the user does not invoke reportDrawnCompleted, or reportDrawnCompleted is not invoked 5 seconds after the finger leaves the screen, the value is 0. |
| response_latency | number | Duration from the time when the finger leaves the screen to the time when the animation starts, in ms. If the timestamp cannot be obtained or the number of dotting times of the dependent internal system event exceeds the threshold, the value is 0. This API is available since API version 22. |
| laun_to_start_ability_dur | number | Duration from the time when your finger leaves the screen to the time when the system starts to start the ability, in milliseconds. If the timestamp cannot be obtained or the number of dotting times of the dependent internal system event exceeds the threshold, the value is 0. This API is available since API version 22. |
| startability_processstart_dur | number | Time taken from when the system starts launching an Ability to when the app process is created during cold start, in ms. This value exists only in cold start. If the number of times that the dependent system internal event is recorded exceeds the threshold or the event is not in cold start, the value is 0. This API is available since API version 22. |
| processstart_to_appattach_dur | number | Time required for application process initialization during cold start, in milliseconds. This value exists only in cold start. If the number of times that the dependent system internal event is recorded exceeds the threshold or the event is not in cold start, the value is 0. This API is available since API version 22. |
| appattach_to_appforeground_dur | number | Duration from the time when the application process is initialized to the time when the application is switched to the foreground during cold start. The unit is ms. The process includes loading resources, creating VMs, creating and initializing Application&Ability objects, and loading dependent modules. This value exists only in cold start. If the number of times that the dependent system internal event is recorded exceeds the threshold or the event is not in cold start, the value is 0. This API is available since API version 22. |
| startability_appforeground_dur | number | Duration from the time when the system starts the ability to the time when the application switches to the foreground, in milliseconds. In cold startup, the value is the sum of startability_processstart_dur, processstart_to_appattach_dur, and appattach_to_appforeground_dur. In other startup types, the process includes system startup ability and application switchover to the foreground. This API is available since API version 22. |
| appforegr_abilityonforegr_dur | number | Duration from the time when the application is switched to the foreground to the time when the [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) is switched to the foreground (the system triggers the [onForeground](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onforeground) callback). The unit is ms. This API is available since API version 22. |
| abilityonforeg_startwindow_dur | number | Duration from the time when the system completes the creation of the app window [WindowStage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-windowstage) (the system triggers [onWindowStageCreate()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onwindowstagecreate) callback) to the time when the UIAbility switches to the foreground. The unit is ms. This value exists only in cold start and preload start. If the number of times that the dependent system internal event is recorded exceeds the threshold or the event is in the hot start type, the value is 0. This API is available since API version 22. |
