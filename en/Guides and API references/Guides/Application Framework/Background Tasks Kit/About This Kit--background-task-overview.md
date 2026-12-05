---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/background-task-overview
fileName: background-task-overview
lang: en
section: "Guides and API references > Guides > Application Framework > Background Tasks Kit"
updated: "2026-12-02 11:49:42"
---
# About This Kit

#### Introduction

Operations such as returning to the home screen, locking the screen, and switching applications cause an application to move to the background. After an application moves to the background, if it continues running in the background, it may cause the device to consume power quickly and the UI to become sluggish. To reduce power consumption and ensure a smooth user experience, the system manages applications that have moved to the background, including [process](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/process-model-overview) suspension and process termination. Typical scenarios include: after an application moves to the background for a period of time, its application process is suspended; when resources are insufficient, the system terminates some application processes (that is, reclaims all resources of those processes). After an application process is suspended, it cannot use software resources (such as common events and timers) or hardware resources (such as the CPU, network, GPS, and Bluetooth).For details about how to properly use resources, see [Proper Use of Background Hardware Resources](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-use-of-background-hardware-resources).

To ensure that background functionalities such as music playback and calendar reminders can be used properly, Background Tasks Kit provides some background tasks within the specifications, extending the running time of applications in the background.

#### Constraints

Resource usage: The system provides resource quotas for running processes, including the memory usage and [CPU Usage](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-controlling-background-process-cpu) in a continuous period of time, and disk write I/O volume in 24 hours. When the quota is reached, the system generates a warning-level log if the process is running in the foreground, and terminates the process if it is running in the background.

#### Background Task Types

Background Tasks Kit provides the following types of constrained background tasks: transient tasks, continuous tasks, deferred tasks, agent-powered reminders.

You can select a proper background task type to ensure that your application can continue running after switching to the background.

- **Transient tasks**: suitable for tasks that require high real‑time performance and are short in duration, for example, quickly saving a note that the user is editing.
- **Continuous task**: suitable for user‑perceivable tasks that need to run for an extended period in the background, such as background music playback, navigation, and device connection. These tasks prevent the application process from being suspended.
- **Deferred tasks**: suitable for tasks that do not have high requirements on real-time performance and can be executed at a later time. The system enqueues these tasks and schedules them in a unified manner based on the memory and power consumption.
- **Agent-powered reminders**: After an application is switched to the background or an application process is terminated, the system sends a reminder on behalf of the application. You can create scheduled reminders for countdown timers, calendar events, and alarm clocks.
  **Figure 1** Selecting a type of background task

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/FqfG0MKJSqCAJJuyzAosjg/en-us_image_0000002828549545.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4E357572E38678461C5AAE55EFCDE457200060C9EE8BD9CB3369447258DC5AD)

1. The system supports only constrained background tasks. If an application does not use a constrained background task or selects an inappropriate type of background task after switching to the background, its process will be suspended or terminated.
2. For an application that requests a constrained background task, only the priority of reclaiming the application process is increased. If system resources are severely insufficient, the application process may still be terminated.

#### Emulator Support

This kit supports the Emulator, but there are some differences in feature support between real devices and the Emulator:

- General differences: For details, see Differences Between the Emulator and the Real Device.
- Since API version 20, the agent-powered reminder supports development on the Emulator.

#### Integration Standards and Penalties for Non-compliance

When using continuous tasks, your application must comply with the [integration requirements and restrictions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/bgtask-design-formula#integration-requirements-and-restrictions). Any behavior that violates the requirements and affects user experience will be considered a violation. For details about violations and corresponding penalties, see [Violation and Penalty Policy](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/bgtask-design-formula#violation-and-penalty-policy).
