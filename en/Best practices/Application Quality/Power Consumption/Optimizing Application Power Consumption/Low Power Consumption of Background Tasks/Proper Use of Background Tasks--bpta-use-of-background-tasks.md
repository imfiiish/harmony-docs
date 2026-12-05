---
title: "Proper Use of Background Tasks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-use-of-background-tasks
fileName: bpta-use-of-background-tasks
lang: en
section: "Best practices > Application Quality > Power Consumption  > Optimizing Application Power Consumption > Low Power Consumption of Background Tasks"
updated: "2026-11-23 13:53:23"
---
# Proper Use of Background Tasks

If an application continues all the activities when running in the background, the power consumption of the device may be high and UI lags may occur. To reduce the device power consumption and deliver a smooth usage experience, the system manages the application running in the background, for example, suspending or terminating its process. In addition, the system provides constrained background tasks to extend the running time of applications in the background to ensure the normal use of features such as music playback and calendar reminders.

The table below describes these background tasks from different dimensions.

| Task Type | Concept | Background Application Status | Application Scenario |
| --- | --- | --- | --- |
| No background | Tasks that are not executed and are directly switched to the background | The application is suspended within several seconds. | General |
| Transient task | Tasks that have high requirements on real-time performance and can be completed in a short period of time | Within the one-time quota, the application is not suspended until the task is canceled. If the one-time quota times out and the task is not canceled, the application process will be terminated. | Small file download, caching, and information sending |
| Continuous task | Tasks that are perceivable and need to run for a long time | The application is not suspended until the task is canceled. If the task is not canceled when it ends, the application process will be terminated. | Data transfer, audio playback, recording, positioning and navigation, Bluetooth-related task, WLAN-related task, multi-device connection, voice and video calls, and computing tasks |
| Deferred task | Tasks that do not have high requirements on real-time performance, can be executed later, and are placed in the execution queue for unified scheduling | The application is suspended after it is switched to the background. If the preset conditions are met, the system starts the application in a unified manner and creates an Extension process to execute the task. A single callback can run for a maximum of 2 minutes. If the callback is not canceled when it times out, the system terminates the corresponding Extension process. | Software update, information collection, and data processing |
| Agent-powered reminder | System agent-powered reminder | The application is suspended or the process is terminated. When the conditions are met, the system sends reminders on behalf of the application. | Alarm clocks, countdown timer, and calendar events |

For details about the application scenarios, constraints, and development process of specific tasks, see [Background Tasks Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/background-task-kit).
