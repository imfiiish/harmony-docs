---
title: "mutableBuilder: Implementing Dynamic Update of Global @Builder"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-mutablebuilder
fileName: arkts-mutablebuilder
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Basic Syntax of UI Paradigms > Component Extension"
updated: "2026-12-02 11:51:58"
---
# mutableBuilder: Implementing Dynamic Update of Global @Builder

When multiple global [@Builder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builder) functions are used within a single custom component to achieve different UI effects, code maintenance becomes very difficult, and the page is not neat enough. In this case, you can use [wrapBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-wrapbuilder) to encapsulate the global @Builder. However, wrapBuilder does not support dynamically switching @Builder. The [mutableBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-mutablebuilder) API is introduced to implement the dynamic switching of global @Builder.

Since API version 22, developers can use **mutableBuilder** to implement dynamic switching of global @Builder.

Since API version 22, **mutableBuilder** can be used in atomic services.

#### **wrapBuilder** Does Not Support Dynamic Global @Builder

Currently, **wrapBuilder** does not support secondary value assignment. If @Builder is changed, the UI remains unchanged.

```
class TextContent {
  text: string = '';
}

@Builder
function textBuilder(p: TextContent) {
  Text(p.text)
}

@Builder
function buttonBuilder(p: TextContent) {
  Button(p.text)
}

@Entry
@Component
struct Index {
  @State message: string = 'init';
  @State text: WrappedBuilder<[TextContent]> = wrapBuilder(textBuilder); // Use textBuilder for initialization.

  build() {
    Column() {
      this.text.builder({ text: this.message })
      Button().onClick(() => {
        this.text = wrapBuilder(buttonBuilder); // Click Button and replace textBuilder with buttonBuilder for secondary value assignment.
      })
    }
  }
}
```

In the preceding code, **textBuilder** is used to initialize **wrapBuilder**. When the **onClick** event of the **Button** is triggered, reinitializing **wrapBuilder** with **buttonBuilder** does not trigger the update of the corresponding @Builder.

To solve this problem, **mutableBuilder** is introduced as an encapsulation function for dynamic global @Builder. **mutableBuilder** returns a **MutableBuilder** object, which is used for the dynamic refresh of [global @Builder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builder#global-custom-builder-function)

#### API Description

mutableBuilder is a template function that returns a [MutableBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-mutablebuilder#mutablebuilder-2) object. Compared with [WrappedBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-wrapbuilder#wrappedbuilder), **MutableBuilder** can dynamically switch global @Builder functions.

```
declare function mutableBuilder<Args extends Object[]>(builder: BuilderCallback): MutableBuilder<Args>;
```

In addition, MutableBuilder is a template class, which is inherited from [WrappedBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-wrapbuilder#available-apis).

```
declare class MutableBuilder<Args extends Object[]> extends WrappedBuilder<Args> {
}
```

The template parameter **Args extends Object[]** needs to match the type of the @Builder function parameter.

Invocation pattern:

```
let builderVar: MutableBuilder<[string, number]> = mutableBuilder(MyBuilder);
let builderArr: MutableBuilder<[string, number]>[] = [mutableBuilder(MyBuilder)]; // mutableBuilder can be placed in an array.
```

#### Constraints

1. **mutableBuilder** only accepts a [global @Builder decorated function](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builder#global-custom-builder-function) as its argument, local @Builder decorated function is not supported. Otherwise, a compilation error is reported.
  ```
  class TextContent {
    text: string = '';
  }
  
  @Builder
  function globalBuilder(p: TextContent) {
    Text(p.text)
  }
  
  @ComponentV2
  struct MyApp {
    @Local message: string = 'init';
    // Correct usage.
    @Local switchingBuilder: MutableBuilder<[TextContent]> = mutableBuilder(globalBuilder);
    // Incorrect usage. When the local @Builder is used, an error is reported during compilation.
    @Local localBuilderObject: MutableBuilder<[TextContent]> = mutableBuilder(this.localBuilder);
    
    @Builder
    localBuilder(p: TextContent) {
      Text(p.text)
    }
    build() {
      Column() {
        this.switchingBuilder.builder({ text: this.message })
      }
    }
  }
  ```
2. The **builder** property method of the **MutableBuilder** object can only be used inside custom components; using it outside custom components will cause the program to crash at runtime.
  ```
  class TextContent {
    text: string = '';
  }
  
  @Builder
  function globalBuilder(p: TextContent) {
    Text(p.text)
  }
  
  // Incorrect usage. The builder property method of the MutableBuilder object is used outside the custom component. As a result, the system crashes at runtime.
  let outSideBuilder: MutableBuilder<[TextContent]> = mutableBuilder(globalBuilder);
  outSideBuilder.builder({ text: 'message' });
  
  @ComponentV2
  struct MyApp {
    @Local message: string = 'init';
    @Local switchingBuilder: MutableBuilder<[TextContent]> = mutableBuilder(globalBuilder);
    build() {
      Column() {
        // Correct usage. The builder property method of the MutableBuilder object is used in the custom component.
        this.switchingBuilder.builder({ text: this.message })
      }
    }
  }
  ```
3. You are not advised to use **mutableBuilder** together with **wrapBuilder** because the object type created by **mutableBuilder** is **MutableBuilder**, which may cause unexpected updates.
  The following usage is not recommended:
  ```
  // Use the mutableBuilder(builderName) method when instantiating the MutableBuilder object.
  @State switchingBuilder: MutableBuilder<[MutableBinding]> = mutableBuilder(textBuilder);
  // Do not assign undefined or null to variables of the MutableBuilder type. Otherwise, the system crashes.
  @State switchingBuilder: MutableBuilder<[MutableBinding]> | undefined | null = null;
  Button(`MutableBuilder`).onClick(() => {
    // Do not assign the object created by wrapBuilder to the object of the MutableBuilder type. After the value is assigned, textBuilder is dynamically switched to buttonBuilder.
    this.switchingBuilder = wrapBuilder(buttonBuilder);
  })
  ```
  The recommended usage is as follows:
  ```
  // Use the mutableBuilder(builderName) method when instantiating the MutableBuilder object.
  @State switchingBuilder: MutableBuilder<[MutableBinding]> = mutableBuilder(textBuilder);
  
  Button(`MutableBuilder`).onClick(() => {
     // The assignment dynamically switches textBuilder to buttonBuilder.
    this.switchingBuilder = mutableBuilder(buttonBuilder); // Recommended usage.
  })
  ```

#### Dynamically Changing the Global @Builder Instance

Use the **textBuilder** method decorated with the @Builder decorator as the parameter of **mutableBuilder**, and assign the return value of **mutableBuilder** to the **switchingBuilder** variable. In the **Button** click event, use the **buttonBuilder** method decorated with the @Builder as the parameter of **mutableBuilder**, and assign the return value of **mutableBuilder** to the **switchingBuilder** variable again. In this way, **textBuilder** can be updated to **buttonBuilder**, solving the problem that **wrapBuilder** does not support secondary assignment.

```
class TextContent {
  public text: string = '';
}

@Builder
function textBuilder(p: TextContent) {
  Text(p.text).margin(20)
}

@Builder
function buttonBuilder(p: TextContent) {
  Button(p.text).margin(20)
}

let counter: number = 1;
@Entry
@ComponentV2
struct MyApp {
  @Local message: string = 'init';
  @Local switchingBuilder: MutableBuilder<[TextContent]> = mutableBuilder(textBuilder);
  build() {
    Column() {
      this.switchingBuilder.builder({ text: this.message })
      Button('Click to change')
      .onClick(() => {
        counter++; // Modify counter each time the button is clicked to dynamically change the global @Builder.
        if(counter % 2 === 0) {
          this.message += 'B';
          this.switchingBuilder = mutableBuilder(buttonBuilder); // textBuilder--->buttonBuilder
        } else {
          this.message += 'T';
          this.switchingBuilder = mutableBuilder(textBuilder); // buttonBuilder--->textBuilder
        }
      })
    }.position({x: 120, y: 60})
  }
}
```

Click the button to dynamically change **textBuilder** to **buttonBuilder**, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/W9MG7DDrR7inssV05PWfFA/en-us_image_0000002800108754.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1E9BAD64DB11C017DE8F69788DB43C714CBDED01A6F806CF4FA5D54ABAE0300)

#### Using mutableBuilder to Display Pop-up Menus

Since **MutableBuilder** inherits from **WrappedBuilder**, the @Builder corresponding to **mutableBuilder** has the same capabilities as **WrappedBuilder**. As shown in the following example, the @Builder method corresponding to **mutableBuilder** can be used as an input parameter for **bindMenu**, supporting the display of a pop-up menu when clicked.

```
@Builder
function overBuilder() {
  Row() {
    Text('Global Builder')
      .fontSize(30)
      .fontWeight(FontWeight.Bold)
  }
}

@Entry
@Component
struct Index {
  @State arr: number[] = [1,2,3,4,5];

  mutableBuilderMenu: MutableBuilder<[]> = mutableBuilder<[]>(overBuilder);
  build() {
    Column() {
      List({ space: 10 }) {
        ForEach(this.arr, (item: number) => {
          ListItem() {
            Text(`${item}`)
            .width('100%')
              .height(100)
              .fontSize(16)
              .textAlign(TextAlign.Center)
              .borderRadius(10)
              .backgroundColor(0xFFFFFF)
          }
          // Display a popup menu using mutableBuilder.
          .bindMenu(this.mutableBuilderMenu.builder)
        }, (item: number) => JSON.stringify(item))
      }
    }
  }
}
```

#### Observing @Builder Changes in mutableBuilder

In the @Builder function corresponding to **mutableBuilder**, [MutableBinding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-statemanagement#mutablebindingt20) can be used to encapsulate state variables to observe changes in them. At the same time, changes to the @Builder in **mutableBuilder** can be listened to via [@Monitor](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-monitor) or [addMonitor](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-addmonitor-clearmonitor).

```
import { UIUtils, MutableBinding } from '@kit.ArkUI';

@Builder
function textBuilder(p: MutableBinding<string>) {
  Text(p.value)
    .margin(20)
    .onClick(() => {
      p.value += 't';
    })
}

@Builder
function buttonBuilder(p: MutableBinding<string>) {
  Button(p.value)
    .margin(20)
    .onClick(() => {
      p.value += 'b';
    })
}

let counter: number = 1;

@Entry
@ComponentV2
struct MyApp {
  @Local message: string = 'init';
  @Local switchingBuilder: MutableBuilder<[MutableBinding<string>]> = mutableBuilder(textBuilder);

  @Monitor('switchingBuilder') variableChange(m: IMonitor): void {
    console.info(`Builder changed. is buttonBuilder: ${m.value<MutableBuilder<[MutableBinding<string>]>>()?.now.builder === buttonBuilder}`);
  }

  build() {
    Column() {
      this.switchingBuilder.builder(UIUtils.makeBinding(()=> this.message, txt => this.message = txt))
      Button('Click to change')
        .onClick(() => {
          counter++;
          if(counter % 2 === 0) {
            this.message += 'B';
            this.switchingBuilder = mutableBuilder(buttonBuilder); // textBuilder--->buttonBuilder, @Monitor will trigger the callback.
          } else {
            this.message += 'T';
            this.switchingBuilder = mutableBuilder(textBuilder); // buttonBuilder--->textBuilder, @Monitor will trigger the callback.
          }
        })
    }.position({x: 120, y: 60})
  }
}
```

Click **Click to change** to dynamically switch **textBuilder** to **buttonBuilder**. **this.message** will be automatically added with **B**, and the **initB** button will be displayed on the page. Click **initB**. **p.value** in **buttonBuilder** is automatically added with **b**, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/j9GVXq3OROyFsFAeqFIpbw/en-us_image_0000002828548649.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE0C4271C236B80ECCA695BFA35A2AB1F02021D41B6317CDF98C4C3CA0146A6E)

When the Click to change button is tapped to dynamically switch textBuilder to buttonBuilder, @Monitor detects the change of the global @Builder and prints the log Builder changed. is buttonBuilder: true.
