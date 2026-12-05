---
title: "Node-API Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/napi-introduction
fileName: napi-introduction
lang: en
section: "Guides and API references > Guides > NDK Development > Code Development > Using Node-API for ArkTS/JS and C/C++ Language Interaction"
updated: "2026-12-02 11:46:57"
---
# Node-API Overview

#### When to Use

HarmonyOS Node-API is a mechanism extended from the [Node-API](https://nodejs.org/docs/latest-v18.x/api/n-api.html) specification of Node.js 18.x LTS. It provides the interaction capability between ArkTS/JS and C/C++ modules, and offers a set of stable, cross-platform APIs that can be used on different operating systems.

Unless otherwise specified, Node-API in this document refers to HarmonyOS Node-API.

For details about the differences between HarmonyOS Node-API and the Node-API specification of Node.js 18.x LTS, see [Node-API](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/napi).

Generally, ArkTS/JS is used for HarmonyOS application development. However, in compute-intensive scenarios, such as games and physical simulations, the existing C/C++ libraries are required to meet the requirements for performance and efficiency. Node-API encapsulates I/O, CPU-intensive, and OS underlying capabilities and exposes these capabilities in the form of C APIs. It uses the C/C++ module registration mechanism to mount properties and methods to ArkTS/JS objects to implement interaction between ArkTS/JS and C/C++. Node-API provides the following benefits:

- The system can open rich module functionalities of the framework layer to ArkTS/JS through the module registration mechanism of Node-API, and open the C/C++ capabilities to the ArkTS/JS layer of applications.
- You can encapsulate core capabilities in C/C++ and use them with ArkTS/JS APIs to improve the execution efficiency of your application.

#### Node-API Architecture

**Figure 1** Node-API architecture

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/d1swZmT3TkSfYQdQLGvyDQ/en-us_image_0000002828550667.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFF71C0515CD09E1FCD91281E991C27FF952C8619C8650C5363BF14518D916D8)

- Native module: a module developed using Node-API and imported to ArkTS.
- Node-API: implements the logic for interaction between ArkTS and C/C++ code.
- ModuleManager: manages native modules, including loading and locating native modules.
- ScopeManager: manages the lifecycle of **napi_value**.
- ReferenceManager: manages the lifecycle of **napi_ref**.
- Native engine: ArkTS engine abstraction layer, which unifies the API behavior of the ArkTS engine at the Node-API layer.
- ArkCompiler ArkTS Runtime: ArkTS runtime.

#### Key Interaction Process of Node-API

**Figure 2** Key interaction process of Node-API

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/LYllhRbARTSsVsQzJnvO0g/en-us_image_0000002828670599.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA848CC73FE168193F3ABB9F63187B52F8D08167334915B64C4D9C1E8284434A)

The interaction between ArkTS and C++ consists of the following two steps:

1. Initialization: When a native module is imported to ArkTS, the ArkTS engine calls the ModuleManager to load the .so file and dependencies of the module. When the module is loaded for the first time, the module registration is triggered. Then, the method properties defined by the module are embedded to an **exports** object and the object is returned.
2. Invocation: When an ArkTS method is called using the **exports** object, the ArkTS engine locates and calls the embedded C/C++ method.
