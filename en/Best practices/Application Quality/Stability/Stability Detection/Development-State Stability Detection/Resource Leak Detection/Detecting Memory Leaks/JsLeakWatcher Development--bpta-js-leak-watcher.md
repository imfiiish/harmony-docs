---
title: "JsLeakWatcher Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-js-leak-watcher
fileName: bpta-js-leak-watcher
lang: en
section: "Best practices > Application Quality > Stability  > Stability Detection > Development-State Stability Detection > Resource Leak Detection > Detecting Memory Leaks"
updated: "2026-11-23 13:54:14"
---
# JsLeakWatcher Development

#### Overview

Common memory leak scenarios in JavaScript are also difficult to completely avoid in ArkTS development, primarily due to improper reference management. Although both languages are equipped with garbage collectors, they can only reclaim objects that are not reachable from any root. If an object is no longer needed but is still unexpectedly held by a reference chain, the garbage collector cannot reclaim the memory, resulting in a memory leak.

ArkTS object memory leaks usually have the following impacts:

1. Performance: If the memory usage of an app keeps increasing, the system frequently triggers garbage collection (GC) to release memory. However, during GC execution, the main thread of the app is suspended (based on the Stop-The-World mechanism), resulting in frame freezing and unsmooth scrolling. Long-term memory leaks also lead to severe memory fragmentation, reducing the efficiency of memory allocation and release. This further slows down the app's running speed and causes slow response.
2. Memory: If the leaked memory of an app continuously accumulates and reaches the upper limit of the ArkTS local heap/shared heap or the OOM threshold of the process, a JavaScript crash occurs.
3. Power consumption: Frequent GC in the system consumes a large number of CPU resources. Continuous high CPU usage causes the device to heat up and accelerates power consumption.
4. Feature: Some memory leaks may indirectly cause feature exceptions (such as incorrect ArkUI component status, resource conflicts, and repeated callback execution) due to residual object references.

This document describes the following content:

- Introduction to JsLeakWatcher
- Leak Detection Process of JsLeakWatcher
- Executing Commands to Enable JsLeakWatcher
- Scenario Case

#### How to Implement

#### Introduction to JsLeakWatcher

To help you quickly locate memory leaks of ArkTS objects, HarmonyOS provides the JavaScript leak detection ([@ohos.hiviewdfx.jsLeakWatcher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-jsleakwatcher)). You can easily integrate this API to periodically perform leak self-detection on ArkTS component objects with lifecycles in the system. When a memory leak is detected in an ArkTS component object, the leaked object is immediately recorded in a file.

You can import the generated leak information files (including **rawheap** and **jsleaklist** files. For details, see [Generated File Types](#section1528540111118)) to DevEco Studio (6.0.0 or later) for correlation analysis. You can directly redirect to the reference chain from the leaked object in the list to quickly find the root GC_ROOT that holds the leaked object, improving the efficiency of resolving leak issues and reducing the cost of demarcation and locating.

[@ohos.hiviewdfx.jsLeakWatcher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-jsleakwatcher) provides clear and easy-to-use ArkTS APIs. The main features are as follows:

1. Periodically performs a full GC operation on the target app to attempt to reclaim all ArkTS objects that are currently root-unreachable (ArkTS objects that are not held by GC_ROOT objects).
2. After the GC operation is complete, if the framework detects that there are still ArkTS objects that have not been reclaimed, it immediately generates an ArkTS heap snapshot (rawheap) file and a leaked object list (jsleaklist) file at that moment, and stores them in the app sandbox.
  ArkTS objects that have memory leaks usually occur because their reference relationships are not removed after use. As a result, the garbage collector cannot identify them as garbage and reclaim them.
  The common causes are as follows:
  1. Strong reference at the native layer: A persistent strong reference is created for the ArkTS object in Node-APIs. (For details about Node-APIs, see Node-API Overview. For details about how to create and destroy strong references, see napi_create_reference and napi_delete_reference.)
  2. Closure capture: An internal function holds a reference to an ArkTS object in the outer scope, even if the outer scope has exited.
  3. Global or module-level cache: Map and Array are used to cache ArkTS objects for a long time.

#### Leak Detection Process of JsLeakWatcher

1. After an app is started, it calls the enableLeakWatcher() API (for details about the API description, see jsLeakWatcher.enableLeakWatcher) to enable the ArkTS leak detection function.
2. Detection framework:
  1. Create a FinalizationRegistry object to monitor the registration lifecycle of five common ArkTS component objects with lifecycles in the system, and register the callback function for the end of the lifecycles. (The five types of objects include Ability, Window, NodeContainer, XComponent, and CustomComponent.)
    Add an asynchronous scheduled GC task to perform a full GC operation every 90 seconds and attempt to reclaim all currently unreachable ArkTS objects. In addition, add a scheduled dump task to perform a leak detection 5 seconds after the full GC operation.
  2. The component objects that attempt to be dereferenced (see dispose()) are recorded in list1. When the lifecycle of a component object ends, the FinalizationRegistry object reports the destruction of the component object through the callback function registered in step a and records the object in list2. The difference set between list1 and list2 (corresponding to LeakObjMap in the following figure) is recorded in the leaked object list file jsleaklist. Finally, the file is flushed to the app sandbox together with the ArkTS heap snapshot (rawheap) file.
3. When the app exits, the enableLeakWatcher API is called to disable the ArkTS leak detection function.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/vIhQ4cUFRDamdADhDJE_iQ/en-us_image_0000002795564520.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=62686F98362A8787DBCD94DAF193D8BB3D5C31BE0B6E2402036B4C5A8EBF1768)

#### Generated File Types

| File Type | Description |
| --- | --- |
| rawheap | Records information about all ArkTS objects that cannot be reclaimed during snapshot taking, including leaked objects and GC_ROOT reachable objects. The snapshot content includes the [node properties and reference chains](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-js-memleak-detection#section20115162052715) of ArkTS objects, covering the object types and involved code lines. |
| jsleaklist | Collects statistics on ArkTS leaked objects that cannot be reclaimed. After being imported to the DevEco Studio, the statistics can be matched with ArkTS objects in the **rawheap** file to view the properties of the ArkTS objects. |

#### Executing Commands to Enable JsLeakWatcher

Start version

The feature of enabling JsLeakWatcher by running commands is supported since HarmonyOS 7.0.

#### Feature Overview

JsLeakWatcher provides the zero-code development detection capability. You can enable the memory leak detection feature (disabled by default) by setting system parameters. You do not need to call the JsLeakWatcher API. Instead, you only need to set the corresponding system parameters to enable leak detection for the target app (signed with a debug signature). If you need to integrate the feature through code, see the steps in [Scenario Case](#section1726813110465).

#### How to Use

Set the system parameter **"hiviewdfx.hichecker.jsleakwatcher.leak.check"** to **"enable.+*Package name*"** to enable the detection feature. For example, if the app package name is **"com.example.demo"**, run the following command in the CLI:

```
hdc shell "param set hiviewdfx.hichecker.jsleakwatcher.leak.check enable.com.example.demo"
```

After the command is executed successfully, restart the app. The JsLeakWatcher leak detection feature will automatically take effect.

Replace the package name with the actual package name of the app to be debugged.

#### Specifications

Detection scope: When JsLeakWatcher is enabled without code, it supports leak detection for five common ArkUI components (XComponent, NodeContainer, Window, CustomComponent, and Ability) within the app. Compared with enabling JSLeakwatcher using APIs, this method lacks the capability to detect common ArkTS objects.

Detection mechanism: The system performs a full GC operation every 90 seconds and performs leak detection 5 seconds after the GC operation is performed. The generated leak information file is stored in the app sandbox directory. File path for flushing to disk: **/data/app/el2/100/base/***App package name***/files/jsleak/** Export command: **hdc file recv /data/app/el2/100/base/***App package name***/files/jsleak/ ./**

File processing: For details, see step 5 [Analyze the generated file](#li4311292112).

Disabling method: To disable the detection, run the **hdc shell "param set hiviewdfx.hichecker.jsleakwatcher.leak.check disable.com.example.demo"** command and restart the app, or directly restart the device.

Restrictions: This feature does not support release-signed apps on user-model devices. If debugging is required, ensure that the app uses the debug signature.

#### Scenario Case

#### When to Use

When you observe that the ArkTS memory usage of an app process keeps increasing, you need to locate the ArkTS memory-leaked objects that cannot be reclaimed by the GC mechanism and analyze the reference relationships, basic properties, and number of involved code lines of the objects.

#### How to Develop

1. Add dependencies.
  ```
  import { jsLeakWatcher } from '@kit.PerformanceAnalysisKit';
  ```
2. Enable the JsLeakWatcher detection feature.
  ```
  let config : Array<string> = [];
  jsLeakWatcher.enableLeakWatcher(true, config, (filepath: Array<string>) => {
    hilog.info(0x0000, 'testTag', `testJsLeakWatcher leakListFileName: ${filepath[0]}`);
    hilog.info(0x0000, 'testTag', `testJsLeakWatcher heapDumpFileName: ${filepath[1]}`);
  });
  ```
  Call **enableLeakWatcher()** and pass the callback function.
3. Export the files.
  When an ArkTS object leak is detected, the callback function set in step 2 is called, and the file path parameters of the ArkTS heap snapshot and leaked object list are passed. The following is an example of the log printed in the callback:
  ```
  11-07 11:45:22.634   17430-17430   A03D00/com.exa...herdemo/JSAPP  com.examp...cherdemo  I     testJsLeakWatcher leakListFileName: /data/storage/el2/base/haps/entry/files/1762487122452.jsleaklist
  11-07 11:45:22.634   17430-17430   A03D00/com.exa...herdemo/JSAPP  com.examp...cherdemo  I     testJsLeakWatcher heapDumpFileName: /data/storage/el2/base/haps/entry/files/1762487122452.rawheap
  ```
  The timestamp in the file name indicates the number of milliseconds from 00:00:00 UTC (Greenwich Mean Time) on January 1, 1970 to the current time. It is a globally unified time reference.
  The file path in the log is the app sandbox path. To export files from the actual physical path to the local host, see [Mappings Between Application Sandbox Paths and Physical Paths](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory#mappings-between-application-sandbox-paths-and-physical-paths).
4. Disable the JsLeakWatcher detection feature.
  If the required maintenance and debugging data has been captured and JsLeakWatcher is no longer needed to continuously generate leak files, you can call the following API to disable the maintenance and debugging feature of JsLeakWatcher:
  ```
  let config : Array<string> = [];
  jsLeakWatcher.enableLeakWatcher(false, config, () => {});
  ```
5. Analyze the generated file.
  1. Import the *.rawheap file to DevEco Studio for parsing.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/z6onFtaMQRmberQwYC2hBg/en-us_image_0000002824004559.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F729A7A0163140A683DCC0D854DDF3C3E765B3CE3B4CEB2147B5462308F56F3)
    Parsing result
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/JH4gfiZUSuaX06u5yw0ddA/en-us_image_0000002823964583.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=12AE89D5A439E474E6469F8A1F4A260C87D1F9CA5FC6F7AE32BDE4BA9321EF48)
    The preceding figure shows the ArkTS snapshot information, which records the properties of ArkTS objects, including member variables, memory usage, and type names.
    For details about ArkTS snapshots, see [Memory Leak Analysis: Snapshot](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-snapshot).
    For details about how to analyze ArkTS snapshots, see [Analyzing Snapshot Data](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-arkts-memory-leak-analysis#section87474517134).
  2. Import the *.jsleaklist file to DevEco Studio for parsing.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/F-BfA8LnSfiGx_fwQ-EXog/en-us_image_0000002795404586.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD8CF9ACB89790674AE1D49F7695FEBAD63BB9763187DAF9A32F2BCED987F0DA)
    After the parsing, the information about the leaked objects is displayed, which is a subset of the ArkTS heap snapshot. The analysis method is the same as that for analyzing the ArkTS snapshot.
    View the [app object name parsing](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-snapshot-basic-operations#section17661924162612) data and the line number of the code corresponding to the leaked object.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/r0tLUvYZSkqemnOST7DA5w/en-us_image_0000002795564526.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=43582BB540D63F33C7EAF446B4BF7D7FA653692E2AE5480EDBE09F0BD23DA273)
    View the [node properties and reference chain](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-snapshot-basic-operations#section1964818525439) of the leaked object.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/w5RyydQvT6quFJjeQ-XLyA/en-us_image_0000002823964577.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A754EAC792A762891FB00F508A304B85061A6C2531706E6C5A2EB20EE790E62)
    For details about the restrictions on importing the **jsleaklist** file to DevEco Studio, see [Importing Memory Snapshot Files Offline](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-snapshot-basic-operations#section6760173514388).

JsLeakWatcher affects app performance and is applicable only to the development, debugging, and pressure testing phases. Before releasing your app, ensure that JsLeakWatcher is not used.

Currently, the specification mechanism of JsLeakWatcher cannot ensure complete synchronization with the data in **rawheap**.

To analyze memory leaks, you are advised to observe several consecutive **jsleaklist** files and identify and analyze the objects that are consistently recorded.

#### Sample Code

- Performance Analysis Tool
