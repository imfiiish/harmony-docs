---
title: "User Experience on Application Power Consumption"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-power-consumption-experience
fileName: bpta-power-consumption-experience
lang: en
section: "Best practices > Application Quality > Power Consumption "
updated: "2026-11-23 13:53:15"
---
# User Experience on Application Power Consumption

#### Development Suggestions

Application power consumption is one of the important considerations when a user uses an application. As the mobile phone is easy to carry and portable, the battery life directly affects user experience and brand satisfaction. A longer battery life offers greater convenience in outdoor or travel scenarios. To improve the power consumption experience of your application and standardize the proper use of software and hardware resources throughout the application lifecycle, you can refer to the following suggestions during application development and testing.

The following scenarios are involved:

- Foreground: An application or atomic service is at the top of the device screen. Users can directly view and perform operations. Power consumption standards for foreground scenarios provide standards for the foreground frame rate, foreground drawing and rendering, and foreground resource usage of an application.
- Background: An application or atomic service is not at the top of the device screen. Users cannot directly view or perform operations. Power consumption standards for background scenarios provide use standards for the background tasks, background hardware resources, and background software resources.

This standard is applicable to the low-power design, development, and detection of applications and atomic services.

#### Experience Design on Application Power Consumption

User experience on application power consumption includes the user's perception and feedback on power consumption of an application when the user uses the application. High power consumption not only causes the device to heat up and shortens the battery life, but also may cause battery anxiety of the user, thereby undermining user experience and reducing a user's willingness to use the application. Therefore, how to maintain low power consumption during application running is an unavoidable topic during application development.

Tasks are classified into foreground tasks (visible) and background tasks (invisible) based on user experience. Low power consumption refers to reducing device energy consumption through technologies and strategies, thus extending battery life.

- Foreground task
  It refers to a task that directly interacts with users. They are usually displayed on the UI and respond to user operations in real time. This task has the following features:
  1. Interactive: Foreground tasks need to process user input, such as tapping, sliding, and text input, and update the UI in real time to reflect the operations.
  2. Real-time responsiveness: Foreground tasks respond promptly to user actions to ensure the fluidity and responsiveness of the UI.
  3. High resource usage: Because of the preceding features, foreground tasks typically consume more CPU, memory, and graphics processing resources.
- Background task
  It refers to a task that does not require direct interaction with a user or is executed only when the task is invisible to the user. This task has the following features:
  1. Non-interactivity: Background tasks are executed based on preset logic or scheduled tasks instead of processing direct user inputs.
  2. Low priority: Compared with foreground tasks, background tasks have lower priorities. OS schedules background tasks based on resource usage and other factors.
  3. Low resource usage: Background tasks do not need to update the UI in real time or process user input. Therefore, background tasks usually occupy less CPU, memory, and GPU resources. However, some background tasks (such as data synchronization and file download) may cause high overhead on network or storage resources.

To ensure good power consumption experience, you need to properly design and manage foreground and background tasks of your application to ensure that it runs with low power consumption.

#### Low-Power Design for Foreground Tasks

The foreground task power consumption refers to the power consumption generated when the application is visible to and interacts with a user. In this case, the application needs to process a large quantity of UI updates, event processing, computing tasks, network requests, and the like. These operations consume a lot of resources of CPU, memory, network, and screen, resulting in relatively high power consumption.

This section describes the low-power design in terms of the foreground frame rate, foreground drawing and rendering, and foreground resource usage.

**Frame rate**

For details about the low-power design for the frame rate, see [LTPO-based Low-Power Design](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-ltpo-description#section073373341913).

[LTPO](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-ltpo-description#section132241429121713) allows displays to dynamically adjust their refresh rates, which helps in reducing power consumption and achieving optimal performance. LTPO adaptation helps refine frame rate control, and reduce loads, occasional frame freezing, and power consumption.

The variable frame rate capability allows you to specify the frame rate in different scenarios. Typical use scenarios are as follows:

- Configure the frame rate parameter for property animations or explicit animations. For details, see Requesting Frame Rates for Animations.
- Request an independent frame rate for UI components. For details, see Requesting Frame Rates for UI Components.
- Request an independent frame rate for custom content (such as gaming) through XComponent on the native side. For details, see Requesting Frame Rates for Custom Content.

**Foreground drawing and rendering**

For details about the low-power design for foreground drawing and rendering, see [Low-Power Design in Power Saving and Dark Modes](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-low-power-design-in-dark-mode) and [HWC-based Low-Power Design](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-utilize-hwc-efficiently).

By default, HarmonyOS provides three power modes: normal, performance, and power saving. When the battery level of a device is low, the system can switch to the [power saving mode](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-low-power-design-in-dark-mode#section1335695914514) to reduce the power consumption of the device and prolong the battery use time. With the system power saving mode, an application can intelligently adjust its power consumption policy to adapt to a low battery level of the device, thereby prolonging the device battery life and providing a more stable and lasting use experience.

The [dark mode](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-low-power-design-in-dark-mode#section221914535123) uses fewer pixels and backlights, thereby reducing power consumption. Besides, this mode can turn off pixels on the OLED screen, which further reduces power consumption.

In addition to the CPU and GPU computing units, the system-based chip platform provides [Hardware Composer (HWC)](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-utilize-hwc-efficiently#li10223152812152) to assist the system in graphics rendering and display. HWC provides higher processing efficiency and lower power consumption in overlay layers. To fully utilize its hardware capabilities, HWC, as a dedicated hardware unit, must meet certain conditions. This helps in decreasing the load on the system's CPU and GPU, thereby reducing overheating and stutters.

**Foreground resource usage**

For details about the low-power design of foreground resources, see [Proper Use of Foreground Resources](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-properly-use-foreground-resources).

Improper use of system resources by applications running in the foreground may lead to fast power consumption or overheating. The low-power rules for using foreground resources can help you reduce power consumption for better user experience.

Currently, these rules provide suggestions in scenarios such as music playback, navigation and positioning, static scenarios, video playback, and network resources usage.

#### Low-Power Design for Background Tasks

The background task power consumption refers to the power consumption generated when the application is invisible and does not interact with a user. Compared with a foreground task, a background task usually does not need to process a large quantity of UI updates and events, and therefore power consumption is relatively low. However, the background task still needs to perform some necessary operations, such as data synchronization and status update, which also consume resources.

This section describes the low-power design in terms of the background tasks, and hardware and software resources usage.

**Background task**

For details about the low-power design for background tasks, see [Proper Use of Background Tasks](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-use-of-background-tasks).

If an application continues all the activities when running in the background, the power consumption of the device may be high and UI stutters may occur. To reduce the device power consumption and deliver a positive user experience, the system manages the application running in the background, for example, suspending or terminating its process. To ensure the normal use of features such as music playback and calendar reminders in the background, the system provides constrained background tasks to extend the running time of applications in the background.

**Background hardware resources**

For details about the low-power design for background hardware resources, see [Proper Use of Background Hardware Resources](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-use-of-background-hardware-resources).

Background hardware resources refer to the physical devices and related components required for background running and services. These resources are the basis for ensuring the stable running and efficient performance of the background system. By properly configuring, optimizing, and managing these resources, background system requirements can be met, thereby improving the overall performance and stability of the system, and reducing the overall power consumption of the device.

Currently, standards and suggestions are provided for using background hardware resources of CPU, Bluetooth, network, audio, GPS, and sensor.

**Background software resources**

For details about the low-power design for background software resources, see [Proper Use of Background Software Resources](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-use-of-background-software-resources).

Background software resources refer to the software systems that support background operations and services. These resources play an important role in ensuring the normal running of the background system, data processing, service logic implementation, and interaction with the front end. Proper use of these resources can improve the overall system performance and reduce the overall power consumption of the device.

Currently, standards and suggestions are provided for using background software resources, such as upload and download, audio playback, positioning and navigation, and system resources.

#### Key Indicators of Application Power Consumption

Based on the industry indicators and actual user experience, the power consumption of screen display, CPU, and GPU, and total power consumption are compared. The key indicators are as follows:

- Display power consumption: Screen display is one of the main reasons of power consumption. Key factors that affect display power consumption include screen brightness, display content, and refresh rate.

- CPU power consumption: A high-performance task usually requires more CPU computing capabilities, resulting in relatively high CPU power consumption. Key factors that affect the CPU power consumption include CPU working frequency, power consumption management policy, and task scheduling and allocation.
- GPU power consumption: It is similar to CPU power consumption. A high-performance graphics task causes relatively high GPU power consumption. Key factors that affect GPU power consumption include working frequency, workload, content drawing, resolution, and drawing frame rate.
- Total power consumption: Refers to the total power consumption of a device in a specific usage scenario, including screen display, CPU computing, GPU graphics processing, and others. It reflects the overall power consumption of a device.

By detecting and analyzing key indicators of application power consumption, you can reduce the total power consumption of your application and improve user experience. For details, see [Detection and Analysis of Application Power Consumption](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-power-consumption-analysis).
