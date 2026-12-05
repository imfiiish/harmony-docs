---
title: "@Computed Decorator: Declaring Computed Properties"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-computed
fileName: arkts-new-computed
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > UI Paradigm State Management > State Management V2 > Data Object State Management"
updated: "2026-12-02 11:52:32"
---
# @Computed Decorator: Declaring Computed Properties

When you use the same computation logic repeatedly bound to the UI, to prevent redundant computation, they can use the [@Computed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-computed#computed) computed property. When the state variables that the computed property depends on change, the computation is performed only once. This resolves the redundant computation and performance issues caused by the UI reusing the property multiple times. See the following example.

```
@Computed
get sum() {
  return this.count1 + this.count2 + this.count3;
}
```

```
Text(`${this.count1 + this.count2 + this.count3}`) // Calculate the sum of three counters.
Text(`${this.count1 + this.count2 + this.count3}`) // Repeat the same calculation.
Text(`${this.sum}`) // Read the cached value from the @Computed sum, avoiding redundant calculations.
Text(`${this.sum}`) // Read the cached value from the @Computed sum, avoiding redundant calculations.
```

Before reading this topic, it is advised to familiarize yourself with [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2), [@ObservedV2 and @Trace](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-observedv2-and-trace), and [@Local](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-local).

The @Computed decorator is supported since API version 12.

This decorator can be used in atomic services since API version 12.

This decorator can be used in ArkTS widgets since API version 23.

#### Overview

@Computed is a method decorator that decorates getter methods. It detects changes in the computed properties and ensures the calculation is performed only once when the properties change. Avoid modifying variables inside @Computed, as incorrect usage may lead to untracked data or application freezes. For details, see [Constraints](#constraints).

For simple calculations, using @Computed is not recommended due to its inherent overhead. For complex computations, @Computed provides significant performance benefits.

#### Decorator Description

@Computed syntax:

```
@Computed
get varName(): T {
    return value;
}
```

| @Computed Decorator | Description |
| --- | --- |
| Supported Type | Getter accessor. |
| Initialization from the parent component | Forbidden. |
| Child component initialization | [@Param](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-param). |
| Execution timing | In @ComponentV2, @Computed is initialized when the custom component is created, triggering @Computed computation. In @ObservedV2 decorated classes, @Computed is initialized asynchronously after the @ObservedV2 decorated class instance is created, triggering @Computed computation. When state variables used in the @Computed calculation are modified, the computed property is recalculated. |
| Value assignment allowed | No. @Computed decorated properties are read-only. For details, see [Constraints](#constraints). |

#### Constraints

- @Computed is a method decorator and can only decorate getter methods.
  ```
  @Computed
  get fullName() { // Correct usage.
    return this.firstName + ' ' + this.lastName;
  }
  @Computed val: number = 0; // Incorrect usage. An error is reported during compilation.
  @Computed
  func() { // Incorrect usage. An error is reported during compilation.
  }
  ```
- Methods decorated with @Computed only recompute during initialization or when the state variables used in their calculations change. Avoid performing logic operations other than data retrieval in @Computed decorated getter methods, as shown in the example below.
  ```
  @Entry
  @ComponentV2
  struct Page {
    @Local firstName: string = 'Hua';
    @Local lastName: string = 'Li';
    @Local showFullNameRequestCount: number = 0;
    private fullNameRequestCount: number = 0;
  
    @Computed
    get fullName() {
      console.info('fullName');
      // Avoid assignment logic in @Computed calculations, as @Computed is essentially a getter accessor for optimizing repeated computations.
      // In this example, fullNameRequestCount only represents the number of @Computed recalculations, not the number of times fullName is accessed.
      this.fullNameRequestCount++;
      return this.firstName + ' ' + this.lastName;
    }
  
    build() {
      Column() {
        Text(`${this.fullName}`) // Obtain fullName once.
          .fontSize(20)
          .margin(10)
        Text(`${this.fullName}`) // Obtain fullName again. fullName is obtained twice. However, no recomputation occurs, as the cached value is read.
          .fontSize(20)
          .margin(10)
  
        // Clicking the button obtains the value of fullNameRequestCount.
        Text(`count ${this.showFullNameRequestCount}`)
          .fontSize(20)
          .margin(10)
        Button('get fullName')
          .width(300)
          .margin(10)
          .onClick(() => {
            this.showFullNameRequestCount = this.fullNameRequestCount;
          })
      }
      .width('100%')
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/kZvkrz89SW2GdwUViQ6Hug/en-us_image_0000002828668681.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A34D7FB0DD92B7FB8884580EF87C21E952B6A2BC644BEF09759C4DF0261C62F)
- In @Computed decorated getter methods, do not modify properties involved in the calculation to prevent infinite recomputation leading to application freezes.
  In the following example, calculating **fullName1** triggers the change of **this.lastName**; the change of **this.lastName** triggers the calculation of **fullName2.** During the calculation of **fullName2**, **this.firstName** is changed, which triggers the recalculation of **fullName1** again, resulting in circular calculation and eventually causing application freezing.
  ```
  @Entry
  @ComponentV2
  struct Page {
    @Local firstName: string = 'Hua';
    @Local lastName: string = 'Li';
  
    @Computed
    get fullName1() {
      console.info('fullName1');
      this.lastName += 'a'; // Incorrect usage. The properties involved in computation cannot be changed.
      return this.firstName + ' ' + this.lastName;
    }
  
    @Computed
    get fullName2() {
      console.info('fullName2');
      this.firstName += 'a'; // Incorrect usage. The properties involved in computation cannot be changed.
      return this.firstName + ' ' + this.lastName;
    }
  
    build() {
      Column() {
        Text(`${this.fullName1}`)
          .fontSize(20)
          .margin(10)
        Text(`${this.fullName2}`)
          .fontSize(20)
          .margin(10)
      }
      .width('100%')
    }
  }
  ```
- @Computed cannot be used together with [!! for two-way binding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-binding#overview). Properties decorated with @Computed are getter accessors. They are not synchronized by child components and cannot be assigned. Custom setter implementations for computed properties will not take effect and will result in a compilation error.
  ```
  @ComponentV2
  struct Child {
    @Param double: number = 100;
    @Event $double: (val: number) => void;
  
    build() {
      Button('ChildChange')
        .width(300)
        .margin(10)
        .onClick(() => {
          this.$double(200);
        })
    }
  }
  
  @Entry
  @ComponentV2
  struct Index {
    @Local count: number = 100;
  
    @Computed
    get double() {
      return this.count * 2;
    }
  
    // Custom setters for @Computed decorated properties have no effect and will cause a compile-time error.
    set double(newValue : number) {
      this.count = newValue / 2;
    }
  
    build() {
      Scroll() {
        Column({ space: 3 }) {
          Text(`${this.count}`)
          // Incorrect usage. @Computed decorated properties are read-only and cannot be used together with two-way binding. A compile-time error will occur.
          Child({ double: this.double!! })
        }
      }
    }
  }
  ```
- @Computed is a feature of state management V2 and can only be used in @ComponentV2 and @ObservedV2.
- When using multiple @Computed decorated properties together, avoid circular dependencies to prevent infinite loops during computation.
  ```
  @Local a : number = 1;
  @Computed
  get b() {
    return this.a + ' ' + this.c;  // Incorrect usage. There is a circular dependency: b -> c -> b.
  }
  @Computed
  get c() {
    return this.a + ' ' + this.b; // Incorrect usage. There is a circular dependency: c -> b -> c.
  }
  ```
- The @Computed decorator caches the result of the decorated function. If the state variable that @Computed depends on is modified, the cached result is not updated synchronously. Instead, @Computed recomputes the result in the next frame and updates the UI components bound to @Computed. If you synchronously obtain the value of @Computed after modifying the state variable it depends on, the value obtained is the cached value from before the modification.
  ```
  @Entry
  @ComponentV2
  struct Page {
    @Local count: number = 1;
  
    // Use @Computed to cache computed data.
    @Computed
    get computedDouble(): number {
      return this.count * 2;
    }
  
    // Use a getter to compute data directly.
    get normalDouble(): number {
      return this.count * 2;
    }
  
    build() {
      Column() {
        Text(`count: ${this.count}`)
          .fontSize(20)
          .margin(10)
        Text(`double: ${this.computedDouble}`)
          .fontSize(20)
          .margin(10)
        Button('change count')
          .width(300)
          .margin(10)
          .onClick(() => {
            this.count = 10;
            // Synchronously obtain the value of a regular getter function, which is 20.
            console.info('Normal double: ' + this.normalDouble);
            // Synchronously obtain the value of @Computed, which is the cached value 2 before modification, not 20.
            console.info('Computed double: ' + this.computedDouble);
          })
      }
      .width('100%')
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/TxmtOvU8QO2uh18lomlcnw/en-us_image_0000002800268802.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=7CE3D36F6322950CFCC90F810059EE87FE95709E11FE234BE575DF0B3C939DA2)

#### Use Cases

#### The @Computed Decorated Getter is Evaluated Only Once Upon Property Change

1. Using a computed property in a custom component
  - Clicking the first button changes the value of lastName, triggering a recomputation of the @Computed decorated property fullName.
  - this.fullName is bound to two Text components. The fullName log shows that the computation occurs only once.
  - For the first two Text components, the this.lastName +' '+ this.firstName logic is evaluated twice.
  - If multiple UI elements require the same computed logic this.lastName +' '+ this.firstName, you can use a computed property to reduce redundant calculations.
  - Clicking the second button increments the value of age, but the UI remains unchanged. This is because age is not a state variable, and only changes to observed variables can trigger the recomputation of the @Computed decorated property fullName.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  const TAG = '[Sample_Textcomponent]';
  const DOMAIN = 0xF811;
  const BUNDLE = 'Textcomponent_';
  
  @Entry
  @ComponentV2
  struct CustomComponentUse {
    @Local firstName: string = 'Li';
    @Local lastName: string = 'Hua';
    age: number = 20; // Computed cannot be triggered.
  
    @Computed
    get fullName() {
      hilog.info(DOMAIN, TAG, BUNDLE + '---------Computed----------');
      return this.firstName + ' ' + this.lastName + this.age;
    }
  
    build() {
      Column() {
        Text(this.lastName + ' ' + this.firstName)
          .fontSize(20)
          .margin(10)
        Text(this.lastName + ' ' + this.firstName)
          .fontSize(20)
          .margin(10)
        Divider()
        Text(this.fullName)
          .fontSize(20)
          .margin(10)
        Text(this.fullName)
          .fontSize(20)
          .margin(10)
        Button('changed lastName')
          .width(300)
          .margin(10)
          .onClick(() => {
            this.lastName += 'a';
          })
  
        Button('changed age')
          .width(300)
          .margin(10)
          .onClick(() => {
            this.age++;  // Computed cannot be triggered.
          })
      }
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/-n5HZMV2RZiVEWjugqbKpA/en-us_image_0000002800108862.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C94077D77F17B4D7551837EDC2FFA14A645509CCAB8ABFCCA017B650D4C4EFB)
  Computed properties inherently introduce performance overhead. In practical development, note the following:
  - For simple logic, avoid computed properties and compute directly.
  - If the logic is used only once in the view, skip the computed property and evaluate inline.
2. Using a computed property in an @ObservedV2 decorated class
  Clicking the button changes the value of **lastName**, triggering the @Computed decorated property **fullName** to recompute once.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  const TAG = '[Sample_Textcomponent]';
  const DOMAIN = 0xF811;
  const BUNDLE = 'Textcomponent_';
  
  @ObservedV2
  class Name {
    @Trace public firstName: string = 'Hua';
    @Trace public lastName: string = 'Li';
  
    @Computed
    get fullName() {
      hilog.info(DOMAIN, TAG, BUNDLE + '---------Computed----------');
      return this.firstName + ' ' + this.lastName;
    }
  }
  
  const name: Name = new Name();
  
  @Entry
  @ComponentV2
  struct ObservedV2ClassUser {
    name1: Name = name;
  
    build() {
      Column() {
        Text(this.name1.fullName)
          .fontSize(20)
          .margin(10)
        Text(this.name1.fullName)
          .fontSize(20)
          .margin(10)
        // Tap the Button to change lastName, triggering fullName recomputation. The value is computed only once.
        Button('changed lastName')
          .width(300)
          .margin(10)
          .onClick(() => {
            this.name1.lastName += 'a';
          })
      }
      .width('100%')
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/OPvFGANwTQ6YupkJX4nM7g/en-us_image_0000002828548759.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=92ADE5C32811F87E19038FE266F2BC4C742D7B227CD1A20C3F71DCF381ECD5C0)

#### @Monitor Can Listen for the Changes of the @Computed Decorated Properties

The following example shows how to use computed properties to calculate fahrenheit and kelvin, and use @Monitor to listen for the changes of the computed properties:

- Clicking **-** decrements **celsius**, updates **fahrenheit**, then updates **kelvin**, which triggers **onKelvinMonitor**.
- Clicking **+** increments **celsius++**, updates **fahrenheit**, then updates **kelvin**, which triggers **onKelvinMonitor**.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  const TAG = '[Sample_Textcomponent]';
  const DOMAIN = 0xF811;
  const BUNDLE = 'Textcomponent_';
  
  @Entry
  @ComponentV2
  struct ComputedPropertyResolution {
    @Local celsius: number = 20;
  
    @Computed
    get fahrenheit(): number {
      return this.celsius * 9 / 5 + 32; // C -> F
    }
  
    @Computed
    get kelvin(): number {
      return (this.fahrenheit - 32) * 5 / 9 + 273.15; // F -> K
    }
  
    @Monitor('kelvin')
    onKelvinMonitor(mon: IMonitor) {
      hilog.info(DOMAIN, TAG, BUNDLE + 'kelvin changed from' + mon.value()?.before + ' to ' + mon.value()?.now);
    }
  
    build() {
      Column({ space: 20 }) {
        Row({ space: 20 }) {
          Button('-')
            .onClick(() => {
              this.celsius--;
            })
  
          Text(`Celsius ${this.celsius.toFixed(1)}`).fontSize(40)
  
          Button('+')
            .onClick(() => {
              this.celsius++;
            })
        }
  
        Text(`Fahrenheit ${this.fahrenheit.toFixed(2)}`)
          .fontSize(40)
          .margin(10)
        Text(`Kelvin ${this.kelvin.toFixed(2)}`)
          .fontSize(40)
          .margin(10)
      }
      .width('100%')
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/GoBR9eFFSXy1rWhi2aIgjg/en-us_image_0000002828668683.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=8449EDCEDB1688374DA6AFE25D85BFF90C13BD209BD6F123304FE0115E170518)

#### @Computed Decorated Properties Can Initialize @Param

The following example shows how to use an @Computed decorated property to initialize @Param.

- Clicking **Button('-')** and **Button('+')** changes the value of **quantity**, which is decorated with @Trace and can be observed when it is changed.
- The change of **quantity** triggers the recomputation of **total** and **qualifiesForDiscount**.
- The change of **total** and **qualifiesForDiscount** triggers the update of the **Text** component corresponding to the **Child** component.
  ```
  @ObservedV2
  class Article {
    @Trace public quantity: number = 0;
    public unitPrice: number = 0;
  
    constructor(quantity: number, unitPrice: number) {
      this.quantity = quantity;
      this.unitPrice = unitPrice;
    }
  }
  
  @Entry
  @ComponentV2
  struct ComputingInitParam {
    @Local shoppingBasket: Article[] = [new Article(1, 20), new Article(5, 2)];
  
    @Computed
    get total(): number {
      return this.shoppingBasket.reduce((acc: number, item: Article) => acc + (item.quantity * item.unitPrice), 0);
    }
  
    @Computed
    get qualifiesForDiscount(): boolean {
      return this.total >= 100;
    }
  
    build() {
      Column() {
        Text(`Shopping List: `)
          .fontSize(30)
          .margin(10)
        ForEach(this.shoppingBasket, (item: Article) => {
          Row() {
            Text(`unitPrice: ${item.unitPrice}`)
              .fontSize(20)
              .margin(10)
            // Tap the Button to decrease quantity, triggering recomputation of total and qualifiesForDiscount.
            Button('-')
              .onClick(() => {
                if (item.quantity > 0) {
                  item.quantity--;
                }
              })
            Text(`quantity: ${item.quantity}`)
              .fontSize(20)
              .margin(10)
            // Tap the Button to increase quantity, triggering recomputation of total and qualifiesForDiscount.
            Button('+')
              .onClick(() => {
                item.quantity++;
              })
          }
          .width('100%')
  
          Divider()
        })
        Child({ total: this.total, qualifiesForDiscount: this.qualifiesForDiscount })
      }
      .alignItems(HorizontalAlign.Start)
    }
  }
  
  @ComponentV2
  struct Child {
    @Param total: number = 0;
    @Param qualifiesForDiscount: boolean = false;
  
    build() {
      Row() {
        Text(`Total: ${this.total} `)
          .fontSize(30)
          .margin(10)
        Text(`Discount: ${this.qualifiesForDiscount} `)
          .fontSize(30)
          .margin(10)
      }
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/szUpA5oeSnOno5pzwYSfhQ/en-us_image_0000002800268804.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=E71963B6C3EF51A2F3D471E0CDDFC1251688CA226F537D6F73D287CCE0438D2D)
