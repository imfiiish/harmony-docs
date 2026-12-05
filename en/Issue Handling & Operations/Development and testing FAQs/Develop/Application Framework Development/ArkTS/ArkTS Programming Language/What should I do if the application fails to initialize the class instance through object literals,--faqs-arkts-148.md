---
title: "What should I do if the application fails to initialize the class instance through object literals, and how do I solve the problem?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-148
fileName: faqs-arkts-148
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:47:04"
---
# What should I do if the application fails to initialize the class instance through object literals, and how do I solve the problem?

**Possible Causes**

Reproduction Method

1. Initializing class instances through object literals.
2. Adding methods to the class in later versions.

Example:

```
// SDK
declare class Base {
  // since 9
  getPropA(): number;
  // since 12 new method
  getPropB(): number;
}
// apply
let b: Base = {
  getPropA() {
    return 0;
  }
}
// Error message after upgrading to API 12.
// Property 'getPropB' is missing in type '{ getPropA(): number; }' but required in type 'Base'.
```

**Possible Causes**

The type check of the ArkTS language requires that types and objects match. Class **Base** has two methods, but there is only one object to which a value is assigned. If the type check is not performed during compilation, an error may be reported during running.

Initializing Class Instances Through Object Literals

Not Recommended

Initializing class instances through object literals is not recommended in the industry.

It causes the following issues:

1. The APIs provided by the SDK are tampered with. The application can overwrite the SDK APIs, which may cause security risks in subsequent use.
  ```
  // SDK API
  declare class Person1 {
    name: string;
    age: number;
    greet(): void;
  }
  // apply
  const p: Person1 = {
    name: 'Bob',
    age: 40,
    greet() {} // Tampering with system greet behavior.
  }
  ```
2. At runtime, the object is not related to the class. When the application uses instanceof to check the relationship between the object and the class, it returns false.
  ```
  // SDK API
  declare class Person2 {
    name: string;
    age: number;
    greet(): void;
  }
  // apply
  const p1: Person2 = {
    name: 'Bob',
    age: 40,
    greet() {}
  }
  console.log(`${p1 instanceof Person2}`); // return false
  ```

Rarely Used in the Industry

Main use cases for class include:

1. Instantiation, accounting for 65%.
  ```
  // SDK API
  declare class Person3 {
    name: string;
    age: number;
    greet(): void;
  }
  const p2: Person3 = new Person3();
  ```
2. Subclass inheritance, accounting for 25%.
  ```
  // SDK API
  declare class Person4 {
    name: string;
    age: number;
    greet(): void;
  }
  
  class Student extends Person4 {
    study() {}
  }
  ```
3. Using static methods, accounting for 20%.
  ```
  // SDK API
  declare class Person5 {
    name: string;
    age: number;
    static greet(): void;
  }
  Person5.greet();
  ```
4. Other usages, including initialization via object literals, accounting for less than 0.01%.
  ```
  declare class Person6 {
    name: string;
    age: number;
    greet(): void;
  }
  
  const p3: Person2 = {
    name: 'Bob',
    age: 40,
    greet() {}
  }
  ```

The official TypeScript code of the open-source community contains 800,000 lines of **.ts** code. Among these, the usage of initializing class instances via object literals is as follows: 9 lines of production code, accounting for 0.001%; 63 lines of test code, accounting for 0.008%.

**System Evolution**

The open capabilities of the operating system will continue to evolve. Adding methods to the class is a common evolution behavior, which is very common in HarmonyOS and other operating systems in the industry.

Take UIAbilityContext as an example. New APIs are added to API 9, 10, and 12.

```
declare class UIAbilityContext {
  /**
   * @since 9
   */
  startAbility(): void;
  /**
   * @since 9
   */
  startAbilityForResult(): void;
  /**
   * @since 10
   */
  setMissionContinueState(): void;
  /**
   * @since 12
   */
  backToCallerAbilityWithResult(): Promise<void>;
}
```

**Solution**

To ensure the continuous evolution of the open capabilities of the operating system, when developers use object literals to initialize class instances, if the compilation fails, modification is required.

Avoid using object literals to initialize class instances. Instead, use the **new** method to initialize class instances.

```
// SDK
declare class Base2 {
  // since 9
  getPropA(): number;
  // since 12 new method
  getPropB(): number;
}

// Initialize an instance of a class using the new method.
let b2: Base2 = new Base2();
// Upgrading to API 12 SDK will not result in errors.
```
