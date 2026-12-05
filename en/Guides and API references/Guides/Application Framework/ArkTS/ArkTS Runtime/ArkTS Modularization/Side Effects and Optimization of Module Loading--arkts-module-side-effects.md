---
title: "Side Effects and Optimization of Module Loading"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-module-side-effects
fileName: arkts-module-side-effects
lang: en
section: "Guides and API references > Guides > Application Framework > ArkTS > ArkTS Runtime > ArkTS Modularization"
updated: "2026-12-02 11:51:11"
---
# Side Effects and Optimization of Module Loading

#### Overview

When using [ArkTS modularization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/module-principle), module loading and execution may cause **side effects**. A side effect refers to additional behavior or state changes beyond the exported functions or objects when a module is imported. **These behaviors may affect other parts of the program and lead to issues such as unintended top-level code execution, global state changes, prototype chain modification, and undefined imported content.**

#### Scenarios and Optimization Methods for Side Effects

#### Top-Level Code Execution in Modules

**Scenario of side effects**

When a module is imported, all top-level code within the module file is executed immediately, not just the exported parts. This means that even if only specific exports are needed, any code in the top-level scope will run, potentially causing side effects.

```
// ModulePartOne.ets
console.info('Module loaded!'); // This code executes immediately upon import and may cause side effects.
export const data = 1;
```

```
// PageOne.ets
import { data } from './ModulePartOne'; // When imported, console.info in ModulePartOne.ets executes and produces output.
console.info('data is ', data);
```

The output is as follows:

```
Module loaded!
data is  1
```

**Side effects produced**

Even though only **data** is required, **console.info("Module loaded!")** still runs, causing the unexpected output of "Module loaded!" in addition to the value of **data**.

**Optimized methods**

Optimization method 1: Remove the top-level code and export only the required content to avoid unnecessary code execution.

```
// ModulePartTwo.ets
export const data = 1;
```

```
// PageTwo.ets
import { data } from './ModulePartTwo';
console.info('data is ', data);
```

The output is as follows:

```
data is  1
```

Optimization method 2: Encapsulate code that may cause side effects within functions or methods, and execute the code only when needed, rather than upon module loading.

```
// ModulePartThree.ets
export function initialize() {
  console.info('Module loaded!');
}
export const data = 1;
```

```
// PageThree.ets
import { data } from './ModulePartThree';
console.info('data is ', data);
```

The output is as follows:

```
data is  1
```

#### Modifying Global Objects

**Scenario of side effects**

The top-level code or imported modules may directly manipulate global variables, thereby changing the global state and causing side effects.

```
// ModulePartFour.ets
export let data1 = 'data from module';
globalThis.someGlobalVar = 100; // Changes the global state.
```

```
// SideEffectModuleFour.ets
export let data2 = 'data from side effect module';
globalThis.someGlobalVar = 200; // Also changes the global state.
```

```
// ModuleUseGlobalVarFour.ets
import { data1 } from './ModulePartFour'; // At this point, the global variable someGlobalVar may be expected to be 100.
export function useGlobalVar() {
  console.info('data1 is ', data1);
  console.info('globalThis.someGlobalVar is ', globalThis.someGlobalVar); // At this point, because SideEffectModuleFour is loaded in PageFour.ets, the value of someGlobalVar has already been changed to 200.
}
```

```
// PageFour.ets (execution entry)
import { data1 } from './ModulePartFour'; // Change the value of the global variable someGlobalVar to 100
import { data2 } from './SideEffectModuleFour'; // Change the value of the global variable someGlobalVar to 200 again
import { useGlobalVar } from './ModuleUseGlobalVarFour';

useGlobalVar();
function maybeNotCalledAtAll() {
  console.info('data1 is ', data1);
  console.info('data2 is ', data2);
}
```

The output is as follows:

```
data1 is  data from module
globalThis.someGlobalVar is  200
```

**Side effects produced**

Modules directly change the value of the **global variable globalThis.someGlobalVar**, affecting other modules or code that depends on this variable.

**Optimized methods**

Encapsulate code that may cause side effects within functions or methods, and execute the code only when needed, rather than upon module loading.

```
// ModulePartFive.ets
export let data1 = 'data from module';
export function changeGlobalVar() {
  globalThis.someGlobalVar = 100;
}
```

```
// SideEffectModuleFive.ets
export let data2 = 'data from side effect module';
export function changeGlobalVar() {
  globalThis.someGlobalVar = 200;
}
```

```
// ModuleUseGlobalVarFive.ets
import { data1, changeGlobalVar } from './ModulePartFive';
export function useGlobalVar() {
  console.info('data1 is ', data1);
  changeGlobalVar(); // Execute the code when needed, rather than during module loading.
  console.info('globalThis.someGlobalVar is ', globalThis.someGlobalVar);
}
```

```
// PageFive.ets (entry point)
import { data1 } from './ModulePartFive';
import { data2 } from './SideEffectModuleFive';
import { useGlobalVar } from './ModuleUseGlobalVarFive';

useGlobalVar();
function maybeNotCalledAtAll() {
  console.info('data1 is ', data1);
  console.info('data2 is ', data2);
}
```

The output is as follows:

```
data1 is  data from module
globalThis.someGlobalVar is  100
```

#### Modifying State Variables of Application-level ArkUI Components

**Scenario of side effects**

The top-level code or imported modules may directly modify the state variables of application-level ArkUI components, thereby changing the global state and causing side effects.

```
// ModulePartSix.ets
export let data = 'data from module';
AppStorage.setOrCreate('SomeAppStorageVar', 200); // Modify the application-global UI state.
```

```
// PageSix.ets
import { data } from './ModulePartSix'; // Changes SomeAppStorageVar in AppStorage to 200.

@Entry
@Component
struct Index {
  // The developer may expect this value to be 100, but because ModulePartSix is imported, the value has already been changed to 200, and the developer may not know that the value has been modified.
  @StorageLink('SomeAppStorageVar') message: number = 100;
  build() {
    Row() {
      Column() {
        Text('test' + this.message)
          .fontSize(50)
      }
      .width('100%')
    }
    .height('100%')
  }
}
function maybeNotCalledAtAll() {
  console.info('data is ', data);
}
```

The following content is displayed:

```
test200
```

**Side effects produced**

Modules directly change the value of **SomeAppStorageVar** in AppStorage, affecting other modules or code that depends on this variable.

For more information on modifying ArkUI component state variables, see [State Management Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview).

**Optimized methods**

Encapsulate code that may cause side effects within functions or methods, and execute the code only when needed, rather than upon module loading.

```
// ModulePartSeven.ets
export let data = 'data from module';
export function initialize() {
  AppStorage.setOrCreate('SomeAppStorageVar', 200);
}
```

```
// PageSeven.ets
import { data } from './ModulePartSeven';

@Entry
@Component
struct Index {
  @StorageLink('SomeAppStorageVar') message: number = 100;
  build() {
    Row() {
      Column() {
        Text('test' + this.message)
          .fontSize(50)
      }
      .width('100%')
    }
    .height('100%')
  }
}
function maybeNotCalledAtAll() {
  console.info('data is ', data);
}
```

The following content is displayed:

```
test100
```

#### Modifying Built-in Global Variables or Prototype Chains (Modifying Object Prototypes or Built-in Methods Is Forbidden in ArkTS)

**Scenario of side effects**

To support modern JavaScript features in old browsers or runtime environments, third-party libraries or frameworks may modify built-in global objects or prototype chains. This can affect the execution of other code.

```
// ModifyPrototype.ts
export let data = 'data from modifyPrototype';
Array.prototype.includes = function (value) {
  return this.indexOf(value) !== -1;
};
```

```
// PageEight.ets
import { data } from './ModifyPrototype'; // At this point, the prototype chain of Array is modified.
let arr = [1, 2, 3, 4];
console.info('arr.includes(1) = ' + arr.includes(1)); // At this point, the Array.prototype.includes method in ModifyPrototype.ts is called.
function maybeNotCalledAtAll() {
  console.info('data is ', data);
}
```

**Side effects produced**

Modifying built-in global objects or prototype chains may affect the execution of other code.

**Optimized methods**

When importing third-party libraries that may modify built-in global objects or prototype chains, ensure that the behavior of the third-party library is as expected.

#### Circular Dependencies

**Scenario of side effects**

ArkTS modularization supports circular dependencies, where module A depends on module B, and module B depends on module A. In such cases, some imported modules may not be fully loaded, leading to abnormal behavior and unintended side effects during execution.

```
// ExportA.ets
import { b } from './ExportB';
console.info('Module A: ', b);
export const a = 'A';
```

```
// ExportB.ets
import { a } from './ExportA';
console.info('Module B: ', a);
export const b = 'B';
```

The output is as follows:

```
Error message: a is not initialized
Stacktrace:
    at func_main_0 (b.ets:2:27)
```

**Side effects produced**

Due to mutual dependencies between modules, the execution order of modules may result in undefined exports, affecting the logic flow of the code. The specific error message is "Variable name is not initialized."

**Optimized methods**

Avoid circular dependencies between modules whenever possible, and ensure that the loading order of modules is clear and controllable to prevent unexpected side effects. You can use [@security/no-cycle](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_no-cycle) when detecting circular dependencies.

#### Lazy Import Changing the Module Execution Sequence and Leading to Undefined Global Variables

**Scenario of side effects**

The [Lazy Import](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-lazy-import) feature allows modules to be loaded on-demand during the application runtime, rather than during the cold start phase, thereby reducing the cold start time. However, this also changes the execution sequence of modules.

```
// ModulePartNine.ets
export let data = 'data from module';
globalThis.someGlobalVar = 100;
```

```
// ModuleUseGlobalVarNine.ets
import lazy { data } from './ModulePartNine';
console.info('globalThis.someGlobalVar', globalThis.someGlobalVar); // At this point, due to the lazy feature, the ModulePartNine module has not been executed yet, so the value of someGlobalVar is undefined
console.info('data is ', data); // Uses a variable from the ModulePartNine module, at which point the ModulePartNine module is executed and the value of someGlobalVar becomes 100
```

The output is as follows:

```
globalThis.someGlobalVar undefined
data is  data from module
```

**Side effects produced**

Using the lazy import feature delays the execution of modules until they are needed. Modifications to global variables within these modules are also delayed, potentially leading to unexpected results.

**Optimized methods**

Encapsulate code that may cause side effects within functions or methods, and execute the code only when needed, rather than upon module loading.

```
// ModulePartTen.ets
export let data = 'data from module';
export function initialize() {
  globalThis.someGlobalVar = 100; // Defer execution until the function is called.
}
```

```
// ModuleUseGlobalVarTen.ets
import lazy { data, initialize } from './ModulePartTen';
initialize(); // Execute the initialization function to initialize someGlobalVar.
console.info('globalThis.someGlobalVar is ', globalThis.someGlobalVar); // At this point, someGlobalVar is definitely the expected value.
console.info('data is ', data);
```

The output is as follows:

```
globalThis.someGlobalVar is  100
data is  data from module
```

#### Optimizing Performance with import Path Expansion

#### Working Principle

In import statements, skipping intermediate dependency paths and directly importing the module corresponding to the variable is known as import path expansion.

The following example illustrates the principle of optimizing performance with import path expansion:

```
// src/main/ets/pages/Index.ets
import * as har from 'expandPathHar';

console.info('har.One is ', har.One); // The One variable here is exported by expandPathHar/src/main/ets/NumberString.ets
```

```
// expandPath/expandPathHar/Index.ets
export * from './src/main/ets/OtherModule1'
export * from './src/main/ets/OtherModule2'
export * from './src/main/ets/Utils'
console.info('expandPathHar Index.ets execute.');
```

```
// expandPathHar/src/main/ets/Utils.ets
export * from './OtherModule3'
export * from './OtherModule4'
export * from './NumberString'
console.info('expandPathHar Utils.ets execute.');
```

```
// expandPathHar/src/main/ets/NumberString.ets
export const One: string = '1';
console.info('expandPathHar NumberString.ets execute.');
```

1. If Index.ets only needs to depend on the NumberString module in expandPathHar, the import xxx from "expandPathHar" syntax will cause all modules along the entire expandPathHar chain to be parsed and executed, **increasing the time consumed by module parsing and execution**. In the example above, the expandPathHar/Index, OtherModule1, OtherModule2, Utils, OtherModule3, OtherModule4, and NumberString modules will all be parsed and executed.
2. During the module parsing phase, variable binding relationships are established through depth-first traversal. The har.One variable used in Index.ets is exported by expandPathHar/src/main/ets/NumberString.ets. Because the export * syntax is used, establishing the variable binding relationship requires recursively matching variable names, which **increases the time consumed by module parsing**.

In the example above, the expandPathHar/Index.ets file is searched first. This file contains multiple export * statements, so OtherModule1 and OtherModule2 are checked in turn to see whether they export the One variable. Next, the Utils module is found, which also has an export * statement, so OtherModule3 and OtherModule4 are checked further, and it is finally determined that the One variable is exported from the NumberString module.

Optimization methods: Modify the code as follows to skip intermediate dependency paths and directly import the module corresponding to the variable.

```
// src/main/ets/pages/index2.ets
import { One } from 'expandPathHar/src/main/ets/NumberString';

console.info('One is ', One);
```

```
// expandPathHar/src/main/ets/NumberString.ets
export const One: string = '1';
console.info('expandPathHar NumberString.ets execute.');
```

#### Side Effects

**Scenario of side effects**

Import path expansion skips the execution of intermediate modules. If the service logic depends on the order of module execution, modifications might lead to service exceptions.

```
// src/main/ets/pages/opIndex.ets
import { serviceManager } from 'servicemanagerhar'

serviceManager.print();
```

```
// serviceManagerHar/Index.ets
import { serviceManager } from './src/main/ets/ServiceManager';

serviceManager.init();
export { serviceManager }
```

```
// serviceManagerHar/src/main/ets/ServiceManager.ets
class ServiceManager {
  public inited: boolean = false;

  public init() {
    this.inited = true;
  }
  public print() {
    if (this.inited) {
      console.info('ServiceManager is inited.');
    } else {
      console.error('ServiceManager is not inited.');
    }
  }
}
export let serviceManager: ServiceManager = new ServiceManager();
```

The output at runtime is as follows:

```
ServiceManager is inited.
```

If import path expansion is used, the code becomes:

```
// src/main/ets/pages/Index.ets
import { serviceManager } from 'servicemanagerhar/src/main/ets/OpServiceManager'

serviceManager.print();
```

```
// serviceManagerHar/src/main/ets/ServiceManager.ets
class ServiceManager {
  public inited: boolean = false;

  public init() {
    this.inited = true;
  }
  public print() {
    if (this.inited) {
      console.info('ServiceManager is inited.');
    } else {
      console.error('ServiceManager is not inited.');
    }
  }
}
export let serviceManager: ServiceManager = new ServiceManager();
```

The output at runtime is as follows:

```
ServiceManager is not inited.
```

**Side effects produced**

Because the serviceManagerHar/Index module contains top-level code that initializes ServiceManager, if import path expansion is performed in the Index module, the serviceManagerHar/Index module will not be executed, resulting in ServiceManager not being initialized and possibly causing service exceptions.

**Optimized methods**

You need to check the impact of skipping the execution of the top-level code based on service requirements and make modifications accordingly.

For the example above, the following modifications can be made:

```
// src/main/ets/pages/Index.ets
import { serviceManager } from 'servicemanagerhar/src/main/ets/OpServiceManager'

serviceManager.print();
```

```
// serviceManagerHar/src/main/ets/OpServiceManager.ets
class ServiceManager {
  public inited: boolean = false;

  public init() {
    this.inited = true;
  }
  public print() {
    if (this.inited) {
      console.info('ServiceManager is inited.');
    } else {
      console.error('ServiceManager is not inited.');
    }
  }
}
export let serviceManager: ServiceManager = new ServiceManager();
// Execute the corresponding logic in the exported module.
serviceManager.init();
```
