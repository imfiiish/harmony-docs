---
title: "Detecting Application Kill Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-runtime-appkilled-detection
fileName: bpta-stability-runtime-appkilled-detection
lang: en
section: "Best practices > Application Quality > Stability  > Stability Detection > Runtime-State Stability Detection > Detecting Application Abnormal Exit Issues"
updated: "2026-11-23 13:53:47"
---
# Detecting Application Kill Events

#### Overview

An app flash exit refers to the unexpected termination of an app during use. When an app behaves abnormally—such as consuming excessive system resources like CPU or memory—the system may forcibly kill selected apps according to specific rules to maintain overall device health. This is typically achieved by sending a SIGKILL signal (signal value: 9) from a service process to the app. By default, the operating system does not generate diagnostic information like stack logs for SIGKILL, which can result in an app flash exit without corresponding logs in the fault logger.

App exits generally fall into the following scenarios:

1. Scenarios with diagnostic logs
  1. The app encounters an exception or actively throws one, such as a CPP_CRASH exception triggered by SIGSEGV or SIGABRT. The system monitors such issues and generates diagnostic logs.
  2. The app experiences main thread blockage, lifecycle timeout, or unresponsive keystrokes, often resulting in a frozen UI and typically generating an APP_FREEZE log.
  3. If the app excessively uses resources, potentially triggering a system-governed kill. If the app's resource requests are within the system's tolerance range (not causing issues such as insufficient system resources or system freezes), for example, if the memory leak occurs at a slow rate, the system typically provides detailed RESOURCE_OVERLIMIT maintenance and testing information. If the app's resource requests are too fast, leading to insufficient system resources, for example, if a single app quickly requests more than one-third of the total system memory (RSS, ION, GPU memory), resulting in low system memory, the system will manage and control the app as well as provide some basic RESOURCE_OVERLIMIT maintenance and testing information.
2. Scenarios without diagnostic logs
  1. If the device experiences a system-wide resource shortage (such as low memory), the system may kill multiple apps consecutively under specific rules to rapidly alleviate pressure. In such cases, no diagnostic logs are generated.
  2. When a user manually terminates an app, for example, by clicking the clear button in the task list to clear all apps or swiping up to clear an app, no stack traces or other diagnostic logs are generated.
  3. When the exit system call is invoked, no stack traces or other diagnostic logs are generated.
    To detect [application kill events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-killed-events) at runtime, subscribe to them via HiAppEvent.

#### How to Implement

The kernel and certain service processes monitor overall system resources. Upon detecting exceptions, they select and kill apps. The system logs an event at every point where an app kill is triggered. These log events contain the UID, package name, foreground/background status, kill reason, and diagnostic information. After the HiView service process collects these log events, it parses the package name and checks it against each app's subscription status. If subscribed, the event is published to the corresponding app's sandbox directory, enabling the app to receive the kill event.

#### Constraints

1. To receive kill events, an app must subscribe via HiAppEvent.
2. Publishing kill events to apps is an asynchronous process. An app will receive the event only upon its next launch.
3. The system's kill mechanisms will continue to evolve with version iterations. The current set cannot be guaranteed to be exhaustive.

#### When to Use

The following scenarios may trigger an app kill within the system:

1. Exceeding of thresholds for the app's memory, CPU, I/O load, file handles, or threads.
2. Insufficient available memory on the device.
3. Abnormal power consumption, such as frequent wake-ups from Binder calls of the app, inability to freeze due to ongoing audio playback/recording, or abnormal usage of peripherals like GPS or Bluetooth.
