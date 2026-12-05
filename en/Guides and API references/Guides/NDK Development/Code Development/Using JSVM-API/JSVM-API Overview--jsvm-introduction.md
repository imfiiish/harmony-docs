---
title: "JSVM-API Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/jsvm-introduction
fileName: jsvm-introduction
lang: en
section: "Guides and API references > Guides > NDK Development > Code Development > Using JSVM-API"
updated: "2026-12-02 11:46:57"
---
# JSVM-API Overview

#### Introduction

HarmonyOS JSVM-API provides a set of stable APIs based on the standard JavaScript (JS) engine. It supports key functionalities such as creating and destroying engines, executing JS code, and implementing interaction between JS and C/C++ modules.

HarmonyOS JSVM-API provides a set of APIs written in C programming language that complies with C99.

HarmonyOS JSVM-API is not thread-safe. You need to ensure the thread safety of JSVM-API.

JSVM-API allows dynamically loaded JS code to be directly run during application runtime. With JSVM-API, you can also use C/C++ to implement core functionalities that demand high performance or closely rely on underlying system invocation, register C++ methods in JS code, and directly call them in JS code to improve the execution speed.

Unless otherwise specified, JSVM-API in this document refers to HarmonyOS JSVM-API.

JSVM-API only supports interaction between JS and C/C++. To implement interaction between ArkTS and C/C++, see [Node-API Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/napi-introduction).

#### JSVM-API Architecture

**Figure 1** JSVM-API architecture

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/YbDz6mDvQNSrNRn72joqBw/en-us_image_0000002800270716.png?HW-CC-KV=V1&HW-CC-Date=20261205T130511Z&HW-CC-Expire=31536000000&HW-CC-Sign=33E626F163F217FBB74D44DF543C26DBA8BD89EB7A7EE5CC8F038A4D66CEE336)

- Native Module: module developed using JSVM-API in C/C++.
- VM Life Cycle Manager: manages the JSVM_VM lifecycle.
- JS Context Manager: manages the JSVM_Env lifecycle.
- Context Snapshot: manages context snapshots to shorten the time used to create JS context.
- JS Code Execute: executes JS code.
- JS/C++ Interaction: implements interaction between JS and C++.
- Code Cache: caches the JS code to shorten the startup time for JS code execution.
- Debugger: debugs JS code.
- CPU Profiler: records the JS code execution time and helps analyze the JS code performance bottlenecks.
- Heap Snapshot: helps you perform JS heap memory analysis, identify memory issues, and make improvements.
- Heap Statistics: provides JS heap statistics, including the memory size and context count.
- Memory Adjustment: adjusts the external memory size and VM memory pressure to accelerate GC triggering.
- VM Information: manages JSVM_VM information.
- Standard JS Engine: standard JS engine.

#### JSVM-API Interaction Process

**Figure 2** Key interaction process of JSVM-API

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/b-G0APHJRGqbOs-WWV2amA/en-us_image_0000002800110780.png?HW-CC-KV=V1&HW-CC-Date=20261205T130511Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6EC4116E9AA398620EB4340C4E5AB3290496BD83459599C29230C54BE7A4D7F)

The interaction between JSVM-API and a native module is as follows:

1. **Initialization**: Initialize the JSVM and JS context on the native module and register native functions in JS code. The native functions are hooked to **GlobalThis**, which is the global context of the JS execution environment.
2. **Invocation**: When the JS side calls the methods registered in the JS global context via JSVM-API, the JS engine locates and invokes the corresponding C/C++ methods.
