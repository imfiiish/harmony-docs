---
title: "ArkTS High-Performance Programming"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-arkts-high-performance
fileName: bpta-arkts-high-performance
lang: en
section: "Best practices > Feature development > Application Framework > ArkTS"
updated: "2026-11-23 13:48:44"
---
# ArkTS High-Performance Programming

#### Overview

High-performance programming refers to optimizing some code snippets that compromise performance during syntax usage so that the code can be executed in an optimal manner. This topic describes high-performance writing methods and suggestions summarized during development. It covers variable declaration, property access, numerical calculation, use of data structures, as well as function declaration and usage. During service function implementation, you need to understand the principles of high-performance writing methods, and apply them to code logic implementation.

#### Variable Declaration

#### Using const to Declare Constants

For variables that will not be changed at the initial stage, use **const** to initialize them. Constants include basic types and reference types. The **const** declaration is used to ensure that the address does not change, which greatly reduces the value assignment caused by misoperations during encoding and changes the original logic. The **const** declaration can detect errors in time during compilation. When **const** declares a reference type, property changes in the reference type are allowed. In this case, you are advised to use **const** declaration.

Negative example:

```
// The variable does not change in the subsequent process. It is recommended to declare it as a constant
let PRICE = 10000;

function getPrice() {
  return PRICE;
}

class ClassA {
  propA: string = 'propA';
}

// The variable address of the reference type is not changed in the subsequent process, only the variable property is modified. In this example, it is recommended to change the value of let to const
let classA: ClassA = new ClassA();
classA.propA = 'Property A';
```

Positive example:

```
const PRICE = 10000; // When a constant is declared as a base type, its content cannot be changed

function getPrice() {
  return PRICE;
}

class ClassA {
  propA: string = 'propA';
}

// When a constant is declared as a reference type, its address cannot be changed, but its properties can be changed
const classA: ClassA = new ClassA();
classA.propA = 'Property A';
```

#### Specifying the Number Type

For the **number** type, the compiler distinguishes a number by the **int** and **double** types during optimization. When initializing a variable of the **number** type, initialize the variable to **0** if it is expected to be an integer and to **0.0** if it is expected to be a decimal. Do not initialize a variable of the **number** type to **undefined** or **null**.

Positive example:

```
function calAddSum(addNum: number): number {
  // count is expected to be int, do not declare it as undefined/null or 0.0, directly initialize it to 0
  let count = 0;
  count += addNum;
  return count;
}
```

#### Reducing the Use of ESObject

ESObject is used for type annotation in ArkTS and TS/JS cross-language calling scenarios. In non-cross-language calling scenarios, using ESObject to annotate types will result in unnecessary cross-language calling and cause extra performance overhead. Therefore, you are advised not to use ESObject in non-cross-language calling scenarios, to avoid explicit types for annotation.

Negative example:

```
// lib.ets
interface TestA {
  sum: number
}

export function getObject(value: number): TestA {
  let obj: TestA = { sum: value };
  return obj;
}

// app.ets
import { getObject } from 'lib';
let obj:ESObject = getObject(123); // Define the accepted type through ESObject.
```

Positive example:

1. Export the target API types and methods from the **lib.ets** file.

```
export interface TestA {
  sum: number
}

export function getObject(value: number): TestA {
  let obj: TestA = { sum: value };
  return obj;
}
```

2. Import the target type to the file that uses this method.

```
import { getObject, TestA } from './segment';

let obj: TestA = getObject(123); // Explicitly introduce the label type
```

#### Property Access

#### Reducing Property Lookups for Variables

In scenarios where performance is required, you are advised to reduce global lookups by storing global variables as local variables, because local variables are accessed faster than global variables. Repeated access to the same variable results in unnecessary consumption, especially when similar access occurs in a loop process, which causes more serious impact on performance.

In actual development scenarios, a large number of constant access operations may be performed in a loop. The constants do not change in the loop and can be extracted outside of the loop to reduce the number of property access attempts. In the following example, **Time** is an object that contains date information, and **Time.INFO** is an array that records dates. In the example, the access to **Time.INFO[year - Time.START]** is executed in each loop.

Negative example:

```
class Time {
  static START: number = 1987;
  static INFO: number[] = [2001, 2002, 2003, 2004, 2005, 2006]
}

function getDay(year: number): number {
  let totalDays: number = 348;
  for (let index: number = 0x8000; index > 0x8; index >>= 1) {
    // The value of Time is the same as that of the value of the value of the value of the value of the time
    totalDays += ((Time.INFO[year - Time.START] & index) !== 0) ? 1 : 0;
  }
  return totalDays;
}
```

Positive example:

```
// Code after optimization
class Time {
  static START: number = 1987;
  static INFO: number[] = [2001, 2002, 2003, 2004, 2005, 2006];
}

function getDay(year: number): number {
  let totalDays: number = 348;
  // Extract invariants from the loop
  const info = Time.INFO[year - Time.START];
  for (let index: number = 0x8000; index > 0x8; index >>= 1) {
    if ((info & index) !== 0) {
      totalDays++;
    }
  }
  return totalDays;
}
```

#### Adding Access Modifiers to Class Properties

In ArkTS, the **private**, **protected**, and **public** accessible modifiers are provided for the properties of the class structure. By default, the accessible modifier for a property is **public**. Appropriate accessible modifiers can improve code security and readability.

Negative example:

```
class Counter {
  // The access modifier is not set. The default value is public
  count: number = 0;

  getCount(): number {
    return this.count;
  }
}

// When accessing
const counter: Counter = new Counter();
console.info(counter.count.toString()); // can be accessed through the instance
console.info(counter.getCount().toString());
```

Positive example:

```
class Counter {
  // Set the access modifier to private
  private count: number = 0;

  public getCount(): number {
    return this.count;
  }
}

// When accessing
const counter: Counter = new Counter();
let res = counter.getCount();
```

When this modifier is set to **private**, the class cannot be initialized through object literals. If you need to create a class through literals or directly access properties, set this modifier to **public**.

#### Numerical Calculation

#### Using TypedArray for Numerical Calculation

You are advised to use the **TypedArray** data structure if only arithmetic operations are involved. **TypedArray** is an array-like object that provides a mechanism for accessing raw binary data in a memory buffer. **TypedArray** can be used to improve the data processing efficiency during image data processing and data computing for encryption and decryption. This is because **TypedArray** is implemented based on **ArrayBuffer** and can greatly improve performance.

Negative example:

```
const array1 = new Array(1, 2, 3); // For this scenario, it is recommended that you do not use new Array (1, 2, 3)
const array2 = new Array(4, 5, 6); // For this scenario, it is recommended that new Array (4, 5, 6) be not used
const res = new Array<number>(3);
for (let i = 0; i < 3; i++) {
  res[i] = array1[i] + array2[i];
}
```

Positive example:

```
const typedArray1 =
  new Int8Array([1, 2, 3]); // For this scenario, it is recommended that you do not use new Array ([1, 2, 3])
const typedArray2 =
  new Int8Array([4, 5, 6]); // For this scenario, it is recommended that you do not use new Array ([4, 5, 6])
const res1 = new Int8Array(3);
for (let i = 0; i < 3; i++) {
  res1[i] = typedArray1[i] + typedArray2[i];
}
```

#### Usage of Data Structures

#### Using a Proper Data Structure

In some cases, the **Record** mode is used as a temporary container to process the property access logic. For example, in the following case, the set storage and read operations are performed on **info**. A better way is to use the standard built-in Map and high-performance container class such as HashMap provided by the basic class library. HashMap is a high-performance container class provided by ArkTS. It is implemented based on a hash table (dynamic switching between linked lists and red-black trees is supported in case of hash collisions), delivering high-performance data read/write operations for fast key-value pair access.

Negative example:

```
class InfoUtil {
  getInfo(t1: string, t2: string): string {
    if (t1 === t2) {
      return '';
    }
    // The common Record object is used as the container
    let info: Record<string, string> = {};
    this.setInfo(info);
    let t3 = info[t2];
    return (t3 != null) ? t3 : '';
  }

  setInfo(info: Record<string, string>) {
    // The interface actually performs the map operation
    info.aaa = 'aaa';
    info.bbb = 'bbb';
    info.ccc = 'ccc';
  }
}
```

Positive example:

```
import HashMap from '@kit.ArkTS';

class InfoUtil {
  getInfo(t1: string, t2: string): string {
    if (t1 === t2) {
      return '';
    }
    // The HashMap is used for read and write operations
    let info: HashMap<string, string> = new HashMap();
    this.setInfo(info);
    let t3 = info.get(t2);
    return (t3 != null) ? t3 : '';
  }

  setInfo(info: HashMap<string, string>) {
    // ...
    info.set('aaa', 'aaa');
    info.set('bbb', 'bbb');
    info.set('ccc', 'ccc');
  }
}
```

#### Avoiding Sparse Arrays

When a VM allocates an array whose count exceeds 1024 KB, the VM uses the hash table to store elements. Compared with the array, the VM uses the offset to access elements at a low speed. Therefore, do not change an array to a sparse array during development.

Negative example:

```
// The following case will become a sparse array
// 1. Directly allocate an array with a size of 100,000, and the virtual machine processes it as a hash table to store elements
let count = 100000;
let result: number[] = new Array(count);
// 2. After allocating the array, it will become a sparse array directly, initialize at 9999
result[9999] = 0;
```

#### Function Declaration and Usage

#### Transferring Internal Variables of Functions Using Parameters

Transfer parameters if possible. Do not use closures. If closures are used as parameters, they will be created and accessed one more time. In a common function, you are advised to use the function parameters to modify variables in the external scope. This is because variables in the external scope are referenced during direct declaration. If the variables are not cleared in a time, memory leakage may occur. If a function parameter in ArkTS is of the reference type, the modification on the reference type is transferred by reference, and the modification on the formal parameter in the function is also applied to the actual parameter.

You are advised to use [Code Linter](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter) for code check, focusing specifically on the [@performance/hp-performance-no-closures](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_hp-performance-no-closures) rule. If issues related to this rule are identified in the scan results, adjust your code by following the optimization suggestions provided in this section.

Negative example:

```
const arr: number[] = [0, 1, 2];

function foo() {
  arr[0] = 1;
  // arr keeps the use of external variables
  return arr[0] + arr[1];
}

let aFoo = foo;
aFoo();
```

Positive example:

```
let arr: number[] = [0, 1, 2];

// Change to pass by parameters
function foo(array: Array<number>): number {
  array[0] = 1;
  return array[0] + array[1];
}

foo(arr);
```

#### High-Performance Import and Export

#### Reducing Multi-layer Indirect Export

Negative example: You may utilize the syntax **export ... from 'xxx'** to implement indirect variable exports. Specifically, you may load non-directly exported files in the **Index** file.

```
// main: Hap import har file
import { one } from '@har/Index';

// har/Index.ets (one level)
export * from './InnerIndex';
export * from './Utils';
export * from './Logs';
export * from './Service';
export * from './Common';
export * from './Feature';

// InnerIndex.ets (two level)
export * from './ThirdIndex';
export { two } from 'Temp';
export * from './Utils';
export * from './Logs';
export * from './Service';

// ...more level

// LastIndex.ets (N level)
export * from './Utils';
export { three } from 'Temp';
export * from './Numbers';

// Numbers.ets
export const one: number = 1;
```

The original intention was to export the variable **one** from the **Numbers** file and ultimately expose it in **Index.ets**. However, the actual lookup process in this example is: **@har/Index** -> **InnerIndex** -> ... -> **LastIndex** -> **Numbers**, which is time-consuming.

Recommended usage: In files that expose APIs, such as **Index.ets**, depend directly on the files that export variables.

Positive example: Remove multiple indirect exports, that is, directly use **export * from './Numbers'** in **Index.ets**.

```
// main: Hap import har file
import { one } from '@har/Index';

// har/Index.ets
export * from './Numbers'; // only one level

// Numbers.ets
export const one: number = 1;
```

In this example, the actual search process is **@har/Index** -> **Numbers**. When parsing variable import and export, ArkTS modularization performs the following operations: 1. Locate the corresponding module by module name. 2. Locate the original exported variables in the corresponding module. Therefore, adding intermediate layers will increase the time spent locating each module and parsing dependencies.

If an intermediate file contains top-level code, skipping it may affect the execution of other files. In this case, make some modifications. For details, see [Side Effects and Optimization of Module Loading](https://developer.huawei.com/consumer/en/doc/harmonyos-guides-V5/arkts-module-side-effects-V5).

#### Reducing Excessive export * in the Same File

**export** is an extremely convenient approach, especially when working with indirect exports in the **Index** file. This method reduces maintenance overhead, as only the exporting and importing files need modification and there is no need to alter indirect export layers.

However, this approach comes with performance drawbacks. For apps with high performance demands, you are advised to use named exports.

Negative example: Use **export * from '../Numbers** in **Index.ets**.

```
// main.ets
import { one } from '@har/Index';

// @har/Index.ets
export * from './Numbers';
export * from './Utils';
export * from './Logs';
export * from './Service';
export * from './Common';
export * from './Feature';

// Numbers.ets
export const one : number = 1;
```

When parsing namespace variable exports, ArkTS locates the variable named **one** by searching through the **Index** file and ultimately finds it exported in **Numbers**. The initial lookup process follows this path: **main** -> **@har/Index** -> **Numbers**. However, according to the ECMAScript specification, the parsing does not exit at this time. Instead, it continues traversing other exports to ensure **one** does not exist in other files. Only after confirming there are no duplicate exports elsewhere is the export in **Numbers** deemed valid. This complete verification process follows: **main** -> **@har/Index** -> **Numbers** -> **Utils** -> **Logs** -> **Service** -> **Common** -> **Feature**.

Recommended usage: In files that expose APIs, such as **Index.ets**, depend directly on the files that export variables.

Positive example: Use **export { one } from '.../Numbers'** in **Index.ets**.

```
// main.ets
import { one } from '@har/Index';

// @har/Index.ets
export { one }  from '../Numbers';  // use named export
export * from './Utils';
export * from './Logs';
export * from './Service';
export * from './Common';
export * from './Feature';

// Numbers.ets
export const one: number = 1;
```

In this example, the overall search process is **main** -> **@har/Index** -> **Numbers**, with no further traversal required, reducing time consumption. Similarly, you are advised to use named exports in the **@har/Index.ets** file.

#### Usage of Lazy Import

With increasing app functions, the scale of apps expands, the number of dependent module files increases, and the cold start of apps takes a long time to load modules. In the actual cold start process, many files that are not used by the app are executed. In this case, you can use lazy import to delay the loading of these redundant files. When the exported variables are actually used, the execution file is loaded synchronously to save resources and improve the cold start performance of the app.

For details, see [Lazy Import](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-lazy-import).

#### Sample Code

- ArkTS High-Performance Programming
