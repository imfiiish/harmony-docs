---
title: "wrapBuilder: Encapsulating Global @Builder"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-wrapbuilder
fileName: arkts-wrapbuilder
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Basic Syntax of UI Paradigms > Component Extension"
updated: "2026-12-02 11:51:53"
---
# wrapBuilder: Encapsulating Global @Builder

When multiple global @Builder functions are used within a single struct to implement different UI effects, code maintenance becomes challenging and the page structure appears cluttered. In this case, you can use [wrapBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-wrapbuilder) to encapsulate the global @Builder.

Before reading this topic, you are advised to read [@Builder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builder).

The initial APIs of this module are supported since API version 11.

Since API version 12, wrapBuilder is supported in atomic services.

Since API version 22, you are advised to use [mutableBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-mutablebuilder) to update the UI after the second assignment.

When the @Builder method is assigned to a variable or array, it cannot be used in the UI method.

```
@Builder
function builderElement() {}

let builderArr: Function[] = [builderElement];
@Builder
function testBuilder() {
  // After builderElement is assigned to a variable or array, it cannot be used in UI methods.
  ForEach(builderArr, (item: Function) => {
    item();
  })
}
```

In the preceding code, **builderArr** is an array of @Builder methods. When you obtain each @Builder method in the ForEach loop, an issue arises where the @Builder method cannot be used in the UI method.

To address this issue, **wrapBuilder** is introduced as a global @Builder encapsulation function. wrapBuilder returns a **WrappedBuilder** object, which is used to assign and transfer the [global @Builder decorated function](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builder#global-custom-builder-function).

#### Available APIs

A template function that returns a **WrappedBuilder** object.

```
declare function wrapBuilder<Args extends Object[]>(builder: (...args: Args) => void): WrappedBuilder<Args>;
```

The **WrappedBuilder** object is also a template class.

```
declare class WrappedBuilder<Args extends Object[]> {
  builder: (...args: Args) => void;

  constructor(builder: (...args: Args) => void);
}
```

The template parameter **Args extends Object[]** needs to match the type of the @Builder function parameter.

How to use:

```
let builderVar: WrappedBuilder<[string, number]> = wrapBuilder(MyBuilder);
let builderArr: WrappedBuilder<[string, number]>[] = [wrapBuilder(MyBuilder)]; // Can be placed in an array.
```

#### Constraints

1. **wrapBuilder** only accepts a [global @Builder decorated function](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builder#global-custom-builder-function) as its parameter.
2. The **builder** property of the **WrappedBuilder** object can be used only in the struct.

#### Assigning a Value to a Variable Using the @Builder Method

Use the **myBuilder** method decorated with the @Builder decorator as the parameter of **wrapBuilder**, and assign the return value of **wrapBuilder** to the **globalBuilder** variable. In this way, the @Builder method can be used after being assigned to a variable.

```
@Builder
function myBuilder(value: string, size: number) {
  Text(value)
    .fontSize(size)
    .margin(10)
}

// Use wrapBuilder to wrap myBuilder and assign it to the globalBuilder variable.
let globalBuilder: WrappedBuilder<[string, number]> = wrapBuilder(myBuilder);

@Entry
@Component
struct TestIndex {
  @State message: string = 'Hello World';

  build() {
    Row() {
      Column() {
        globalBuilder.builder(this.message, 50);
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/v17U58MPQ6uM0-otJ2HgjQ/en-us_image_0000002800268690.png?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=79BD3EAAEF2979D8DDC55E9485F02ADE44118D8D7885E420F3D1ABD5FB1AC0BC)

#### Assigning a Value to a Variable by the @Builder Method to Use the Variable in UI Syntax

The custom component IndexItem uses ForEach to render different @Builder functions. You can use the wrapBuilder array declared by builderArr to implement different @Builder functions. This results in cleaner and more organized code.

```
@Builder
function myBuilder0(value: string, size: number) {
  Text(value)
    .fontSize(size)
    .fontColor(Color.Blue)
    .margin(10)
}

@Builder
function yourBuilder(value: string, size: number) {
  Text(value)
    .fontSize(size)
    .fontColor(Color.Pink)
    .margin(10)
}

const builderArr: WrappedBuilder<[string, number]>[] = [wrapBuilder(myBuilder0), wrapBuilder(yourBuilder)];

@Entry
@Component
struct IndexItem {
  @Builder
  IndexItem() {
    // IndexItem uses ForEach to render different @Builder functions
    ForEach(builderArr, (item: WrappedBuilder<[string, number]>) => {
      item.builder('Hello World', 30);
    })
  }

  build() {
    Row() {
      Column() {
        this.IndexItem();
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/WwWF-FywQcWJiNtupV5e-g/en-us_image_0000002800108752.png?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=799237090AF85BF1CFC2EFF60821E42380D4C7EF2AFACAF5F3EDBB608C491A13)

#### Assigning a Value to a Class or API Attribute Using the @Builder Method

Use the @Builder-decorated method myBuilder as the parameter of **wrapBuilder**, and assign the return value of **wrapBuilder** to the attribute in the ChildOptions API. The attribute can then be passed to other child components as data for invocation.

```
@Builder
function myBuilder(value: string, size: number) {
  Text(value)
    .fontSize(size)
    .margin(10)
}

interface ChildOptions {
  wrappedBuilder: WrappedBuilder<[string, number]>; // The attribute of the WrappedBuilder type can transfer the @Builder function.
}

@Entry
@Component
struct Index {
  childOptions: ChildOptions = {
    wrappedBuilder: wrapBuilder(myBuilder)
  };

  build() {
    Row() {
      Column() {
        Child({ options: this.childOptions })
      }
      .width('100%')
    }
    .height('100%')
  }
}

@Component
struct Child {
  @Prop options: ChildOptions;
  build() {
    this.options.wrappedBuilder.builder('Hello', 20);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/ngVGtHcaSBa5p9Ki7TEyNw/en-us_image_0000002828548647.png?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E996C2BCD9263627E3BE679E425284911687B32AA9C032A067730D33086DAE8)

#### Passing Parameters by Reference

When parameters are transferred by reference, the change of the state variable causes the UI in the @Builder method to be refreshed.

```
class Tmp {
  public paramA2: string = 'hello';
}

@Builder
function overBuilder(param: Tmp) {
  Column() {
    Text(`wrapBuildervalue:${param.paramA2}`)
      .fontSize(20)
      .margin(10)
  }
  .width('100%')
}

const wBuilder: WrappedBuilder<[Tmp]> = wrapBuilder(overBuilder);

@Entry
@Component
struct Parent {
  @State label: Tmp = new Tmp();

  build() {
    Column() {
      // Pass parameters by reference. Changes to label.paramA2 will trigger a UI refresh inside overBuilder.
      wBuilder.builder({ paramA2: this.label.paramA2 });
      Button('Click me')
        .width(300)
        .margin(10)
        .onClick(() => {
          this.label.paramA2 = 'ArkUI';
        })
    }
    .width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/_Q4bMsy9SRm1nkKlOuuzyA/en-us_image_0000002828668575.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B279FCD564F043B4DC6C8AFA9595D6FD6B1908A0C26DE3939EDA16B1CEDD69C)

#### FAQs

#### Failure of Duplicate wrapBuilder Initialization

In the same custom component, the same wrapBuilder can be initialized only once. For example, after the globalBuilder property of builderObj is initialized through wrapBuilder(myBuilderFirst), assigning wrapBuilder(myBuilderSecond) to the property again will not trigger a UI refresh.

```
@Builder
function myBuilderFirst(value: string, size: number) {
  Text('MyBuilderFirst: ' + value)
    .fontSize(size)
    .margin(10)
}

@Builder
function myBuilderSecond(value: string, size: number) {
  Text('MyBuilderSecond: ' + value)
    .fontSize(size)
    .margin(10)
}

interface BuilderModel {
  globalBuilder: WrappedBuilder<[string, number]>;
}

@Entry
@Component
struct TestBuilderIndex {
  @State message: string = 'Hello World';
  @State builderObj: BuilderModel = { globalBuilder: wrapBuilder(myBuilderFirst) };

  aboutToAppear(): void {
    setTimeout(() => {
      // wrapBuilder (myBuilderSecond) does not take effect.
      this.builderObj.globalBuilder = wrapBuilder(myBuilderSecond);
    }, 1000);
  }

  build() {
    Row() {
      Column() {
        this.builderObj.globalBuilder.builder(this.message, 20);
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/93ksyWscRPWDfznvpkrC1A/en-us_image_0000002800268692.png?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8DAEAEA45718D15684FB6A9072CACC3952BCFDF653B395334CB9E214E84131D)
