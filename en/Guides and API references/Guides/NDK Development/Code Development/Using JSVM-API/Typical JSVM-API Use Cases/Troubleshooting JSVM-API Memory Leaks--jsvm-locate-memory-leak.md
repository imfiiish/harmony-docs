---
title: "Troubleshooting JSVM-API Memory Leaks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/jsvm-locate-memory-leak
fileName: jsvm-locate-memory-leak
lang: en
section: "Guides and API references > Guides > NDK Development > Code Development > Using JSVM-API > Typical JSVM-API Use Cases"
updated: "2026-12-02 11:46:59"
---
# Troubleshooting JSVM-API Memory Leaks

JSVM memory usage includes native memory usage (C/C++ memory usage) and heap memory usage of the underlying JavaScript engine. The JavaScript engine maintains a heap to manage the JavaScript objects it generates, and the lifecycle of these objects is maintained by the JavaScript engine. Other memory is called native memory. When using JSVM, you may encounter these two types of abnormal memory growth.

This topic describes how to determine the memory leak type and how to locate the native memory leak and JavaScript engine heap memory leak.

#### Determining the Memory Leak Type

You can connect to the device via hdc and run the following command to sample the memory of the target app, then compare the memory changes over a period of time to qualitatively determine whether the issue is a Native memory leak or abnormal JS heap memory growth. In the following figure, under the Pss Total column, native heap corresponds to Native memory usage, and AnonPage other corresponds to JS heap memory usage.

```
hidumper --mem $(pidof dest_app)
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/rHMUolbfSFC1uIDE6kdjKA/en-us_image_0000002828670607.png?HW-CC-KV=V1&HW-CC-Date=20261205T130511Z&HW-CC-Expire=31536000000&HW-CC-Sign=9795EB10557EAABFC1C0E95E46BEBD0082F34AA60E94A928EF0746065FF48018)

#### Locating Native Memory Leaks

#### When to Use

1. OH_JSVM_CreateReference and OH_JSVM_DeleteReference are not called in pairs. As a result, references are not released.

```
JSVM_Value obj = nullptr;
OH_JSVM_CreateObject(env, &obj);
// Create a reference.
JSVM_Ref reference;
OH_JSVM_CreateReference(env, obj, 1, &reference);

// Use the reference.
JSVM_Value result;
OH_JSVM_GetReferenceValue(env, reference, &result);

// The reference is not released.
// OH_JSVM_DeleteReference(env, reference);
```

#### How to Locate

To analyze native memory leaks, you can use the memory analysis module of DevEco Studio. For details, see [Memory Analysis and Optimization](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-allocations-memory).

1. Use the **Allocation** module of Profiler to record the native memory information within a period of time.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/kSA20AKPT-CeyLz0Ri6mOg/en-us_image_0000002800270720.png?HW-CC-KV=V1&HW-CC-Date=20261205T130511Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D41989049744A6DEB580810CE72596E4E68845148CCECE1AD902EA0F4F67166)
2. Compare the memory changes in **Created & Existing** during this period. If the unreleased memory accounts for a large proportion and the value of **Count** is large, a memory leak may occur. In this case, check the call stack.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/WU6QDkqTQKeAdGah0sHE0A/en-us_image_0000002800110784.png?HW-CC-KV=V1&HW-CC-Date=20261205T130511Z&HW-CC-Expire=31536000000&HW-CC-Sign=C20D557CA06DE518EC1785D22946B05155988C26DD8C623FA2DF032AD6FAED58)

#### Locating JavaScript Engine Heap Memory Leaks

#### When to Use

1. Global variables are misused. As a result, DOM elements are not released.

```
const elements = [];
function createElements() {
  for (let i = 0; i < 1000; i++) {
    const el = document.createElement('div');
    document.body.appendChild(el);
    elements.push(el); // Even if the element is removed from the DOM, the array still holds the reference.
  }
}
```

#### How to Locate

Currently, JSVM provides OH_JSVM_OpenInspector to enable the inspector. For details, see [Using OH_JSVM_OpenInspector](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/jsvm-debugger-cpuprofiler-heapsnapshot#using-oh_jsvm_openinspector) and [Using Chrome Inspect](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/jsvm-debugger-cpuprofiler-heapsnapshot#using-chrome-inspect).

Use DevTools to take a snapshot of the heap memory in the target scenario (click the garbage collection button above before taking a snapshot). Compare the snapshots to find the unreleased JavaScript objects and their locations in the source code to further locate the cause of the unreleased heap memory.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/ThRebyHWRRGixXXFK4C5yg/en-us_image_0000002828550677.png?HW-CC-KV=V1&HW-CC-Date=20261205T130511Z&HW-CC-Expire=31536000000&HW-CC-Sign=763E2BE0E88DDC2541FDCBAB6F66D9553065A80A92D80E3152871DE510DE0428)

#### Automatically Exporting Heap Dumps on OOM with --heap-dump-on-oom

In addition to manually capturing heap snapshots with DevTools for comparison, JSVM can automatically export the current heap to a heap dump file when the JS heap runs out of memory (OOM). You can use this file to locate heap memory leaks after the event.

To enable this capability, pass --heap-dump-on-oom through argc/argv in JSVM_InitOptions when initializing JSVM. OH_JSVM_Init passes the engine arguments in argv to the underlying JS engine.

```
// Enable OOM heap dumps when initializing JSVM.
static int32_t TestJSVM()
{
  JSVM_InitOptions initOptions = {0};
  int argc = 2;
  const char* argv[2] = {
    "",
    "--heap-dump-on-oom",
  };
  initOptions.argc = &argc;
  initOptions.argv = const_cast<char**>(argv);
  // Initialize the JavaScript engine instance.
  JSVM_CALL(OH_JSVM_Init(&initOptions));
  // ... Create the VM/Env and execute application logic.
  return 0;
}
```

- --heap-dump-on-oom is a development and debugging option that adds performance overhead. Enable it temporarily only when locating JS heap memory leaks. Including this option in a production release is not recommended.
- When enabled, the engine writes the current heap snapshot to a heap dump file before the process exits if the JS heap reaches its limit and triggers OOM.
- The default output path is /data/app/el2/100/base/<package-name>/. For example, for the package com.example.Test, files are written to /data/app/el2/100/base/com.example.Test/. File names take the form xxx.rawheap. You can retrieve the files from the device using hdc for analysis.
- Before visual analysis, convert the xxx.rawheap heap dump to a .heapsnapshot file using js_rawheap_translator. For details, see js-rawheap-translator.
- Import the converted .heapsnapshot file into DevTools or DevEco Studio to locate unreleased JS objects and their reference chains.
