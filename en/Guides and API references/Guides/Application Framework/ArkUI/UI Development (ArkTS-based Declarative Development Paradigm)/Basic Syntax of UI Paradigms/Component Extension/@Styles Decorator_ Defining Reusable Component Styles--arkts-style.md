---
title: "@Styles Decorator: Defining Reusable Component Styles"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-style
fileName: arkts-style
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Basic Syntax of UI Paradigms > Component Extension"
updated: "2026-12-02 11:52:01"
---
# @Styles Decorator: Defining Reusable Component Styles

If the style of each component needs to be set individually, a large amount of repetitive style code will appear during development. While you can copy and paste, to keep the code concise and easier to maintain, we provide the [@Styles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-decorator-styles#styles) decorator, which allows you to extract common styles for reuse.

@Styles eliminates repetitive style setup by allowing you to apply preconfigured styles with a single method invocation.

The APIs of this module are supported since API version 9.

This decorator can be used in ArkTS widgets since API version 9.

This decorator can be used in atomic services since API version 11.

#### How to Use

- Currently, @Styles supports only [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) and [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events).
- @Styles can be defined within a component or globally. When it is defined globally, the **function** keyword must precede the method name. When it is defined within a component, the **function** keyword is not required. For details, see [Using Component-Local and Global @Styles](#using-component-local-and-global-styles).
- The priority of @Styles defined inside a component declaration is higher than that of @Styles defined outside a component declaration. The framework preferentially searches for @Styles within the current component.

@Styles can only be used within the current file and does not support export.

If you need to export styles, you are advised to use [AttributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-user-defined-extension-attributemodifier).

@Styles defined within a component can access the component's constants and state variables through **this**, and can change the values of state variables through events in @Styles. The following is an example:

```
@Entry
@Component
struct FancyUse {
  @State heightValue: number = 50;

  @Styles
  fancy() {
    .height(this.heightValue)
    .backgroundColor(Color.Blue)
    .onClick(() => {
      this.heightValue = 100;
    })
  }

  build() {
    Column() {
      // Provide style settings for Button through fancy.
      Button('change height')
        .fancy()
    }
    .height('100%')
    .width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/nRppGb2eSFCn45uevnvZKA/en-us_image_0000002828668577.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=22E83846229E7B2C8FE0D38CC8718BEBEAFD755E6BA8343864BF310821ED6D11)

#### Constraints

- @Styles does not support passing parameters. A compilation error will be thrown if parameters are provided.

```
  // Incorrect: @Styles does not support parameters. A compilation error will be thrown.
  @Styles
  function globalFancy (value: number) {
    .width(value)
  }
```

```
// Correct usage.
  @Styles
  function globalFancy() {
    .width(100)
  }
```

- Conditional rendering statements are not supported in the @Styles method. Attributes within conditional rendering statements do not take effect.

```
  // Incorrect usage.
  @Styles
  function backgroundColorStyle() {
    if (true) {
      .backgroundColor(Color.Red)
    }
  }
```

```
// Correct usage.
  @Styles
  function backgroundColorStyle() {
    .backgroundColor(Color.Red)
  }
```

#### Use Scenarios

#### Using Component-Local and Global @Styles

```
// Styles encapsulated by @Styles defined globally.
@Styles
function globalFancy1() {
  .width(150)
  .height(100)
  .backgroundColor(Color.Pink)
}

@Entry
@Component
struct GlobalFancy {
  @State heightValue: number = 100;

  // Styles encapsulated by @Styles defined within the component.
  @Styles
  fancy() {
    .width(200)
    .height(this.heightValue)
    .backgroundColor(Color.Gray)
    .onClick(() => {
      this.heightValue = 200;
    })
  }

  build() {
    Column({ space: 10 }) {
      // Use styles encapsulated by global @Styles.
      Text('FancyA')
        .globalFancy1()
        .fontSize(30)
      // Use styles encapsulated by @Styles within the component.
      Text('FancyB')
        .fancy()
        .fontSize(30)
    }
    .width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/J_Mr9VYwTRuWfgPYYldhmA/en-us_image_0000002800268694.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7228C104C0B8ED9FADD69EABF0325D844A46DAE13CC650079C602AE4CEED1B9)
