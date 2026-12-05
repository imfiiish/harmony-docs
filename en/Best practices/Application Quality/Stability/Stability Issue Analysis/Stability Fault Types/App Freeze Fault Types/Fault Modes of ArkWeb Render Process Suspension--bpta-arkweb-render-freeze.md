---
title: "Fault Modes of ArkWeb Render Process Suspension"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-arkweb-render-freeze
fileName: bpta-arkweb-render-freeze
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > App Freeze Fault Types"
updated: "2026-11-23 13:54:01"
---
# Fault Modes of ArkWeb Render Process Suspension

#### Introduction

This document provides guidance for HarmonyOS app developers to locate the app freeze (AppFreeze) issue caused by render suspension. For details about the detection principles and log description of the AppFreeze issue, see [App Freeze Detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appfreeze-guidelines).

#### Thread Execution Busy

#### Root Cause

This issue is usually caused by too many tasks delivered by the service. As a result, the thread execution is busy, or even the app is suspended.

#### Problem Analysis

For details, see the practice of locating the app freeze issue during the running of the stack top in the Ark. This type of issue is usually caused by too many tasks delivered by the service. In this case, the service needs to reduce the number of delivered tasks.

#### Keywords

The app runs slowly or even crashes. In the generated AppFreeze log, the total size of immediate/high/low events is too high. Generally, if the total number of tasks of the three types exceeds 400, the app may freeze.

#### Case Analysis

The following is an example of too many tasks being delivered.

**Symptom**

The app freezes or even crashes. The page cannot be scrolled, and the app does not respond to taps.

**Problem analysis**

First, check the AppFreeze log and find the keyword "Total size of Immediate/High/Low events". It is found that too many tasks are delivered.

```
 Total size of Immediate events : 14392
 High priority event queue information:
 Total size of High events : 1
 Low priority event queue information:
 Total size of Low events : 11
 Idle priority event queue information:
 Total size of Idle events : 1
 Total event size : 14470
Main handler dump end time: 2026-02-04 11:29:31.124
```

Enable ffrt to capture trace points (for details, see the method of capturing trace points using [hitrace](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hitrace)). Analyze and locate the fault based on the trace points. Search for onSubmitUV to find the related trace points and locate the name of the task thrown by the service. The service can locate the position where too many tasks are executed based on the task name.

The following figure shows the trace analysis.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/qtUkrFakQcOcsSOKxnryGQ/en-us_image_0000002795404040.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=246752A546706F1E2AFDFFA0256B5CB7D6D258E7FD37E7C8FEAFC56DE208A04B)

Search for the task name in the service code to determine the position where too many tasks are thrown and reduce the number of such tasks.

**Troubleshooting suggestion**

Search for tasks that are delivered too many times. The service needs to reduce the number of calls to such tasks based on the actual situation.

#### Time-Consuming JS Execution

#### Root Cause

Executing time-consuming JS code may cause the render process to to be suspended. As a result, the page freezes and cannot respond to operations such as swiping and tapping.

#### Problem Analysis

To solve this type of problem, you need to analyze the JS stack first. You can call the [onRenderProcessNotResponding()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onrenderprocessnotresponding12) API to obtain the complete JS stack and view the root cause.

#### Case Analysis

In this case, an app that can trigger time-consuming JS operations is constructed to describe the problem. The following figure shows the case.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/xS-figZFS_6KcSRclOWNrg/en-us_image_0000002823964029.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=16CE1C506F6DBBDD880670EA6BDA4310A0451A5915AEADC32B6380A4B20F41E5)

**Symptom**

Tap the button to trigger the time-consuming JS service. The page is suspended, and operations such as selecting the example text and swiping are blocked.

**Problem analysis**

According to the callback function of **onRenderProcessNotResponding**, the specific JS stack can be viewed.

```
05-27 16:17:58.866   24005-24005   A03D00/com.tes..._freeze/JSAPP  com.test.js_freeze    I     onRenderProcessNotResponding: [jsStack]= startInfiniteLoop (resource://rawfile/test.html:28:9)
                                                                                               executeHeavyJS (resource://rawfile/test.html:25:9)
                                                                                               <anonymous>:1:1, [process]=24151, [reason]=0,
```

Check the corresponding JS code. The time-consuming code is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/hZ7eMxNORAG753Uo-JkWXA/en-us_image_0000002795404038.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=591FD82EBDA1FB1EAB9CAC2D1FD3AA47A68F58078CEB996E5DCDD7EC716ADEB9)

**Troubleshooting suggestion**

It is recommended that the app use the [onRenderProcessNotResponding()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onrenderprocessnotresponding12) API of the **Web** component and then locate the time-consuming JS code based on the JS stack.
