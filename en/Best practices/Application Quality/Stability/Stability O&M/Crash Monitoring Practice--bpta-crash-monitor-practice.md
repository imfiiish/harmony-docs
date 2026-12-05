---
title: "Crash Monitoring Practice"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-crash-monitor-practice
fileName: bpta-crash-monitor-practice
lang: en
section: "Best practices > Application Quality > Stability  > Stability O&M"
updated: "2026-11-23 13:53:33"
---
# Crash Monitoring Practice

#### Overview

Crash means that an app suddenly stops or an error occurs during running, and the app cannot run properly.

The crash rate is a key metric for measuring app quality. Monitoring and resolving crash points are of great significance to maintain app stability:

- User experience: A crash directly affects user experience. As a result, a user cannot open or uninstall an application.
- User retention rate: App stability directly affects user retention. A low crash rate is a key metric.
- Data security: An app crash may cause data loss, affecting data integrity. In editing scenarios, reducing crashes is critical to user data protection.

You are advised to use either of the following methods to monitor application crash events:

1. HiAppEvent (Event Subscription)
  HiAppEvent records events such as faults, behavior, security, and statistics. You can use HiAppEvent to track and collect the data of an app.
  If you need to customize the crash data, you can use HiAppEvent to collect the data and upload it to a specified server.
2. AppGallery Connect Crash Service (Service Introduction)
  Subscribe to the Crash service to receive crash notifications. When an app crashes, you can receive notifications in a timely manner and analyze the detailed information. This helps you locate the root cause and quickly rectify the fault, improving app quality and user experience.

The two methods have the following similarities and differences in monitoring and collecting crashes.

|  | Similarities | Differences |
| --- | --- | --- |
| HiAppEvent | Supporting event dotting and subscription to multiple events, including crashes. It is a built-in system API. | Structured data can be collected and uploaded to a specified server. It can analyze and process data. |
| AppGallery Connect Crash Service | Supporting real-time monitoring and subscription to crash notifications. No SDK integration is required. | It supports transparent data transmission and one-stop services of AppGallery Connect. You can check visual data reports without code development. |

As for the programming language, both ArkTS and C/C++ support runtime crash monitoring. For details about C/C++ crashes, see [CppCrash Cases](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-app-crash-cpp-way).

#### Subscribing to Crash Events Using HiAppEvent

#### Introduction to HiAppEvent

HiAppEvent is a module that provides the event logging function for apps to log the fault, statistical, security, and user behavior events reported during running. Based on event information, you will be able to analyze the running status of apps and perform statistical analysis of key factors such as the number of visits, number of active users, and operation habits.

In the HiAppEvent API design, the system determines the callback time. When the callback is executed, you can obtain the structured data of the subscribed event.

#### Scenario and Event Type

Pay attention to the following quality problems when an application is in the runtime state:

1. APP_CRASH: Application crash event
2. APP_FREEZE: Application freeze event
3. RESOURCE_OVERLIMIT: Application resource leakage
4. ADDRESS_SANITIZER: Address sanitizer event
5. MAIN_THREAD_JANK: Main thread jank event

Currently, HiAppEvent can record the preceding events. For details about more events, see [hiAppEvent.event()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#hiappeventevent). By subscribing to related events, you can obtain related logs to locate and analyze problems.

This document focuses on the crash scenario. Specifically, after APP_CRASH or APP_FREEZE occurs in an app, the corresponding crash information is listened for and processed.

Use HiAppEvent to listen for app crashes. After the app crashes, the user re-accesses the app to process the crash information.

#### Procedure

For details about how to subscribe to crash events using HiAppEvent, see [Subscribing to Crash Events (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-crash-events-arkts) and [Subscribing to Crash Events (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-crash-events-ndk).

#### Using the AppGallery Connect Crash Service

#### Introduction to AppGallery Connect

AppGallery Connect is dedicated to providing one-stop services for app creation, development, distribution, operations, and engagement, and building a smart app ecosystem for all scenarios. AppGallery Connect integrates multiple services to simplify development and O&M, improve version quality, and help you attract users and increase revenue.

The Crash service of AppGallery Connect helps you quickly detect, locate, and resolve app crashes. It is easy to use and allows you to view visual data reports in real time without writing any code.

#### Procedure

The process of developing and using the Crash service in AppGallery Connect is as follows:

**Creating Your Project and App**

1. [Register as a Huawei developer](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-getstarted-0000001100316670#section27844983310) and complete identity verification.
2. A project is a container of your apps in AppGallery Connect. You can add different platform versions of an app to the same project. Sign in to AppGallery Connect, click **My projects**, and click **Add project**. For details, see [Creating a Project](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-createproject-0000001100334664#section1734611188612).
3. To use various services provided by AppGallery Connect, you need to create an app. On the page of the created project, click **Add app**. Note that the app bundle name must be the same as that in the DevEco Studio project. For details, please refer to [Creating a HarmonyOS App or Atomic Service](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-createharmonyapp-0000001945392297).

**Enabling the Crash Service**

1. Sign in to AppGallery Connect, find the created project, and select the app for which you want to enable the Crash service.
2. Choose **Quality** > **APMS** > **Exception management**. On the exception management page that is displayed, click **Enable now**.

**Testing the Crash Service**

After the configuration is complete, you need to test whether the Crash service is running properly. Manually create a crash and view the reported data in AppGallery Connect.

1. Manually trigger a crash by referring to the following example:
  ```
  let test:string = "{name:'xiaoming' age:10}";
  let result:object = JSON.parse(test);
  ```
2. Go to the Crash service in AppGallery Connect to view the crash data and analyze the crash.

**Analyzing the Crash**

1. Sign in to AppGallery Connect and click **My projects**.
2. Find the corresponding project in the project list and find the corresponding app in the app list of the project.
3. Choose **Quality** > **APMS** > **Exception management**.
4. Click the tabs of different types of crashes to view the corresponding crash events, such as **CPP_CRASH**, **JS_ERROR, OOM**, and **PROCESS_KILL**.
5. In the **Exception Crash List** area of a specific tab page, you can view the crash details. The Crash service extracts a key frame from the application crash stack log, and automatically integrates crashes whose crash code appears at a same location into a type of crash event. With the data provided by the service, you can analyze the reason for the crash. For details about the indicators and how to use the data, see [Crash](https://developer.huawei.com/consumer/en/doc/app/agc-help-apms-crash-0000002577579282).

ArkTS apps running on HarmonyOS ROM 3.0.0.25 or later do not need to integrate the SDK. You need to create an app and subscribe to the service before using it.
