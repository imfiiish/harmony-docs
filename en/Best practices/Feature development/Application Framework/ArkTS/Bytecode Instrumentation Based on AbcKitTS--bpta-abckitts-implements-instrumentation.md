---
title: "Bytecode Instrumentation Based on AbcKitTS"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-abckitts-implements-instrumentation
fileName: bpta-abckitts-implements-instrumentation
lang: en
section: "Best practices > Feature development > Application Framework > ArkTS"
updated: "2026-11-23 13:48:53"
---
# Bytecode Instrumentation Based on AbcKitTS

#### Overview

AbcKitTS is a TypeScript tool library designed for analyzing and modifying Ark bytecode. It provides simple yet powerful bytecode operation APIs, enabling you to accurately locate target methods, intercept API calls, inject callback logic, and flexibly create and modify bytecode instructions, thereby achieving efficient aspect-oriented programming (AOP). This document will delve into the frequent application patterns of AbcKitTS in AOP based on actual service scenarios, and share best practices and implementation techniques.

For lightweight service requirements, you can refer to [Aspect-Oriented Programming Based on the Aspect Plug-in Library](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-aspect-implements-aop) configured using decorators. This approach fully encapsulates the underlying bytecode technology, enabling you to quickly implement aspect-oriented features in a declarative manner, achieving truly "zero-intrusion" development.

#### How to Implement

Before diving into practices, you are advised to be familiar with the basic principles of [Ark bytecode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-bytecode) through official documentation and acquire the fundamental skills of [Disassembler](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/tool-disassembler), so that you can better understand the subsequent content.

#### Underlying Architecture

AbcKitTS is an encapsulated TypeScript tool library for Ark bytecode based on [libabckit](https://gitcode.com/openharmony/arkcompiler_runtime_core/blob/master/libabckit/README.md) in C++, designed to improve your bytecode instrumentation efficiency. By providing easy-to-use APIs, it abstracts complex underlying bytecode operations into a simple development experience.

#### Core Design: Flattened Metadata Model

AbcKitTS uses AbcManager to manage bytecode files in a unified manner and provides chain query APIs for you to quickly locate target methods. Its metadata model is uniquely designed: Although the underlying follows the "tree structure" of the source program, it provides a flattened query view externally, greatly simplifying the data retrieval process.

AbcManager is a unified bytecode operation manager, which can be used for loading, querying, and modifying bytecode.

Take the nested structure of **namespace a { namespace b { ... } }** as an example. In the **AbcNamespace[]** list of **AbcModule**, two independent namespace data records are saved. You can directly access them without nested traversal.

The following describes the metadata structure.

| Node Type | Mapping | Design Feature |
| --- | --- | --- |
| AbcModule | ets/ts source file | Contains all namespaces, classes, and top-level functions (including anonymous callback functions) in the file. Holds the special entry function **func_main_0**, which records the execution and declaration of top-level statements in the file. |
| AbcNamespace | Namespace | Uses a flattened design and holds only the top-level functions within the namespace. The internal classes are held by AbcModule. |
| AbcClass | Class definition | Holds class methods, excluding the anonymous callback functions defined within the methods, which are stored in AbcModule. |
| AbcFunction | Function/Method | Blocks can be traversed, and instructions can be directly traversed. During underlying parsing, the parsing is performed layer by layer from the outer block to the inner instruction. |
| Block | Code block | A function body consists of multiple blocks (at least three: **startBlock**, **endBlock**, and the successor block of **startBlock**). Code branch statements (such as **if-else** and **try-catch**) can be constructed. This is commonly used in code structure reconstruction scenarios such as input parameter verification, return value verification, and exception capture. |
| Instruction | Instruction sequence | Basic execution unit of bytecode. Most instrumentation features are implemented by creating or modifying instructions. |

#### Instruction Operations: Key Points of IsaKit Design

IsaKit is a core instruction operation tool provided by AbcKitTS. It is used to operate the block and instruction of a method.

Pay special attention to the following when using IsaKit:

- Scope limitation: IsaKit must be obtained through an AbcFunction instance. Different methods have their own IsaKit instances.
- Confusion avoiding: In scenarios such as callback function analysis, do not mix up IsaKit across methods. Otherwise, instruction operations may be disordered.

This section covers the following content:

- How to Develop: describes the development procedure applicable to all scenarios.
- Example Scenarios: describes how to use AbcKitTS in actual development scenarios.
  - Lifecycle function logging
  - Function duration statistics
  - Privacy API monitoring
  - Method call site replacement
  - Key attribute modification
  - Event listening tracking
  - Method input parameter verification
- Sample Code: provides project code referenced in this document.

#### How to Develop

To use AbcKitTS to perform instrumentation on a HarmonyOS project, you need to complete two steps: **write instrumentation code** and **register a plug-in**. The instrumentation code varies depending on the specific service logic. This document will describe the implementation methods in detail in [Example Scenarios](#section21172491410) based on different service scenarios.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/JV2PenZzRwijP2sN61Xw3g/en-us_image_0000002823964549.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2924995C1369044D88D8E6E9568B047EE5BA226E29B559517DB45B1B09321A1)

#### Writing Instrumentation Code

When writing TypeScript instrumentation code, you can create a TypeScript sub-project in the root directory of the project to develop the instrumentation logic code.

```
.
├──entry/src/main/ets                      // entry module
│  └──... 
├──abckitTask                              // abckitTask directory
│  └──src 
│  │  ├──task                              // instrumentation code
│  │  │  ├──CallReplaceTask.ts             // Method call point replacement
│  │  │  ├──DurationTask.ts                // Function duration statistics
│  │  │  ├──EventCbTask.ts                 // Event listening tracking
│  │  │  ├──KeyAttributeModifyTask.ts      // Key attribute modification
│  │  │  ├──LifeCycleTask.ts               // Lifecycle function logging
│  │  │  ├──MethodParameterValidateTask.ts // Method input parameter verification
│  │  │  └──PrivacyApiScanTask.ts          // Privacy API monitoring
│  │  └──index.ts                          // instrumentation Entry Point
│  └──package.json                         // Node.js configuration
│  └──tsconfig.json                        // TypeScript project configuration
├──hvigorfile.ts                           // registering a Plug-in
├──...
└──README.md
```

1. Initialize the instrumentation task project and configure **package.json**.
  ```
  {
    "name": "abckit-ts-task",
    "version": "1.0.0",
    "description": "",
    "main": "index.js",
    "scripts": {
      "test": "echo \"Error: no test specified\" && exit 1"
    },
    "author": "",
    "license": "ISC",
    "devDependencies": {
      "@types/node": "^25.5.0",
      "typescript": "^5.9.3"
    },
    "dependencies": {
      "@hadss/abckit-ts": "1.0.0-rc.0"
    }
  }
  ```
  Configure **tsconfig.json**.
  ```
  {
    "compilerOptions": {
      "target": "es2020",
      "moduleResolution": "node",
      "module": "commonjs",
      "esModuleInterop": true,
      "allowSyntheticDefaultImports": true,
      "outDir": "./dist",
      "rootDir": "./src",
      "strict": true
    },
    "include": [
      "src/**/*"
    ],
    "exclude": [
      "node_modules"
    ]
  }
  ```
  Install the dependencies.
  ```
  npm install
  ```
2. Write an instrumentation task.
3. Compile an entry script.
  You are advised to use the **worker_threads** subthread to execute the instrumentation task. This can prevent memory access exceptions that may occur during cross-environment calls of DevEco Studio, Hvigor, and the native environment.
  ```
  import { CallReplaceTask } from './task/CallReplaceTask';
  import { DurationTask } from './task/DurationTask';
  import { EventCbTask } from './task/EventCbTask';
  import { KeyAttributeModifyTask } from './task/KeyAttributeModifyTask';
  import { LifeCycleTask } from './task/LifeCycleTask';
  import { MethodParameterValidateTask } from './task/MethodParameterValidateTask';
  import { PrivacyApiScanTask } from './task/PrivacyApiScanTask';
  import { AbcManager } from '@hadss/abckit-ts';
  
  const fs = require('fs');
  const abcPath = process.argv[2];
  const outPath = `${abcPath}.bak`;
  
  export function runTest(path: string, writePath: string): void {
    const abcManager = new AbcManager(path);
    new DurationTask(abcManager).run();
    new EventCbTask(abcManager).run();
    new CallReplaceTask(abcManager).run();
    new KeyAttributeModifyTask(abcManager).run();
    new LifeCycleTask(abcManager).run();
    new MethodParameterValidateTask(abcManager).run();
    new PrivacyApiScanTask(abcManager).run();
    abcManager.writeAbc(writePath);
    fs.renameSync(writePath, path);
  }
  
  try {
    runTest(abcPath, outPath);
    process.exit(0);
  } catch (err) {
    throw err;
  }
  ```
4. Compile and build the **abckitTask** project.
  ```
  cd abckitTask && npx tsc
  ```
  By now, you have prepared the instrumentation task entry **dist/index.js** for the Hvigor plug-in.

#### Registering the Plug-in

AbcKitTS instrumentation APIs are developed based on the Hvigor plug-in. For details, see [Developing an Hvigor Plugin](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-plugin).

This best practice is developed based on the **hvigorfile** script. The **aspectPlugin()** function is defined in **hvigorfile.ts**.

```
import { hvigor, HvigorNode, HvigorPlugin } from '@ohos/hvigor';
import { appTasks, OhosPluginId, OhosHapContext, OhosHspContext, OhosHarContext } from '@ohos/hvigor-ohos-plugin';

const { spawnSync } = require('child_process');

type OhosContext = OhosHapContext | OhosHspContext | OhosHarContext;

export default {
  system: appTasks,
  plugins: [
    aspectPlugin(),
  ],
};

function aspectPlugin(): HvigorPlugin {
  return {
    pluginId: 'aspectPlugin',
    apply(node: HvigorNode) : void {
      hvigor.nodesEvaluated(async () => {
        const hotReload = hvigor.getParameter().getExtParam('hotReload');
        if (hotReload) {
          return;
        }
        node.subNodes(subNode => {
          const context = (
            subNode.getContext(OhosPluginId.OHOS_HAP_PLUGIN) ??
            subNode.getContext(OhosPluginId.OHOS_HSP_PLUGIN) ??
            subNode.getContext(OhosPluginId.OHOS_HAR_PLUGIN)
          ) as OhosContext | undefined;
          if (!context) {
            return;
          }
          context.transformAbc(async (abcPath: string, config: any) => {
            console.log('[Final] Abckit Task Start! ');
            const child = spawnSync('node', ['./abckitTask/dist/index.js', abcPath]);
            if (child.status !== 3221225477 && child.status !== 0) {
              throw new Error(child.status);
            }
            console.log('[Final] Abckit Task Completed! ABC File generated.');
          });
        });
      });
    },
  };
}
```

1. AbcKitTS does not support the HotReload mode.

2. **OHOS_HAR_PLUGIN**, **OHOS_HSP_PLUGIN**, and **OHOS_HAP_PLUGIN** correspond to the HAR, HSP, and HAP package types, respectively.

3. The **transformAbc** API is based on the Hvigor framework to process the **abc** file path.

4. To avoid memory access exceptions that may occur when DevEco Studio, Hvigor, and the native environment are invoked, you are advised to use the **worker_threads** subthread to execute the instrumentation task.

#### Example Scenarios

**Scenario 1: lifecycle function logging**

**Description:**

During development, you need to monitor the lifecycle. By adding logging to key lifecycle functions, you can effectively trace component behavior and quickly locate issues.

The following example uses the component **CompA** to demonstrate instrumentation in the [aboutToAppear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#abouttoappear) lifecycle function.

The ArkTS source code is as follows:

```
aboutToAppear(): void {
  // Insert here: Set message to `Module[path: &entry/src/main/ets/pages/scene/LifeCycle&] - struct[name: ComponentA]
  // - aboutToAppear is executed.`
}
```

**Procedure:**

1. Initialize the AbcManager instance.
2. Locate a target function.
3. Perform pre-instrumentation.
4. Output the abc file.
  The code is as follows:
  ```
  class Context {
    static readonly PROJECT_MODULE: string = 'entry';
    static readonly QUERY_PATH: string = 'src/main/ets/pages/scene/LifeCycle';
    static readonly QUERY_CLASS_NAME: string = 'ComponentA';
    static readonly QUERY_FUNCTION_NAME: string = 'aboutToAppear';
    static readonly ATTRIBUTE_NAME: string = 'message';
    static apiCallLog(moduleName: string, className: string): string {
      return `Module[path: ${moduleName}] - struct[name: ${className}] - aboutToAppear is executed.`;
    }
  }
  
  export class LifeCycleTask {
    manager: AbcManager;
    targetFunc: AbcFunction | null = null;
  
    /**
     * step1. init AbcManager
     *
     * @param manager AbcManager
     */
    constructor(manager: AbcManager) {
      this.manager = manager;
    }
  
    run(): void {
      this.getTargetFunction();
      this.transform();
      this.manager.flush();
    }
  
    /**
     * step2. Position objective function
     */
    getTargetFunction(): void {
      const functions = this.manager.query()
        .projectModule(Context.PROJECT_MODULE)
        .path(Context.QUERY_PATH)
        .className(Context.QUERY_CLASS_NAME)
        .functionName(Context.QUERY_FUNCTION_NAME)
        .getFunction();
      if (functions.length === 0) {
        throw new Error('LifeCycle Task function not found');
      }
      this.targetFunc = functions[0];
    }
  
    /**
     * step3. Perform pre-instrumentation.
     */
    transform(): void {
      if (!this.targetFunc) {
        return;
      }
      const isaKit = this.targetFunc.getIsaKit();
      const instructions: Instruction[] = [];
      const params = this.targetFunc.getParameters();
      const moduleName = this.targetFunc.getParentModule().getName();
      const className = this.targetFunc.getParentClass() == null ? '' : this.targetFunc.getParentClass().getName();
      const loadStringInst = isaKit.createLdaString(Context.apiCallLog(moduleName, className));
      const stobjbynameInst = isaKit.createStObjByName(loadStringInst, Context.ATTRIBUTE_NAME, params[params.length - 1]);
      instructions.push(loadStringInst);
      instructions.push(stobjbynameInst);
      this.targetFunc.insertBefore(instructions);
      this.targetFunc.apply();
    }
  }
  ```

**Scenario 2: function duration statistics**

**Description:**

You can perform wraparound instrumentation on function definition sites to locate performance issues in the source code.

The following example performs wraparound instrumentation on the **aboutToAppear** method in the **CompA** component to collect statistics on the method execution duration.

The ArkTS source code is as follows:

```
async aboutToAppear(): Promise<void> {
  // Insert here
  // Assign startTime with Date.now()
  await this.pseudoSyncOperation();
  // Assign endTime with Date.now()
  // Set message to `durations(ms): ${endTime}-${startTime}`
}
```

**Procedure:**

1. Initialize the AbcManager instance.
2. Locate a target function.
3. Perform wraparound instrumentation.
4. Output the abc file.

The code is as follows:

```
class Context {
  static readonly PROJECT_MODULE: string = 'entry';
  static readonly QUERY_PATH: string = 'src/main/ets/pages/scene/FunctionDuration';
  static readonly QUERY_CLASS_NAME: string = 'CompA';
  static readonly QUERY_FUNCTION_NAME: string = 'aboutToAppear';
  static readonly API_IMPORT_NAME: string = 'geoLocationManager';
  static readonly API_FUNCTION_NAME: string = 'getCurrentLocation';
  static readonly REPLACE_MESSAGE: string = 'duration(ms): ';
  static readonly ATTRIBUTE_NAME: string = 'message';
  static readonly REPLACE_IMPORT_NAME: string = 'Date';
  static readonly REPLACE_FUNCTION_NAME: string = 'now';
}

export class DurationTask {
  manager: AbcManager;
  targetFunc: AbcFunction | null = null;

  /**
   * step1. init AbcManager
   *
   * @param manager AbcManager
   */
  constructor(manager: AbcManager) {
    this.manager = manager;
  }

  run(): void {
    this.getTargetFunction();
    this.doTransform();
    this.manager.flush();
  }

  /**
   * step3. Perform the wraparound instrumentation operation.
   */
  doTransform(): void {
    const startTimeInst = this.doInsertBefore();
    this.doInsertAfter(startTimeInst);
    this.targetFunc?.apply();
  }

  doInsertAfter(startTimeInst: Instruction): void {
    if (!this.targetFunc) {
      return;
    }
    const isaKit = this.targetFunc.getIsaKit();
    for (const inst of this.targetFunc.getInstructions()) {
      const isReturn = isaKit.iGetOpcode(inst) === IsaApiDynamicOpcode.ABCKIT_ISA_API_DYNAMIC_OPCODE_RETURN ||
        isaKit.iGetOpcode(inst) === IsaApiDynamicOpcode.ABCKIT_ISA_API_DYNAMIC_OPCODE_RETURNUNDEFINED;
      if (isReturn) {
        const afterInsts = this.createAfterInsts(startTimeInst, isaKit);
        isaKit.iInsertBefore(inst, afterInsts);
      }
    }
  }

  createAfterInsts(startTimeInst: Instruction, isaKit: IsaKit): Instruction[] {
    const instructions: Instruction[] = [];
    if (!this.targetFunc) {
      return instructions;
    }

    const endTimeInsts = this.createTimeInstructions();
    const subInst = isaKit.createSub2(startTimeInst, endTimeInsts[endTimeInsts.length - 1]);

    const durationStrInst = isaKit.createLdaString(Context.REPLACE_MESSAGE);
    const addInst = isaKit.createAdd2(subInst, durationStrInst);

    const params = this.targetFunc.getParameters();
    const stobjbynameInst = isaKit.createStObjByName(addInst, Context.ATTRIBUTE_NAME, params[params.length - 1]);

    instructions.push(...endTimeInsts);
    instructions.push(...[subInst, durationStrInst, addInst, stobjbynameInst]);
    return instructions;
  }

  doInsertBefore(): Instruction {
    const startTimeInsts = this.createTimeInstructions();
    this.targetFunc?.insertBefore(startTimeInsts);
    return startTimeInsts[startTimeInsts.length - 1];
  }

  createTimeInstructions(): Instruction[] {
    const instructions: Instruction[] = [];
    if (!this.targetFunc) {
      return instructions;
    }
    const isaKit = this.targetFunc.getIsaKit();
    const tryldglobalbyname = isaKit.createTryLdGlobalByName(Context.REPLACE_IMPORT_NAME);
    const ldobjbyname = isaKit.createLdObjByName(tryldglobalbyname, Context.REPLACE_FUNCTION_NAME);
    const callthis0 = isaKit.createCallThis0(ldobjbyname, tryldglobalbyname);

    instructions.push(tryldglobalbyname);
    instructions.push(ldobjbyname);
    instructions.push(callthis0);

    return instructions;
  }

  /**
   * step2. Position objective function
   */
  getTargetFunction(): void {
    const functions = this.manager.query()
      .projectModule(Context.PROJECT_MODULE)
      .path(Context.QUERY_PATH)
      .className(Context.QUERY_CLASS_NAME)
      .functionName(Context.QUERY_FUNCTION_NAME)
      .getFunction();
    if (functions.length === 0) {
      throw new Error('Duration Task function not found.');
    }
    this.targetFunc = functions[0];
  }
}
```

**Scenario 3: privacy API monitoring**

**Description:**

You can analyze and trace call site positions to monitor the calls to key APIs.

The following example shows how to monitor the calls to the geographical location access operation and perform pre-instrumentation on the call to the [geoLocationManager.getCurrentLocation()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetcurrentlocation) method.

The ArkTS source code is as follows:

```
getLocation(): void {
  const request: geoLocationManager.SingleLocationRequest = {
    locatingPriority: geoLocationManager.LocatingPriority.PRIORITY_LOCATING_SPEED,
    locatingTimeoutMs: CommonConstants.LOCATING_TIMEOUT_MS
  };
  // Insert here: Set message to `Module[path: &entry/src/main/ets/pages/scene/PrivacyApi&]
  // - struct[name: getLocation] - getCurrentLocation is executed.`
  geoLocationManager.getCurrentLocation(request).then((location: geoLocationManager.Location) => {
    this.longitude = location.longitude;
    this.latitude = location.latitude;
  }).catch((err: BusinessError) => {
    Logger.error(TAG, `getLocation failed, code: ${err.code}, message: ${err.message}`);
    LocationErrorUtil.locationFailedAlert(this.getUIContext(), err.code);
  });
}
```

**Procedure:**

1. Initialize the AbcManager instance.
2. Collect a target function.
3. Scan the function instructions to locate the API call site.
4. Perform pre-instrumentation.
5. Output the abc file.
  The code is as follows:
  ```
  class Context {
    static readonly PROJECT_MODULE: string = 'entry';
    static readonly QUERY_PATH: string = 'src/main/ets/pages/scene/PrivacyApi';
    static readonly QUERY_CLASS_NAME: string = 'PrivacyApiPage';
    static readonly QUERY_FUNCTION_NAME: string = 'getLocation';
    static readonly API_IMPORT_NAME: string = 'geoLocationManager';
    static readonly API_FUNCTION_NAME: string = 'getCurrentLocation';
    static readonly ATTRIBUTE_NAME: string = 'message';
    static apiCallLog(moduleName: string, className: string): string {
      return `Module[path: ${moduleName}] - struct[name: ${className}] - getCurrentLocation is executed.`;
    }
  }
  
  export class PrivacyApiScanTask {
    manager: AbcManager;
    targetFunc: AbcFunction | null = null;
  
    /**
     * step1. init AbcManager
     *
     * @param manager AbcManager
     */
    constructor(manager: AbcManager) {
      this.manager = manager;
    }
  
    run(): void {
      this.getTargetFunction();
      this.transform();
      this.manager.flush();
    }
  
    /**
     * step2. Collect objective functions
     */
    getTargetFunction(): void {
      const functions = this.manager.query()
        .projectModule(Context.PROJECT_MODULE)
        .path(Context.QUERY_PATH)
        .className(Context.QUERY_CLASS_NAME)
        .functionName(Context.QUERY_FUNCTION_NAME)
        .getFunction();
      if (functions.length === 0) {
        throw new Error('PrivacyApiScan Task function not found');
      }
      this.targetFunc = functions[0];
    }
  
    isTargetApiCall(callInst: Instruction, params: { importName: string; functionName: string }): boolean {
      if (!this.targetFunc) {
        return false;
      }
      if (!this.targetFunc.getIsaKit().iIsCall(callInst)) {
        return false;
      }
  
      const input0 = this.targetFunc.getIsaKit().iGetInput(callInst, 0);
      const isTargetFunction = input0 && this.targetFunc.getIsaKit().iGetOpcode(input0) ===
        IsaApiDynamicOpcode.ABCKIT_ISA_API_DYNAMIC_OPCODE_LDOBJBYNAME &&
        this.targetFunc.getIsaKit().iGetString(input0) === params.functionName;
      if (!isTargetFunction) {
        return false;
      }
  
      const input1 = this.targetFunc.getIsaKit().iGetInput(callInst, 1);
      if (!input1) {
        return false;
      }
      const isTargetImport = this.targetFunc.getIsaKit().iGetOpcode(input1) ===
        IsaApiDynamicOpcode.ABCKIT_ISA_API_DYNAMIC_OPCODE_LDEXTERNALMODULEVAR &&
        this.targetFunc.getIsaKit().iGetImportDescriptor(input1).getAlias() === params.importName;
      return isTargetImport;
    }
  
    /**
     * step3. Scans function instructions to locate API call points.
     * step4. Perform pre-instrumentation operations.
     */
    transform(): void {
      const instructions = this.targetFunc?.getInstructions();
      if (!instructions || !this.targetFunc) {
        return;
      }
  
      for (const inst of instructions) {
        if (!this.isTargetApiCall(inst, { importName: Context.API_IMPORT_NAME, functionName: Context.API_FUNCTION_NAME })) {
          continue;
        }
  
        const isaKit = this.targetFunc.getIsaKit();
        const instructionsInsert: Instruction[] = [];
        const params = this.targetFunc.getParameters();
        const moduleName = this.targetFunc.getParentModule().getName();
        const loadStringInst = isaKit.createLdaString(Context.apiCallLog(moduleName, this.targetFunc.getName()));
        const stobjbynameInst = isaKit.createStObjByName(loadStringInst, Context.ATTRIBUTE_NAME, params[params.length - 1]);
        instructionsInsert.push(loadStringInst);
        instructionsInsert.push(stobjbynameInst);
  
        isaKit.iInsertBefore(inst, instructionsInsert);
      }
      this.targetFunc?.apply();
    }
  }
  ```

The position of the call site is usually uncertain during call site analysis. Therefore, full instruction scanning needs to be performed on the methods within the specified range. The more precise the range, the less time it takes to locate the call site.

**Scenario 4: method call site replacement**

**Description:**

During service logic development, the issues that occur in the source code or third-party library may be urgently rectified. In this case, you can replace call sites to enhance APIs.

The following example replaces the call to the system API **geoLocationManager.getCurrentLocation()** with the call to the custom method **GeoUtils.getLocation()**.

The ArkTS source code is as follows:

**geoLocationManager.getCurrentLocation()** is the API to be replaced.

```
getLocation(): void {
  const request: geoLocationManager.SingleLocationRequest = {
    locatingPriority: geoLocationManager.LocatingPriority.PRIORITY_LOCATING_SPEED,
    locatingTimeoutMs: CommonConstants.LOCATING_TIMEOUT_MS
  };
  // Replace here: Replace geoLocationManager.getCurrentLocation with GeoUtils.getLocation
  geoLocationManager.getCurrentLocation(request).then((location: geoLocationManager.Location) => {
    this.longitude = location.longitude;
    this.latitude = location.latitude;
    this.message = TimeUtil.getNowWithHMS() + Context.MESSAGE_INFO;
  }).catch((err: BusinessError) => {
    Logger.error(TAG, `getLocationAddress failed, code: ${err.code}, message: ${err.message}`);

    if (err.message === CommonConstants.CALL_TOO_FAST) {
      this.message = TimeUtil.getNowWithHMS() + ': ' + err.message;
    } else {
      LocationErrorUtil.locationFailedAlert(this.getUIContext(), err.code);
    }
  });
};
```

**GeoUtils.getLocation()** is the target API.

```
export class GeoUtils {
  private static lastInvokeTime: number = PageConstants.CONSTANT_VALUE_ZERO;
  private static readonly MINI_INTERVAL: number = PageConstants.MINI_INTERVAL;

  static async getLocation(
    request?: geoLocationManager.CurrentLocationRequest | geoLocationManager.SingleLocationRequest
  ): Promise<geoLocationManager.Location> {
    const now = new Date().getTime();
    if (now - GeoUtils.lastInvokeTime < GeoUtils.MINI_INTERVAL) {
      return Promise.reject(new Error(CommonConstants.CALL_TOO_FAST));
    }

    GeoUtils.lastInvokeTime = now;
    try {
      return await geoLocationManager.getCurrentLocation(request);
    } catch (error) {
      throw new Error('Location retrieval failed');
    }
  }

  static getLastInvokeTime(): number {
    return GeoUtils.lastInvokeTime;
  }

  static resetLastInvokeTime(): void {
    GeoUtils.lastInvokeTime = PageConstants.CONSTANT_VALUE_ZERO;
  }

  static init(): void {
  }
}
```

**Procedure:**

1. Initialize the AbcManager instance.
2. Locate a target function.
3. Scan the function instructions to locate the API call site.
4. Introduce the external replacement API module.
5. Perform replacement instrumentation.
6. Output the abc file.

The code is as follows:

```
class Context {
  static readonly PROJECT_MODULE: string = 'entry';
  static readonly ASPECT_PATH: string = 'src/main/ets/common/GeoUtils';
  static readonly ASPECT_FUNCTION_NAME: string = 'getLocation';
  static readonly ASPECT_IMPORT_NAME: string = 'GeoUtils';
  static readonly QUERY_PATH: string = 'src/main/ets/pages/scene/CallReplace';
  static readonly QUERY_FUNCTION_NAME: string = 'getLocation';
  static readonly API_IMPORT_NAME: string = 'geoLocationManager';
  static readonly API_FUNCTION_NAME: string = 'getCurrentLocation';
  static readonly REPLACE_IMPORT_NAME: string = 'GeoUtils';
}

export class CallReplaceTask {
  manager: AbcManager;
  targetFunc: AbcFunction | null = null;
  aspectFunc: AbcFunction | null = null;
  importDescriptor: ImportDescriptor | null = null;

  /**
   * step1. init AbcManager
   *
   * @param manager AbcManager
   */
  constructor(manager: AbcManager) {
    this.manager = manager;
  }

  run(): void {
    this.getTargetFunction();
    this.getAspectFunction();
    this.getImportDescriptor();
    this.doTransform();
    this.manager.flush();
  }

  /**
   * step4. Scans function instructions to locate API call points.
   * step5. Perform the replacement and instrumentation operation.
   */
  doTransform(): void {
    if (!this.targetFunc || !this.importDescriptor || !this.aspectFunc) {
      return;
    }

    const isaKit = this.targetFunc.getIsaKit();
    const insts = this.targetFunc.getInstructions();

    if (!insts) {
      return;
    }

    for (const inst of insts) {
      if (!this.isTargetApiCall(inst,
        { importName: Context.API_IMPORT_NAME, functionName: Context.API_FUNCTION_NAME })) {
        continue;
      }
      const importDesc = isaKit.createLdExternalModuleVar(this.importDescriptor);
      const parentClass = this.aspectFunc.getParentClass();

      if (!parentClass) {
        continue;
      }

      const myAspect =
        isaKit.createThrowUndefinedIfHoleWithName(importDesc, parentClass.getName());
      const replaceAdd = isaKit.createLdObjByName(myAspect, this.aspectFunc.getName());
      isaKit.iInsertBefore(inst, [importDesc, myAspect, replaceAdd]);
      isaKit.iSetInput(inst, 0, replaceAdd);
      isaKit.iSetInput(inst, 1, importDesc);
    }
    this.targetFunc.apply();
  }

  isTargetApiCall(callInst: Instruction, params: { importName: string; functionName: string }): boolean {
    if (!this.targetFunc) {
      return false;
    }
    const isaKit = this.targetFunc.getIsaKit();
    if (!isaKit.iIsCall(callInst)) {
      return false;
    }

    const input0 = isaKit.iGetInput(callInst, 0);
    const isTargetFunction =
      input0 && isaKit.iGetOpcode(input0) === IsaApiDynamicOpcode.ABCKIT_ISA_API_DYNAMIC_OPCODE_LDOBJBYNAME &&
        isaKit.iGetString(input0) === params.functionName;
    if (!isTargetFunction) {
      return false;
    }

    const input1 = isaKit.iGetInput(callInst, 1);
    if (!input1) {
      return false;
    }
    const isTargetImport =
      isaKit.iGetOpcode(input1) === IsaApiDynamicOpcode.ABCKIT_ISA_API_DYNAMIC_OPCODE_LDEXTERNALMODULEVAR &&
        isaKit.iGetImportDescriptor(input1).getAlias() === params.importName;

    return isTargetImport;
  }

  getImportDescriptor(): void {
    if (!this.targetFunc || !this.aspectFunc) {
      return;
    }
    const isa = this.targetFunc.getIsaKit();
    this.importDescriptor =
      isa.getOrAddImportDescriptor(this.targetFunc.getParentModule(), this.aspectFunc.getParentModule(),
        Context.REPLACE_IMPORT_NAME,
        Context.REPLACE_IMPORT_NAME);
  }

  /**
   * step3. Introduce an external API replacement module
   */
  getAspectFunction(): void {
    const functions = this.manager.query()
      .projectModule(Context.PROJECT_MODULE)
      .path(Context.ASPECT_PATH)
      .functionName(Context.ASPECT_FUNCTION_NAME)
      .getFunction();
    if (functions.length === 0) {
      throw new Error('aspect function not found');
    }
    this.aspectFunc = functions[0];
  }

  /**
   * step2. Position objective function
   */
  getTargetFunction(): void {
    const functions = this.manager.query()
      .projectModule(Context.PROJECT_MODULE)
      .path(Context.QUERY_PATH)
      .functionName(Context.QUERY_FUNCTION_NAME)
      .getFunction();
    if (functions.length === 0) {
      throw new Error('CallReplace Task function not found.');
    }
    this.targetFunc = functions[0];
  }
}
```

**Scenario 5: key attribute modification**

**Description:**

When a third-party framework has runtime defects and the configurations of some attributes do not meet the expectation, you can modify the bytecode instructions to fix related issues.

The following example shows how to modify the **message** attribute by editing bytecode instructions.

The ArkTS source code is as follows:

```
changeMessage(): void {
  this.logInfo = Context.MESSAGE_INFO;
  // Insert here: Set this.message to "This is New Title"
}
```

**Procedure:**

1. Initialize the AbcManager instance.
2. Locate a target function.
3. Perform instruction editing.
4. Output the abc file.
  The code is as follows:
  ```
  class Context {
    static readonly PROJECT_MODULE: string = 'entry';
    static readonly QUERY_PATH: string = 'src/main/ets/pages/scene/KeyAttribute';
    static readonly QUERY_CLASS_NAME: string = 'KeyAttributePage';
    static readonly QUERY_FUNCTION_NAME: string = 'changeMessage';
    static readonly REPLACE_MESSAGE: string = 'This is New Title!';
    static readonly ATTRIBUTE_NAME: string = 'message';
  }
  
  export class KeyAttributeModifyTask {
    manager: AbcManager;
    targetFunc: AbcFunction | null = null;
  
    /**
     * step1. init AbcManager
     *
     * @param manager AbcManager
     */
    constructor(manager: AbcManager) {
      this.manager = manager;
    }
  
    run(): void {
      this.getTargetFunction();
      this.transform();
      this.manager.flush();
    }
  
    /**
     * step2. Position objective function
     */
    getTargetFunction(): void {
      const functions = this.manager.query()
        .projectModule(Context.PROJECT_MODULE)
        .path(Context.QUERY_PATH)
        .className(Context.QUERY_CLASS_NAME)
        .functionName(Context.QUERY_FUNCTION_NAME)
        .getFunction();
      if (functions.length === 0) {
        throw new Error('KeyAttributeModify Task function not found');
      }
      this.targetFunc = functions[0];
    }
  
    /**
     * step3. Perform the instruction editing operation.
     */
    transform(): void {
      if (!this.targetFunc) {
        return;
      }
      const isaKit = this.targetFunc.getIsaKit();
      const instructions: Instruction[] = [];
      const params = this.targetFunc.getParameters();
      const loadStringInst = isaKit.createLdaString(Context.REPLACE_MESSAGE);
      const stobjbynameInst = isaKit.createStObjByName(loadStringInst, Context.ATTRIBUTE_NAME, params[params.length - 1]);
      instructions.push(loadStringInst);
      instructions.push(stobjbynameInst);
      this.targetFunc.insertBefore(instructions);
      this.targetFunc.apply();
    }
  }
  ```

**Scenario 6: click event tracking**

**Description:**

You can perform instrumentation on the callback function of the click event to monitor and collect statistics on user click behavior, thereby automatically collecting user behavior data.

The following example shows how to perform pre-instrumentation on the callback function of the [onClick()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click#onclick12) event of the [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button) component.

The ArkTS source code is as follows:

```
Button($r('app.string.event_onclick'))
  .attributeModifier(new ButtonStyles())
  .onClick(() => {
    // Insert here: Set message to `Module[path: &entry/src/main/ets/pages/scene/EventCallbackBeforeTs&]
    // -onclick event is triggered.`
  });
```

**Procedure:**

1. Initialize the AbcManager instance.
2. Collect a target function.
3. Scan the function instructions to locate the callback function.
4. Perform pre-instrumentation.
5. Output the abc file.

The code is as follows:

```
class Context {
  static readonly PROJECT_MODULE: string = 'entry';
  static readonly QUERY_PATH: string = 'src/main/ets/pages/scene/EventCallbackBeforeTs';
  static readonly QUERY_FUNCTION_NAME: string = 'initialRender';
  static readonly API_IMPORT_NAME: string = 'Button';
  static readonly API_FUNCTION_NAME: string = 'onClick';
  static readonly ATTRIBUTE_NAME: string = 'message';

  static apiCallLog(moduleName: string): string {
    return `Module[path: ${moduleName}] - onclick event is triggered.`;
  }
}

export class EventCbTask {
  manager: AbcManager;
  targetFuncs: AbcFunction[] = [];

  /**
   * step1. init AbcManager
   *
   * @param manager AbcManager
   */
  constructor(manager: AbcManager) {
    this.manager = manager;
  }

  run(): void {
    this.getTargetFunction();
    const targetCbFuncs: AbcFunction[] = [];
    for (const func of this.targetFuncs) {
      this.collectCallBackFuncs(func, targetCbFuncs);
    }

    for (const cbFunc of targetCbFuncs) {
      this.doTransform(cbFunc);
    }
    this.manager.flush();
  }

  /**
   * step4. Perform pre-instrumentation operations.
   *
   * @param cbFunc AbcFunction
   */
  doTransform(cbFunc: AbcFunction): void {
    const moduleName = cbFunc.getParentModule().getName();
    const isaKit = cbFunc.getIsaKit();
    for (const inst of cbFunc.getInstructions()) {
      const isReturn = isaKit.iGetOpcode(inst) === IsaApiDynamicOpcode.ABCKIT_ISA_API_DYNAMIC_OPCODE_RETURN ||
        isaKit.iGetOpcode(inst) === IsaApiDynamicOpcode.ABCKIT_ISA_API_DYNAMIC_OPCODE_RETURNUNDEFINED;
      if (isReturn) {
        const ldlexvarInst = isaKit.createLdLexVar(0, 0);
        const loadStringInst = isaKit.createLdaString(Context.apiCallLog(moduleName));
        const stobjbynameInst = isaKit.createStObjByName(loadStringInst, Context.ATTRIBUTE_NAME, ldlexvarInst);
        const instructions: Instruction[] = [];
        instructions.push(ldlexvarInst);
        instructions.push(loadStringInst);
        instructions.push(stobjbynameInst);
        isaKit.iInsertBefore(inst, instructions);
      }
    }

    cbFunc.apply();
  }

  /**
   * step3. Scans function instructions to locate the callback function.
   *
   * @param targetFunc AbcFunction
   * @param targetCbFuncs AbcFunction[]
   */
  collectCallBackFuncs(targetFunc: AbcFunction, targetCbFuncs: AbcFunction[]): void {
    const instructions = targetFunc.getInstructions();
    const isaKit = targetFunc.getIsaKit();
    for (const inst of instructions) {
      if (!this.isTargetApiCall(targetFunc, inst, { importName: Context.API_IMPORT_NAME, functionName: Context.API_FUNCTION_NAME })) {
        continue;
      }
      const cbFunc = this.getCbFunc(inst, isaKit);
      if (!cbFunc) {
        throw new Error('Failed to get callback function');
      }
      targetCbFuncs.push(cbFunc);
    }
  }

  isTargetApiCall(targetFunc: AbcFunction, callInst: Instruction,
    params: { importName: string; functionName: string }): boolean {
    const isaKit = targetFunc.getIsaKit();
    if (!isaKit.iIsCall(callInst)) {
      return false;
    }

    const input0 = isaKit.iGetInput(callInst, 0);
    if (!input0) {
      return false;
    }
    const isTargetFunction = input0 && isaKit.iGetOpcode(input0) === IsaApiDynamicOpcode.ABCKIT_ISA_API_DYNAMIC_OPCODE_LDOBJBYNAME &&
      isaKit.iGetString(input0) === params.functionName;
    if (!isTargetFunction) {
      return false;
    }
    const input1 = isaKit.iGetInput(callInst, 1);
    if (!input1) {
      return false;
    }
    const isTargetImport = isaKit.iGetOpcode(input1) === IsaApiDynamicOpcode.ABCKIT_ISA_API_DYNAMIC_OPCODE_TRYLDGLOBALBYNAME &&
      isaKit.iGetString(input1) === params.importName;
    return isTargetImport;
  }

  getCbFunc(callInst: Instruction, isaKit: IsaKit): AbcFunction | undefined {
    const inputs = isaKit.iGetInputs(callInst);
    for (const input of inputs) {
      if (isaKit.iGetOpcode(input) === IsaApiDynamicOpcode.ABCKIT_ISA_API_DYNAMIC_OPCODE_DEFINEFUNC) {
        return isaKit.iGetFunction(input) ?? undefined;
      }
    }
    return undefined;
  }

  /**
   * step2. Collect the objective function.
   */
  getTargetFunction(): void {
    const functions = this.manager.query()
      .projectModule(Context.PROJECT_MODULE)
      .path(Context.QUERY_PATH)
      .functionName(Context.QUERY_FUNCTION_NAME)
      .getFunction();
    if (functions.length === 0) {
      throw new Error('EventCb Task function not found');
    }
    const children = functions[0].getNestedAnonymousCallbacks();
    if (children.length === 0) {
      throw new Error('EventCb Task initialRender function has no nested anonymous callback');
    }
    this.targetFuncs.push(...children);
  }
}
```

The **initialRender** function is the entry function for page-level rendering of HarmonyOS apps. The **onClick()** callback is usually nested in the function as an anonymous function.

**Scenario 7: method input parameter verification**

**Description:**

During development, validity check of method input parameters is an important method to ensure program robustness. To verify method parameters in a unified manner without modifying the source code, or monitor the method calls of third-party libraries, you can use the bytecode instrumentation technology.

The following example uses bytecode instrumentation to verify the validity of the **age** attribute (age >= 0 and age <= 150) at the entry of the **saveUser** method.

```
saveUser(name: string, age: number): void {
  // Insert here
  // Check if age < 0 or age > 150, assign message to "save user failed, age abnormal" and return
  this.message = 'name:' + name + ' ' + 'age:' + age + '\n';
}
```

**Procedure:**

1. Initialize the AbcManager instance.
2. Locate a target function.
3. Perform block instrumentation.
4. Output the abc file.
  The code is as follows:
  ```
  class Context {
    static readonly PROJECT_MODULE: string = 'entry';
    static readonly QUERY_PATH: string = 'src/main/ets/pages/scene/MethodParameter';
    static readonly QUERY_CLASS_NAME: string = 'MethodParameterPage';
    static readonly QUERY_FUNCTION_NAME: string = 'saveUser';
    static readonly REPLACE_MESSAGE: string = 'save user failed, age abnormal.';
    static readonly ATTRIBUTE_NAME: string = 'message';
    static readonly AGE_MAX: number = 150;
  }
  
  export class MethodParameterValidateTask {
    manager: AbcManager;
    targetFunc: AbcFunction | null = null;
  
    /**
     * step1. init AbcManager
     *
     * @param manager AbcManager
     */
    constructor(manager: AbcManager) {
      this.manager = manager;
    }
  
    run(): void {
      this.getTargetFunction();
      this.transform();
      this.manager.flush();
    }
  
    /**
     * step2. Position objective function
     */
    getTargetFunction(): void {
      const functions = this.manager.query()
        .projectModule(Context.PROJECT_MODULE)
        .path(Context.QUERY_PATH)
        .className(Context.QUERY_CLASS_NAME)
        .functionName(Context.QUERY_FUNCTION_NAME)
        .getFunction();
      if (functions.length === 0) {
        throw new Error('MethodParameterValidate Task function not found');
      }
      this.targetFunc = functions[0];
    }
  
    /**
     * step3. Perform block instrumentation.
     */
    transform(): void {
      if (!this.targetFunc) {
        return;
      }
      const isaKit = this.targetFunc.getIsaKit();
  
      const instructions: Instruction[] = [];
      const params = this.targetFunc.getParameters();
      if (params.length < 3) {
        return;
      }
      const loadStringInst = isaKit.createLdaString(Context.REPLACE_MESSAGE);
      const stobjbynameInst = isaKit.createStObjByName(loadStringInst, Context.ATTRIBUTE_NAME, params[2]);
      instructions.push(loadStringInst);
      instructions.push(stobjbynameInst);
      instructions.push(isaKit.createReturnUndefined());
  
      const startBlock = isaKit.bGetStartBlock();
      const succBlocks = isaKit.bGetSuccBlocks(startBlock);
      const const0 = isaKit.iCreateConstantU64(0);
      const const02 = isaKit.iCreateConstantU64(0);
  
      const trueBB = succBlocks[0];
      isaKit.bEraseSuccBlock(startBlock, 0);
      const falseBB = isaKit.bCreateEmptyBlock();
      isaKit.bAppendSuccBlock(falseBB, isaKit.bGetEndBlock());
      isaKit.bAddInstructionsBack(falseBB, instructions);
  
      const ifBB = isaKit.bCreateEmptyBlock();
      const lessInst = isaKit.createLess(const0, params[params.length - 1]);
      const callruntimeTrueInst = isaKit.createCallRuntimeIsTrue(lessInst);
      const ifInst =
        isaKit.createIf(callruntimeTrueInst, IsaApiDynamicConditionCode.ABCKIT_ISA_API_DYNAMIC_CONDITION_CODE_CC_EQ);
      isaKit.iSetInput(ifInst, 1, const02);
  
      const ifBB2 = isaKit.bCreateEmptyBlock();
      const const150 = isaKit.iCreateConstantU64(Context.AGE_MAX);
      const lessInst2 = isaKit.createGreater(const150, params[params.length - 1]);
      const callruntimeFalseInst2 = isaKit.createCallRuntimeIsFalse(lessInst2);
      const ifInst2 =
        isaKit.createIf(callruntimeFalseInst2, IsaApiDynamicConditionCode.ABCKIT_ISA_API_DYNAMIC_CONDITION_CODE_CC_NE);
      isaKit.iSetInput(ifInst2, 1, const02);
  
      isaKit.bAddInstructionsBack(ifBB, [lessInst, callruntimeTrueInst, ifInst]);
      isaKit.bAddInstructionsBack(ifBB2, [lessInst2, callruntimeFalseInst2, ifInst2]);
      isaKit.bAppendSuccBlock(startBlock, ifBB);
      isaKit.bAppendSuccBlock(ifBB, ifBB2);
      isaKit.bAppendSuccBlock(ifBB, falseBB);
      isaKit.bAppendSuccBlock(ifBB2, trueBB);
      isaKit.bAppendSuccBlock(ifBB2, falseBB);
  
      this.targetFunc.apply();
    }
  }
  ```

#### Sample Code

- Bytecode Instrumentation Based on AbcKitTS
