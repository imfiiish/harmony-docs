---
title: "getTarget API: Obtaining Original Objects"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-gettarget
fileName: arkts-new-gettarget
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > UI Paradigm State Management > Auxiliary APIs"
updated: "2026-12-02 11:51:22"
---
# getTarget API: Obtaining Original Objects

To obtain the original object before a proxy is added by the state management framework, you can use the [getTarget](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-statemanagement#gettarget) API.

Before reading this topic, you are advised to review [@Observed](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-observed-and-objectlink) and [@ObservedV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-observedv2-and-trace).

The **getTarget** API in UIUtils is supported since API version 12.

#### Overview

The state management framework adds proxies to original objects of the class, Date, Map, Set, and Array types to observe attribute changes and API invoking. Proxies will change the variable types. In scenarios such as type determination and Node-API invoking, unexpected results may be generated because the variable type is not the type of the original object.

- Import the UIUtils to use the **getTarget** API.
  ```
  import { UIUtils } from '@kit.ArkUI';
  ```
- In state management V1, proxies are added to the following to observe changes in top-level properties or changes triggered by API calls: (1) instances of classes decorated with @Observed; (2) objects of the class, Date, Map, Set, and Array types decorated with [@State](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state) or other state variable decorators.
- In state management V2, proxies are added to the following to observe changes triggered by API calls: objects of the Date, Map, Set, and Array types decorated with [@Trace](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-observedv2-and-trace), [@Local](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-local), or other state variable decorators.

The **getTarget** API is used to obtain the original objects of these proxy objects.

#### Constraints

- Only the parameters of the object type can be passed by **getTarget**.
  ```
  import { UIUtils } from '@kit.ArkUI';
  let resNumber = UIUtils.getTarget(2); // Passing a non-object type argument causes a compilation error.
  let resObject = UIUtils.getTarget(2 as Object); // Non-object type input parameter. The input value is returned directly, bypassing the compilation interception. This is an incorrect usage.
  ```
  ```
  import { UIUtils } from '@kit.ArkUI';
  @Observed
  class Info {
    public name: string = 'Tom';
  }
  let info: Info = new Info();
  let rawInfo: Info = UIUtils.getTarget (info); // Correct usage.
  ```
- Changes to the content in the original object obtained by **getTarget** cannot be observed nor trigger UI re-renders.
  ```
  import { UIUtils } from '@kit.ArkUI';
  @Observed
  class Info {
    public name: string = 'Tom';
  }
  @Entry
  @Component
  struct GetTargetObject {
    @State info: Info = new Info();
  
    build() {
      Column() {
        Text(`info.name: ${this.info.name}`)
          .fontSize(20)
          .margin(10)
        Button('Change Proxy Object Properties')
          .width(300)
          .margin(10)
          .onClick(() => {
            this.info.name = 'Alice'; // The Text component can be re-rendered.
          })
        Button('Change Original Object Properties')
          .width(300)
          .margin(10)
          .onClick(() => {
            let rawInfo: Info = UIUtils.getTarget(this.info);
            rawInfo.name = 'Bob'; // The Text component cannot be re-rendered.
          })
      }
      .width('100%')
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/MTnN5I_qTaKerHRxZVR4aw/en-us_image_0000002828548769.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA8EF658048D22B4EFFA281B3D7A862B8B3F7C17DE762035CA33798D19A5EB96)

#### Use Scenarios

#### Obtaining the Original Object Before Proxy Addition in State Management V1

State management V1 adds proxies to the following objects:

1. Instances of classes decorated with @Observed. A proxy is automatically added to an instance of a class decorated with @Observed when the instance is created. This occurs during the new process. In the following example, classes not decorated with @Observed are not proxied.

```
@Observed
class ObservedClass {
  public name: string = 'Tom';
}
class NonObservedClass {
  public name: string = 'Tom';
}
let observedClass: ObservedClass = new ObservedClass(); // Proxied.
let nonObservedClass: NonObservedClass = new NonObservedClass(); // Not proxied.
```

1. Complex-type objects decorated with state variable decorators. Proxies are added to objects of the Class, Map, Set, Date, or Array type decorated with @State, @Prop, or other state variable decorators. If the object is already a proxy, no new proxy is added.

```
@Observed
class ObservedClassOne {
  public name: string = 'Tom';
}
class NonObservedClassOne {
  public name: string = 'Tom';
}
let observedClass: ObservedClassOne = new ObservedClassOne(); // Proxied.
let nonObservedClass: NonObservedClassOne = new NonObservedClassOne(); // Not proxied.
@Entry
@Component
struct GetTargetNoChange {
  @State observedObject: ObservedClassOne = observedClass; // No new proxy is created (the object is already proxied).
  @State nonObservedObject: NonObservedClassOne = nonObservedClass; // A proxy is created.
  @State numberList: number[] = [1, 2, 3]; // A proxy is created for the Array type.
  @State sampleMap: Map<number, string> = new Map([[0, 'a'], [1, 'b'], [3, 'c']]); // A proxy is created for the Map type.
  @State sampleSet: Set<number> = new Set([0, 1, 2, 3, 4]); // A proxy is created for the Set type.
  @State sampleDate: Date = new Date(); // A proxy is created for the Date type.

  build() {
    Column() {
      Text(`this.observedObject === observedClass: ${this.observedObject === observedClass}`) // true
        .fontSize(20)
        .margin(10)
      Text(`this.nonObservedObject === nonObservedClass: ${this.nonObservedObject === nonObservedClass}`) // false
        .fontSize(20)
        .margin(10)
    }
    .width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/8dgfQAJGQyiC7Jt6t71J_A/en-us_image_0000002828668693.png?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=89F2AB7A98A12E7ED82E9F666182730B06A5CC7A48A6C59E7473D6CC299324AD)

Use **UIUtils.getTarget** to obtain the original objects before proxies are added.

```
import { UIUtils } from '@kit.ArkUI';
@Observed
class ObservedClass {
  public name: string = 'Tom';
}
class NonObservedClass {
  public name: string = 'Tom';
}
let observedClass: ObservedClass = new ObservedClass(); // Proxied.
let nonObservedClass: NonObservedClass = new NonObservedClass(); // Not proxied.
let globalNumberList: number[] = [1, 2, 3]; // Not proxied.
let globalSampleMap: Map<number, string> = new Map([[0, 'a'], [1, 'b'], [3, 'c']]); // Not proxied.
let globalSampleSet: Set<number> = new Set([0, 1, 2, 3, 4]); // Not proxied.
let globalSampleDate:Date = new Date (); // Not proxied.
@Entry
@Component
struct GetTargetAgent {
  @State observedObject: ObservedClass = observedClass; // No new proxy is created (the object is already proxied).
  @State nonObservedObject: NonObservedClass = nonObservedClass; // A proxy is created.
  @State numberList: number[] = globalNumberList; // A proxy is created for the Array type.
  @State sampleMap: Map<number, string> = globalSampleMap; // A proxy is created for the Map type.
  @State sampleSet: Set<number> = globalSampleSet; // A proxy is created for the Set type.
  @State sampleDate: Date = globalSampleDate; // A proxy is created for the Date type.

  build() {
    Column() {
      Text(`this.observedObject === observedClass: ${this.observedObject ===
        observedClass}`) // true
        .fontSize(20)
        .margin(10)
      Text(`UIUtils.getTarget(this.nonObservedObject) === nonObservedClass: ${UIUtils.getTarget(this.nonObservedObject) ===
        nonObservedClass}`) // true
        .fontSize(20)
        .margin(10)
      Text(`UIUtils.getTarget(this.numberList) === globalNumberList: ${UIUtils.getTarget(this.numberList) ===
        globalNumberList}`) // true
        .fontSize(20)
        .margin(10)
      Text(`UIUtils.getTarget(this.sampleMap) === globalSampleMap: ${UIUtils.getTarget(this.sampleMap) ===
        globalSampleMap}`) // true
        .fontSize(20)
        .margin(10)
      Text(`UIUtils.getTarget(this.sampleSet) === globalSampleSet: ${UIUtils.getTarget(this.sampleSet) ===
        globalSampleSet}`) // true
        .fontSize(20)
        .margin(10)
      Text(`UIUtils.getTarget(this.sampleDate) === globalSampleDate: ${UIUtils.getTarget(this.sampleDate) ===
        globalSampleDate}`) // true
        .fontSize(20)
        .margin(10)
    }
    .width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/8xNkEd4mQay-CEXcfkXtiw/en-us_image_0000002800268814.png?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E732B6FB505ED555F6A5149C73DD5974A09D0CE58268EBA2DB22692EAA8D37E)

#### Obtaining the Original Object Before Proxy Addition in State Management V2

In state management V2, proxies are added to objects of the Map, Set, Date, and Array type decorated with @Trace, @Local, or other state variable decorators. Unlike in state management V1, no proxies are added to class instances in state management V2.

```
@ObservedV2
class ObservedClassTwo {
  @Trace public name: string = 'Tom';
}
let globalObservedObject: ObservedClassTwo = new ObservedClassTwo(); // Not proxied.
let globalNumberList: number[] = [1, 2, 3]; // Not proxied.
let globalSampleMap: Map<number, string> = new Map([[0, 'a'], [1, 'b'], [3, 'c']]); // Not proxied.
let globalSampleSet: Set<number> = new Set([0, 1, 2, 3, 4]); // Not proxied.
let globalSampleDate:Date = new Date (); // Not proxied.
@Entry
@ComponentV2
struct GetAgentObject {
  @Local observedObject: ObservedClassTwo = globalObservedObject; // Objects in V2 are not proxied.
  @Local numberList: number[] = globalNumberList; // A proxy is created for the Array type.
  @Local sampleMap: Map<number, string> = globalSampleMap; // A proxy is created for the Map type.
  @Local sampleSet: Set<number> = globalSampleSet; // A proxy is created for the Set type.
  @Local sampleDate: Date = globalSampleDate; // A proxy is created for the Date type.

  build() {
    Column() {
      Text(`this.observedObject === globalObservedObject ${this.observedObject === globalObservedObject}`) // true
        .fontSize(20)
        .margin(10)
      Text(`this.numberList === globalNumberList ${this.numberList === globalNumberList}`) // false
        .fontSize(20)
        .margin(10)
    }
    .width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/f8xHjlfRQQ2tJX9zhHwqKA/en-us_image_0000002800108874.png?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=387A4F7DC46385DECC1E3AB2AEEF512EA221BC8EEA656F7699E7AC3E78E0ACCC)

Use **UIUtils.getTarget** to obtain the original objects before proxies are added.

```
import { UIUtils } from '@kit.ArkUI';
@ObservedV2
class ObservedClassThree {
  @Trace public name: string = 'Tom';
}
let globalObservedObject: ObservedClassThree = new ObservedClassThree(); // Not proxied.
let globalNumberList: number[] = [1, 2, 3]; // Not proxied.
let globalSampleMap: Map<number, string> = new Map([[0, 'a'], [1, 'b'], [3, 'c']]); // Not proxied.
let globalSampleSet: Set<number> = new Set([0, 1, 2, 3, 4]); // Not proxied.
let globalSampleDate:Date = new Date (); // Not proxied.
@Entry
@ComponentV2
struct GetBeforeAgent {
  @Local observedObject: ObservedClassThree = globalObservedObject; // Objects in V2 are not proxied.
  @Local numberList: number[] = globalNumberList; // A proxy is created for the Array type.
  @Local sampleMap: Map<number, string> = globalSampleMap; // A proxy is created for the Map type.
  @Local sampleSet: Set<number> = globalSampleSet; // A proxy is created for the Set type.
  @Local sampleDate: Date = globalSampleDate; // A proxy is created for the Date type.

  build() {
    Column() {
      Text(`this.observedObject === globalObservedObject ${this.observedObject ===
        globalObservedObject}`) // true
        .fontSize(20)
        .margin(10)
      Text(`UIUtils.getTarget(this.numberList) === globalNumberList: ${UIUtils.getTarget(this.numberList) ===
        globalNumberList}`) // true
        .fontSize(20)
        .margin(10)
      Text(`UIUtils.getTarget(this.sampleMap) === globalSampleMap: ${UIUtils.getTarget(this.sampleMap) ===
        globalSampleMap}`) // true
        .fontSize(20)
        .margin(10)
      Text(`UIUtils.getTarget(this.sampleSet) === globalSampleSet: ${UIUtils.getTarget(this.sampleSet) ===
        globalSampleSet}`) // true
        .fontSize(20)
        .margin(10)
      Text(`UIUtils.getTarget(this.sampleDate) === globalSampleDate: ${UIUtils.getTarget(this.sampleDate) ===
        globalSampleDate}`) // true
        .fontSize(20)
        .margin(10)
    }
    .width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/j3_n4WBGSaql7SQ4aXocpQ/en-us_image_0000002828548771.png?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=7AAF0F18450EA4A057D909BB6DDAE0AC7E0CBD5302BD6F60D5A1BA456AE732AE)

In state management V2, decorators generate getter and setter methods for the decorated variables, and add the **__ob_** prefix to the original variable names. For performance purposes, the **getTarget** API does not process the prefix added by decorators in V2. Therefore, when an instance of a class decorated with @ObservedV2 is passed to the **getTarget** API, the returned object remains the instance itself, and the property name decorated with @Trace still has the **__ob_** prefix.

This prefix causes some Node-APIs to fail to process object properties as expected.

Example:

Affected Node-APIs include the following:

```
@ObservedV2
class Info {
  @Trace public name: string = 'Tom';
  @Trace public age: number = 24;
}
let info: Info = new Info(); // info instance passed in through Node-APIs.
```

| Name | Result |
| --- | --- |
| [napi_get_property_names](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-about-property#napi_get_property_names) | Returns property names with the **__ob_** prefix, for example, **__ob_name** or **__ob_age**. |
| [napi_set_property](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-about-property#napi_set_property) | Changes values successfully using the original name (for example, **name**) or the name with the **__ob_** prefix (for example, **__ob_name**). |
| [napi_get_property](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-about-property#napi_get_property) | Obtains values using the original name (for example, **name**) or the name with the **__ob_** prefix (for example, **__ob_name**). |
| [napi_has_property](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-about-property#napi_has_property) | Returns **true** for both the original name (for example, **name**) or the name with the **__ob_** prefix (for example, **__ob_name**). |
| [napi_delete_property](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-about-property#napi_delete_property) | Requires the **__ob_** prefix for successful deletion. |
| [napi_has_own_property](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-about-property#napi_has_own_property) | Returns **true** for both the original name (for example, **name**) or the name with the **__ob_** prefix (for example, **__ob_name**). |
| [napi_set_named_property](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-about-property#napi_set_named_property) | Changes values successfully using the original name (for example, **name**) or the name with the **__ob_** prefix (for example, **__ob_name**). |
| [napi_get_named_property](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-about-property#napi_get_named_property) | Obtains values using the original name (for example, **name**) or the name with the **__ob_** prefix (for example, **__ob_name**). |
| [napi_has_named_property](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-about-property#napi_has_named_property) | Returns **true** for both the original name (for example, **name**) or the name with the **__ob_** prefix (for example, **__ob_name**). |
