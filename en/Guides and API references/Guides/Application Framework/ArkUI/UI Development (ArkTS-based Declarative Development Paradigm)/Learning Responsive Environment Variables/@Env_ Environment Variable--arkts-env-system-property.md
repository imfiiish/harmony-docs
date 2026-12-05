---
title: "@Env: Environment Variable"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-env-system-property
fileName: arkts-env-system-property
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Learning Responsive Environment Variables"
updated: "2026-12-02 11:50:10"
---
# @Env: Environment Variable

In multi-device development scenarios, you can use the [@Env](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-env-system-property) decorator to listen for changes in system environment variables and determine the corresponding scenario based on these variables, thereby reducing adaptation logic and repetitive development across different devices.

Since API version 22, @Env can be used in [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component) and [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2).

This decorator can be used in atomic services since API version 22.

#### Overview

@Env is a decorator for environment variables in the reactive system. It provides the following functionalities:

Reads the corresponding environment variable information based on the input parameter. For details, see [Supported Parameters](#supported-parameters). The following environment variables are currently supported:

- SystemProperties.BREAK_POINT: obtains the breakpoint value corresponding to different width and height thresholds of a window.
- SystemProperties.WINDOW_SIZE23+: obtains the size of a window, in vp.
- SystemProperties.WINDOW_SIZE_PX23+: obtains the size of a window, in px.
- SystemProperties.WINDOW_AVOID_AREA23+: obtains the avoid area of a window, in vp.
- SystemProperties.WINDOW_AVOID_AREA_PX23+: obtains the avoid area of a window, in px.
- ReadonlyEnvKey.WINDOW_DISPLAY_ID: used to obtain the ID of the screen where the window is located. This parameter is supported since API version 26.0.0.
- ReadonlyEnvKey.WINDOW_SYSTEM_DENSITY: used to obtain the system display size scaling factor of the screen where the window is located. This parameter is supported since API version 26.0.0.
- ReadonlyEnvKey.WINDOW_IS_FOCUSED: used to obtain whether the window where the current custom component is located is focused. This parameter is supported since API version 26.0.0.
- ReadonlyEnvKey.WINDOW_IS_HIGHLIGHTED: used to obtain whether the window where the current custom component is located is highlighted. This parameter is supported since API version 26.0.0.
- WritableEnvKey.FONT_SCALE: used to provide a local font scale for descendant components. This parameter is supported since API version 26.0.0.
- WritableEnvKey.DIRECTION: used to provide the layout direction for descendant components. This parameter is supported since API version 26.0.0.
- When a system environment variable changes, the @Env-decorated variable is notified to update, and the component associated with @Env is triggered to refresh, thereby implementing synchronous update of the UI content. When the @Env parameters are WritableEnvKey.FONT_SCALE and WritableEnvKey.DIRECTION, the parent component can pass values to @Env in child components via the .env method in WithEnv.
- Variables decorated by @Env cannot be initialized by developers.
  - When the type decorated by @Env is a complex type, @Env returns an instance of an observable environment variable class (decorated by @ObservedV2, with its properties decorated by @Trace). To listen for changes in environment variables, you can use addMonitor. For a specific example, see Using @Env in @ComponentV2.
  - When the type decorated by @Env is a simple type, you can use @Watch in @Component and @Monitor in @ComponentV2 to listen for changes. For a specific example, see @Watch and @Monitor Listening to @Env-Decorated Variables.

#### Supported Parameters

For the parameters supported by @Env, see [SystemProperties Enum Type Description](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-env-system-property#systemproperties) | [SystemEnvKey<T> Type Description](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-env-system-property#systemenvkeyt).

#### @Env and Environment Capability Comparison

@Env and [Environment](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-environment) are related to system environment variables, but their capabilities are different. For details, see the following table.

| Capability | @Env | Environment |
| --- | --- | --- |
| Supported since | API version 22 | API version 7 |
| Supported parameters | [Enum values of SystemProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-env-system-property#systemproperties). Since API version 26.0.0, [SystemProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-env-system-property#systemproperties)\|[SystemEnvKey<T> type description](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-env-system-property#systemenvkeyt) is supported. | Supports parameters such as languageCode. For details, see [Environment Built-in Parameters](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-environment#environment-built-in-parameters). |
| Usage | @Env is a decorator that can be declared in @Component or @ComponentV2 to obtain the environment variable information of the corresponding parameter. After API version 26.0.0, you can set the system environment variable of the SystemEnvKey<T> type parameter via the env API of WithEnv. | Obtains the environment variable of the current app through APIs such as [envProp](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management#envprop10) and stores it in [AppStorage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage). You can access the value of the system environment variable through the AppStorage API. For a specific example, see [Accessing Environment Parameters from UI](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-environment#accessing-environment-parameters-from-the-ui). |
| Responsive capability supported | Yes. When the system environment variable changes, the environment variable decorated by @Env is notified of the change and the component associated with @Env is notified to refresh. | No. When the system environment variable changes, **Environment** is not notified of the change. |

#### Constraints

- @Env can be used only in @Component and @ComponentV2. Otherwise, a compile-time error is reported. If you bypass the compilation check, a runtime error is thrown.
  ```
  import { uiObserver } from '@kit.ArkUI';
  
  class Info {
    @Env(SystemProperties.BREAK_POINT) breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo; // Incorrect usage. Compile-time error occurs.
  }
  
  @Entry
  @Component
  struct Index {
    @Env(SystemProperties.BREAK_POINT) breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo; // Correct usage.
  
    build() {
    }
  }
  ```
- The variable decorated by @Env is read-only and cannot be initialized or assigned a value. Otherwise, a compile-time error is reported. If you bypass the compilation check, a runtime error is thrown.
  ```
  import { uiObserver } from '@kit.ArkUI';
  
  @Entry
  @Component
  struct Index {
    @Env(SystemProperties.BREAK_POINT) breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo =
      new uiObserver.WindowSizeLayoutBreakpointInfo(); // Incorrect usage. Compile-time error occurs.
  
    build() {
      Column() {
        Text(`breakpoint height ${this.breakpoint.heightBreakpoint}`).fontSize(20)
        Text(`breakpoint width ${this.breakpoint.widthBreakpoint}`).fontSize(20)
        Button('change breakpoint').onClick(() => {
          this.breakpoint = new uiObserver.WindowSizeLayoutBreakpointInfo(); // Incorrect usage. Compile-time error occurs.
        })
      }
    }
  }
  ```
- @Env supports the enum values of [SystemProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-env-system-property#systemproperties). If an unsupported parameter is used, a compile-time error is reported.
  ```
  import { uiObserver } from '@kit.ArkUI';
  
  @Entry
  @Component
  struct Index {
    @Env(SystemProperties.BREAK_POINT) breakpoint1: uiObserver.WindowSizeLayoutBreakpointInfo; // Correct usage.
    @Env('unsupported_key') breakpoint2: uiObserver.WindowSizeLayoutBreakpointInfo; // Incorrect usage. @Env is an invalid input parameter, and a compile-time error is reported.
  
    build() {
      Text(`breakpoint2 width: ${this.breakpoint2.widthBreakpoint} height: ${this.breakpoint2.heightBreakpoint}`)
    }
  }
  ```
- When @Env uses different key values, the decorated variable types must correspond to each other. Otherwise, a compile-time error is reported.
  - When @Env uses SystemProperties.BREAK_POINT, the decorated variable type must be uiObserver.WindowSizeLayoutBreakpointInfo.
  - When @Env uses SystemProperties.WINDOW_SIZE, the decorated variable type must be window.SizeInVP.
  - When @Env uses SystemProperties.WINDOW_SIZE_PX, the decorated variable type must be window.Size.
  - When @Env uses SystemProperties.WINDOW_AVOID_AREA, the decorated variable type must be window.UIEnvWindowAvoidAreaInfoVP.
  - When @Env uses SystemProperties.WINDOW_AVOID_AREA_PX, the decorated variable type must be window.UIEnvWindowAvoidAreaInfoPX.
  - When @Env uses ReadonlyEnvKey.WINDOW_DISPLAY_ID, the decorated variable type must be number.
  - When @Env uses ReadonlyEnvKey.WINDOW_SYSTEM_DENSITY, the decorated variable type must be number.
  - When @Env uses ReadonlyEnvKey.WINDOW_IS_FOCUSED, the decorated variable type must be boolean.
  - When @Env uses ReadonlyEnvKey.WINDOW_IS_HIGHLIGHTED, the decorated variable type must be boolean.
  - When @Env uses WritableEnvKey.FONT_SCALE, the decorated variable type must be number.
  - When @Env uses WritableEnvKey.DIRECTION, the decorated variable type must be Direction.
  ```
  import { uiObserver } from '@kit.ArkUI';
  
  @Entry
  @Component
  struct Index {
    @Env(SystemProperties.BREAK_POINT) breakpoint1: uiObserver.WindowSizeLayoutBreakpointInfo; // Correct usage.
    @Env(SystemProperties.BREAK_POINT) breakpoint2: string; // Incorrect usage. When @Env uses SystemProperties.BREAK_POINT, only the WindowSizeLayoutBreakpointInfo type can be decorated.
  
    build() {
    }
  }
  ```
- @Env can only be used alone and cannot be combined with other V1 or V2 state variable decorators or @Require. Otherwise, a compile-time error is reported. Starting from API version 26.0.0, in @Component, you can use [@Watch](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-watch) to listen for changes in @Env-decorated variables. For a specific example, see [@Watch and @Monitor Listening to @Env-Decorated Variables](#watch-and-monitor-listening-to-env-decorated-variables).
  ```
  @Env(SystemProperties.BREAK_POINT) breakpoint1: uiObserver.WindowSizeLayoutBreakpointInfo; // Correct usage.
  @State @Env(SystemProperties.BREAK_POINT) breakpoint2: uiObserver.WindowSizeLayoutBreakpointInfo; // Incorrect usage. A compile-time error is reported.
  @Require @Env(SystemProperties.BREAK_POINT) breakpoint3: uiObserver.WindowSizeLayoutBreakpointInfo; // Incorrect usage. A compile-time error is reported.
  @Local @Env(SystemProperties.BREAK_POINT) breakpoint4: uiObserver.WindowSizeLayoutBreakpointInfo; // Incorrect usage. A compile-time error is reported.
  ```
- The rules for passing the @Env decorated variables between @Component and @ComponentV2 are as follows:
  - The @Env decorated variables can only be used to initialize the @Param decorated variable in @ComponentV2. Otherwise, a compile-time error is reported.
  - The @Env decorated variables can only be used to initialize common variables in @Component. Otherwise, a compile-time error is reported. Note that switching the window through BuilderNode will cause @Env to update the environment variable instance based on the new window. In the window switching scenario, you are not advised to use the @Env variable to initialize the common variables of the child component. Otherwise, @Env cannot notify the common variables to trigger the associated UI component refresh. For details, see Switching Windows Through BuilderNode.
  ```
  import { uiObserver } from '@kit.ArkUI';
  
  @Entry
  @Component
  struct Index {
    @Env(SystemProperties.BREAK_POINT) breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo; // Correct usage.
  
    build() {
      Column() {
        CompV2({ breakpoint: this.breakpoint }) // Correct usage.
        Comp({ breakpoint: this.breakpoint }) // Correct usage.
  
        CompV2Invalid({ breakpoint: this.breakpoint }) // Incorrect usage. The variable decorated by @Env can only initialize the @Param variables of V2.
        CompInvalid({ breakpoint: this.breakpoint }) // Incorrect usage. The variable decorated by @Env can only initialize common variables of V1.
      }
    }
  }
  
  @ComponentV2
  struct CompV2 {
    @Require @Param breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo; // Correct usage.
  
    build() {
    }
  }
  
  @ComponentV2
  struct CompV2Invalid {
    @Require breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo; // Incorrect usage.
  
    build() {
    }
  }
  
  @Component
  struct Comp {
    @Require breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo; // Correct usage.
  
    build() {
    }
  }
  
  @Component
  struct CompInvalid {
    @ObjectLink breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo; // Incorrect usage.
  
    build() {
    }
  }
  ```

#### @Env Initialization Process

@Env variables cannot be initialized by developers. Their values are automatically provided by the framework based on the environment variables of the current window. When the @Env variables are read for the first time, initialization is triggered. The initialization of @Env variables complies with the following process:

1. Search for an existing instance in the parent component.
  - Recursively search for the parent component.
  - If the @Env variable with the same key has been initialized by a parent component in the same window, reuse the instance.
  - If no instance is found, continue to search for the parent component until the parent component is empty. Note that the process of searching for the parent component will be interrupted by BuilderNode.
2. Search for the @Env instance of the current window.
  - If the corresponding instance is not found in the parent component, check whether the current window has an @Env variable instance with the same key.
  - If yes, reuse the @Env instance in the window.
3. Create an environment variable instance for the first request.
  - If no instance is obtained in the preceding two steps, the environment variable is read for the first time in the current window.
  - The framework creates a new observable environment variable instance, binds it to the current window, and completes initialization.

The following figure shows the flowchart.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/r2vHsP-WRxm_iCVfb-r_ug/en-us_image_0000002828548845.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=89E37EC4E4354425703508F59962565C6CA2BB6991AC5599C28B8FE02BA3E9D1)

Based on the preceding process, the following example uses **SystemProperties.BREAK_POINT** as an example to describe the use of @Env. The following figure shows the initialization of each component.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/3L3HFCxcSwKWSNykJG898A/en-us_image_0000002828668769.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=3CC492D9D99FBC899F0EF260784E355A03D31B00F9E4B9FE785E1C76E54DD55C)

1. Child1 initializes @Env(SystemProperties.BREAK_POINT).
  - Recursively search until the parent component is empty. Search for the parent component Index upwards. There is no SystemProperties.BREAK_POINT instance corresponding to @Env.
  - Search for the current window. No SystemProperties.BREAK_POINT instance corresponding to @Env is found.
  - Create an observable environment variable instance corresponding to SystemProperties.BREAK_POINT and bind it to the current window.
2. Initialize @Env(SystemProperties.BREAK_POINT) for GrandChild1.
  - Recursively search for the parent component until it is empty. Search for the parent component Child1 upwards. The Child1 has a SystemProperties.BREAK_POINT instance corresponding to @Env.
  - Reuse the SystemProperties.BREAK_POINT instance corresponding to @Env in Child1.
3. Initialize @Env(SystemProperties.BREAK_POINT) for GrandChild2.
  - Recursively search for the parent component until it is empty. Search for the parent component Child2 and ancestor node Index upwards. Neither of them has a SystemProperties.BREAK_POINT instance corresponding to @Env.
  - Search for the current window. There is a SystemProperties.BREAK_POINT instance corresponding to @Env.
  - Reuse the environment variable instance corresponding to SystemProperties.BREAK_POINT in the window.

```
import { uiObserver } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  build() {
    Column() {
      Text(`Index`)
      Child1()
      Child2()
    }
    .height('100%')
    .width('100%')
  }
}

@Component
struct Child1 {
  // Read system environment variables via @Env.
  @Env(SystemProperties.BREAK_POINT) breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo;

  build() {
    Column() {
      Text(`Child1 breakpoint width: ${this.breakpoint.widthBreakpoint}`).fontSize(20)
      Text(`Child1 breakpoint height: ${this.breakpoint.heightBreakpoint}`).fontSize(20)
      GrandChild1()
    }
  }
}

@Component
struct Child2 {
  build() {
    Column() {
      GrandChild2()
    }
  }
}

@Component
struct GrandChild1 {
  @Env(SystemProperties.BREAK_POINT) breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo;

  build() {
    Column() {
      Text(`GrandChild1 breakpoint width: ${this.breakpoint.widthBreakpoint}`).fontSize(20)
      Text(`GrandChild1 breakpoint height: ${this.breakpoint.heightBreakpoint}`).fontSize(20)
    }
  }
}

@Component
struct GrandChild2 {
  @Env(SystemProperties.BREAK_POINT) breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo;

  build() {
    Column() {
      Text(`GrandChild2 breakpoint width: ${this.breakpoint.widthBreakpoint}`).fontSize(20)
      Text(`GrandChild2 breakpoint height: ${this.breakpoint.heightBreakpoint}`).fontSize(20)
    }
  }
}
```

#### When to Use

#### Using @Env in @ComponentV2

In the following example:

- Declare @Env in @ComponentV2 to obtain the layout breakpoint of the window where the current @ComponentV2 component is created, and use addMonitor to listen for the changes of the this.breakpoint attribute.
- Pass the @Env decorated variables to the @Param decorated variables in CompV2 and the common variables in Comp.
- Click Button('Landscape') and Button('Portrait') to switch between landscape and portrait modes. The Index, CompV2, and Comp associated components are refreshed, and the listener for orientationChange is triggered.

```
import { uiObserver, UIUtils, window } from '@kit.ArkUI';
import { common } from '@kit.AbilityKit';

@Entry
@ComponentV2
struct Index {
  @Env(SystemProperties.BREAK_POINT) breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo;

  private changeOrientation(isLandscape: boolean) {
    const context = this.getUIContext()?.getHostContext() as common.UIAbilityContext;
    window.getLastWindow(context).then((lastWindow) => {
      lastWindow.setPreferredOrientation(isLandscape ? window.Orientation.LANDSCAPE : window.Orientation.PORTRAIT);
    });
  }

  orientationChange(mon: IMonitor) {
    mon.dirty.forEach((path: string) => {
      console.info(`${path} changes from ${mon.value(path)?.before} to ${mon.value(path)?.now}`);
    })
  }

  aboutToAppear(): void {
    // The object returned by @Env is actually an @ObservedV2 decorated object (whose properties are decorated by @Trace). Therefore, changes to its properties can be monitored through addMonitor.
    UIUtils.addMonitor(this.breakpoint, ['widthBreakpoint', 'heightBreakpoint'], this.orientationChange);
  }

  build() {
    Column() {
      Text(`Index breakpoint width: ${this.breakpoint.widthBreakpoint}`).fontSize(20)
      Text(`Index breakpoint height: ${this.breakpoint.heightBreakpoint}`).fontSize(20)

      Button('Landscape').onClick(() => {
        this.changeOrientation(true);
      })

      Button('Portrait').onClick(() => {
        this.changeOrientation(false);
      })

      CompV2({ breakpoint: this.breakpoint })
      Comp({ breakpoint: this.breakpoint })
    }
  }
}

@ComponentV2
struct CompV2 {
  @Require @Param breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo;

  build() {
    Column() {
      Text(`CompV2 breakpoint width: ${this.breakpoint.widthBreakpoint}`).fontSize(20)
      Text(`CompV2 breakpoint height: ${this.breakpoint.heightBreakpoint}`).fontSize(20)
    }
  }
}

@Component
struct Comp {
  @Require breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo;

  build() {
    Column() {
      Text(`Comp breakpoint width: ${this.breakpoint.widthBreakpoint}`).fontSize(20)
      Text(`Comp breakpoint height: ${this.breakpoint.heightBreakpoint}`).fontSize(20)
    }
  }
}
```

#### Using @Env in @Component

The usage of @Env in @Component is similar to that in @ComponentV2. The following is an example:

```
import { uiObserver, UIUtils, window } from '@kit.ArkUI';
import { common } from '@kit.AbilityKit';

@Entry
@Component
struct Index {
  @Env(SystemProperties.BREAK_POINT) breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo;

  private changeOrientation(isLandscape: boolean) {
    const context = this.getUIContext()?.getHostContext() as common.UIAbilityContext;
    window.getLastWindow(context).then((lastWindow) => {
      lastWindow.setPreferredOrientation(isLandscape ? window.Orientation.LANDSCAPE : window.Orientation.PORTRAIT);
    });
  }

  orientationChange(mon: IMonitor) {
    mon.dirty.forEach((path: string) => {
      console.info(`${path} changes from ${mon.value(path)?.before} to ${mon.value(path)?.now}`);
    })
  }

  aboutToAppear(): void {
    // The object returned by @Env is actually an @ObservedV2 decorated object (whose properties are decorated by @Trace). Therefore, the change of its properties can be listened through addMonitor.
    UIUtils.addMonitor(this.breakpoint, ['widthBreakpoint', 'heightBreakpoint'], this.orientationChange);
  }

  build() {
    Column() {
      Text(`Index breakpoint width: ${this.breakpoint.widthBreakpoint}`).fontSize(20)
      Text(`Index breakpoint height: ${this.breakpoint.heightBreakpoint}`).fontSize(20)

      Button('Landscape').onClick(() => {
        this.changeOrientation(true);
      })

      Button('Portrait').onClick(() => {
        this.changeOrientation(false);
      })

      CompV2({ breakpoint: this.breakpoint })
      Comp({ breakpoint: this.breakpoint })
    }
  }
}

@ComponentV2
struct CompV2 {
  @Require @Param breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo;

  build() {
    Column() {
      Text(`CompV2 breakpoint width: ${this.breakpoint.widthBreakpoint}`).fontSize(20)
      Text(`CompV2 breakpoint height: ${this.breakpoint.heightBreakpoint}`).fontSize(20)
    }
  }
}

@Component
struct Comp {
  @Require breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo;

  build() {
    Column() {
      Text(`Comp breakpoint width: ${this.breakpoint.widthBreakpoint}`).fontSize(20)
      Text(`Comp breakpoint height: ${this.breakpoint.heightBreakpoint}`).fontSize(20)
    }
  }
}
```

#### Switching Windows Through BuilderNode

@Env is used to display the environment variable information of the [window](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window) where @Component or @ComponentV2 is located. When you switch the window instance of @Component or @ComponentV2 via BuilderNode, @Env re-acquires the corresponding environment variable information based on the new window and triggers the associated UI component to refresh. The following uses SystemProperties.BREAK_POINT as an example.

In the following example:

1. Click Button('add node to tree') to create a BuilderNode and mount it to NodeContainer.
2. Click Button('remove node from tree') to remove the BuilderNode from NodeContainer.
3. Click Button(create sub window) to create a subwindow and display the SubWindow window.
4. Click Button('add node to tree') in SubWindow to mount the BuilderNode to the NodeContainer in the SubWindow.
  - When ComponentUnderBuilderNode is mounted to a new window, @Env is triggered to obtain new environment variables.
  - After @Env obtains new environment variables, the associated component is refreshed. @Env(SystemProperties.BREAK_POINT) breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo in ComponentUnderBuilderNode notifies @Param breakpoint in CompV2 of the refresh, but does not notify the common variable breakpoint in Comp of the refresh. Therefore, in the scenario where @Env re-obtains environment variables after the window is switched, you are advised not to pass @Env to the common variable to avoid the problem that the common variable cannot be notified of UI refresh.

The following example includes the process of creating a subwindow. For details, see [Subwindow Development Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/subwindow-guide).

```
// EntryAbility.ets
import { UIAbility } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { window } from '@kit.ArkUI';

const DOMAIN = 0x0000;

export default class EntryAbility extends UIAbility {
  onWindowStageCreate(windowStage: window.WindowStage) {
    windowStage.loadContent('pages/Index', (err) => {
      if (err.code) {
        hilog.error(DOMAIN, 'testTag', 'Failed to load the content. Cause: %{public}s', JSON.stringify(err));
        return;
      }
      hilog.info(DOMAIN, 'testTag', 'Succeeded in loading the content.');
    })

    // Pass the window stage to the Index page.
    AppStorage.setOrCreate('windowStage', windowStage);
  }
}
```

```
import { BuilderNode, FrameNode, NodeController, uiObserver, window } from '@kit.ArkUI';
import { BusinessError } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const DOMAIN = 0x0000;

let windowStage: window.WindowStage | undefined = undefined;
let subWindowClass: window.Window | undefined = undefined;
let globalBuilderNode: BuilderNode<[]> | undefined = undefined;

export class MyNodeController extends NodeController {
  private rootNode: FrameNode | null = null;
  private uiContext: UIContext | null = null;

  makeNode(uiContext: UIContext): FrameNode | null {
    this.rootNode = new FrameNode(uiContext);
    this.uiContext = uiContext;
    return this.rootNode;
  }

  addBuilderNode(): void {
    if (!globalBuilderNode && this.uiContext) {
      globalBuilderNode = new BuilderNode(this.uiContext);
      globalBuilderNode.build(wrapBuilder<[]>(buildComponent), undefined);
    }
    if (this.rootNode && globalBuilderNode) {
      this.rootNode.appendChild(globalBuilderNode.getFrameNode());
    }
  }

  removeBuilderNode(): void {
    if (this.rootNode && globalBuilderNode) {
      this.rootNode.removeChild(globalBuilderNode.getFrameNode());
    }
  }

  disposeNode(): void {
    if (this.rootNode && globalBuilderNode) {
      globalBuilderNode.dispose();
      globalBuilderNode = undefined;
    }
  }
}

@Builder
function buildComponent() {
  Column() {
    ComponentUnderBuilderNode()
  }
}

@Entry
@ComponentV2
struct Index {
  private nodeController: MyNodeController = new MyNodeController();

  private createSubWindow() {
    windowStage = AppStorage.get('windowStage');
    if (windowStage == null) {
      hilog.error(DOMAIN, 'testTag', 'Failed to create the subwindow. Cause: windowStage is null');
    } else {
      // Create a subwindow.
      windowStage.createSubWindow('mySubWindow', (err: BusinessError, data) => {
        let errCode: number = err.code;
        if (errCode) {
          hilog.error(DOMAIN, 'testTag', 'Failed to create the subwindow. Cause: ' + JSON.stringify(err));
          return;
        }
        subWindowClass = data;
        if (!subWindowClass) {
          hilog.error(DOMAIN, 'testTag', 'subWindowClass is null');
          return;
        }
        hilog.info(DOMAIN, 'testTag', 'Succeeded in creating the subwindow. Data: ' + JSON.stringify(data));
        // Set the position, size, and other properties of the subwindow.
        subWindowClass.moveWindowTo(200, 1300, (err: BusinessError) => {
          let errCode: number = err.code;
          if (errCode) {
            hilog.error(DOMAIN, 'testTag', 'Failed to move the window. Cause:' + JSON.stringify(err));
            return;
          }
          hilog.info(DOMAIN, 'testTag', 'Succeeded in moving the window.');
        });
        subWindowClass.resize(900, 1800, (err: BusinessError) => {
          let errCode: number = err.code;
          if (errCode) {
            hilog.error(DOMAIN, 'testTag', 'Failed to change the window size. Cause:' + JSON.stringify(err));
            return;
          }
          hilog.info(DOMAIN, 'testTag', 'Succeeded in changing the window size.');
        });
        // Load the corresponding target page for the child window.
        subWindowClass.setUIContent('pages/EnvBuilderNodeSubWindow', (err: BusinessError) => {
          let errCode: number = err.code;
          if (errCode) {
            hilog.error(DOMAIN, 'testTag', 'Failed to load the content. Cause:' + JSON.stringify(err));
            return;
          }
          hilog.info(DOMAIN, 'testTag', 'Succeeded in loading the content.');
          if (!subWindowClass) {
            hilog.error(DOMAIN, 'testTag', 'subWindowClass is null');
            return;
          }
          subWindowClass.showWindow((err: BusinessError) => {
            let errCode: number = err.code;
            if (errCode) {
              hilog.error(DOMAIN, 'testTag', 'Failed to show the window. Cause: ' + JSON.stringify(err));
              return;
            }
            hilog.info(DOMAIN, 'testTag', 'Succeeded in showing the window.');
          });
        });
      })
    }
  }

  private destroySubWindow() {
    if (!subWindowClass) {
      console.error('subWindowClass is null');
      return;
    }
    // Destroy the subwindow when it is no longer needed (depending on the service logic).
    subWindowClass.destroyWindow((err: BusinessError) => {
      let errCode: number = err.code;
      if (errCode) {
        console.error('Failed to destroy the window. Cause: ' + JSON.stringify(err));
        return;
      }
      console.info('Succeeded in destroying the window.');
    });
  }

  build() {
    Column({ space: 10 }) {
      Text(`Index`)
      // Step 1: Create a globalBuilderNode and mount its nodes to the placeholder node of NodeContainer.
      Button('add node to tree').width(200).onClick(() => {
        this.nodeController.addBuilderNode();
      })
      // Step 2: Remove the nodes of globalBuilderNode from the placeholder node of NodeContainer.
      Button('remove node from tree').width(200).onClick(() => {
        this.nodeController.removeBuilderNode();
      })
      // Destroy nodes of globalBuilderNode.
      Button('dispose node').width(200).onClick(() => {
        this.nodeController.disposeNode();
      })
      // Step 3: Create a subwindow.
      Button(`create sub window`).width(200).onClick(() => {
        this.createSubWindow();
      })
      // Destroy the subwindow.
      Button(`destroy sub window`).width(200).onClick(() => {
        this.destroySubWindow();
      })
      NodeContainer(this.nodeController).backgroundColor('#FFEEF0')
    }
    .width('100%')
    .height('100%')
  }
}

@Component
struct ComponentUnderBuilderNode {
  @Env(SystemProperties.BREAK_POINT) breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo;

  build() {
    Column() {
      Text(`ComponentUnderBuilderNode breakpoint width: ${this.breakpoint.widthBreakpoint}`)
      Text(`ComponentUnderBuilderNode breakpoint height: ${this.breakpoint.heightBreakpoint}`)

      CompV2({ breakpoint: this.breakpoint })
      Comp({ breakpoint: this.breakpoint })
    }
  }
}

@ComponentV2
struct CompV2 {
  @Require @Param breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo;

  build() {
    Column() {
      Text(`CompV2 breakpoint width: ${this.breakpoint.widthBreakpoint}`)
      Text(`CompV2 breakpoint height: ${this.breakpoint.heightBreakpoint}`)
    }
  }
}

@Component
struct Comp {
  @Require breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo;

  build() {
    Column() {
      Text(`Comp breakpoint width: ${this.breakpoint.widthBreakpoint}`)
      Text(`Comp breakpoint height: ${this.breakpoint.heightBreakpoint}`)
    }
  }
}
```

```
import { MyNodeController } from './EnvBuilderNode';

@Entry
@Component
struct SubWindow {
  private nodeController: MyNodeController = new MyNodeController();

  build() {
    Column({ space: 10 }) {
      Text(`SubWindow`)
      // Step 4: Mount the nodes of globalBuilderNode created in step 1 to the placeholder node under the NodeContainer of the subwindow.
      Button('add node to tree').width(200).onClick(() => {
        this.nodeController.addBuilderNode();
      })
      Button('remove node from tree').width(200).onClick(() => {
        this.nodeController.removeBuilderNode();
      })
      Button('dispose node').width(200).onClick(() => {
        this.nodeController.disposeNode();
      })
      NodeContainer(this.nodeController).backgroundColor('#FFEEF0')
    }
    .height('100%')
    .width('100%')
    .backgroundColor('#0D9FFB')
  }
}
```

The following figure shows the running effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/NixByXtySHivIFTo7__DEw/en-us_image_0000002800268890.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F00BF2AF96A8FE7FA54E49C91979470DEFF5BE83566CFB9D339366553544E04)

You can use the Lambda closure function to pass @Env in **ComponentUnderBuilderNode** downwards. In this way, @Env in **ComponentUnderBuilderNode** can collect the internal dependencies of the child component **Comp**, and trigger the refresh of the components in **Comp** when the window instance is switched.

You only need to modify how ComponentUnderBuilderNode passes parameters to Comp and how Comp obtains values. The remaining parts (EntryAbility, MyNodeController, Index, createSubWindow, destroySubWindow, SubWindow, CompV2) are exactly the same as in the previous example. A specific example is shown below.

```
// Only modify ComponentUnderBuilderNode and Comp; the rest is the same as the previous example.
@Component
struct ComponentUnderBuilderNode {
  @Env(SystemProperties.BREAK_POINT) breakpoint: uiObserver.WindowSizeLayoutBreakpointInfo;

  build() {
    Column() {
      Text(`ComponentUnderBuilderNode breakpoint width: ${this.breakpoint.widthBreakpoint}`)
      Text(`ComponentUnderBuilderNode breakpoint height: ${this.breakpoint.heightBreakpoint}`)

      CompV2({ breakpoint: this.breakpoint })
      // Use the Lambda closure function to associate @Env with the components in Comp.
      Comp({ getEnv: () => this.breakpoint })
    }
  }
}

@Component
struct Comp {
  // Use the Lambda closure function to obtain the @Env instance of the parent component.
  @Require getEnv: () => uiObserver.WindowSizeLayoutBreakpointInfo;

  build() {
    Column() {
      Text(`Comp breakpoint width: ${this.getEnv().widthBreakpoint}`)
      Text(`Comp breakpoint height: ${this.getEnv().heightBreakpoint}`)
    }
  }
}
```

The following figure shows the running effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/fL2mOjYlRiyCJW2lSJIQSw/en-us_image_0000002800108950.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=045CA05C673D73463917B3725EE361BF9B82748423ABB17710844F285F2AFA92)

#### @Watch and @Monitor Listening to @Env-Decorated Variables

Starting from API version 26.0.0, in @Component, you can use [@Watch](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-watch) to listen for changes in @Env-decorated variables. Note that the @Watch callback is triggered only when the @Env-decorated variable is assigned as a whole; changes to its internal properties do not trigger the callback.

```
import { WithEnv } from '@kit.ArkUI';
import { hilog } from '@kit.PerformanceAnalysisKit';

@Entry
@Component
struct Index {
  @State fontScaleNum: number = 1;

  build() {
    Column() {
      Button('update').onClick(() => {
        this.fontScaleNum++;
      })

      WithEnv() {
        ChildV1()
      }
      .env(WritableEnvKey.FONT_SCALE, this.fontScaleNum)
    }
    .height('100%')
    .width('100%')
  }
}

@Component
struct ChildV1 {
  @Env(WritableEnvKey.FONT_SCALE) @Watch('onEnvUpdate') fontScaleVal: number;

  onEnvUpdate(){
    hilog.info(0x0000, 'testTag',`Env value has changed Watched`);
  }

  build() {
    Column() {
      Text('FontScale val is:'  + this.fontScaleVal)
    }
    .height('100%')
    .width('100%')
  }
}
```

The following figure shows the runtime behavior.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/6Zm8EPvtSqeVjOmXikT3qw/en-us_image_0000002828548847.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=59F67146D45A0FB4D843D518A05D80A4390AF9C5B531C6D6DCFA03DEDAD06E89)

In @ComponentV2, you can use @Monitor to listen for changes in @Env-decorated variables. Note that the @Monitor callback is triggered only when the @Env-decorated variable is assigned as a whole; changes to its internal properties do not trigger the callback.

```
import { WithEnv } from '@kit.ArkUI';
import { hilog } from '@kit.PerformanceAnalysisKit';

@Entry
@ComponentV2
struct MonitorTest {
  @Local message: number = 2;

  build() {
    Row() {
      Column() {
        Button('change message').onClick(() => {
          this.message++;
        })
        WithEnv() {
          Child()
        }.env(WritableEnvKey.FONT_SCALE, this.message)
      }
      .width('100%')
    }
    .height('100%')
  }
}

@ComponentV2
struct Child {
  @Env(WritableEnvKey.FONT_SCALE) message: number;

  @Monitor('message')
  onStrChange(monitor: IMonitor) {
    monitor.dirty.forEach((path: string) => {
      hilog.info(0x0000, 'testTag',
        `${path} changed from ${monitor.value(path)?.before} to ${monitor.value(path)?.now}`);
    });
  }

  build() {
    Column() {
      Text('message' + `${this.message}`)
        .fontSize(50)
        .fontWeight(FontWeight.Bold)
    }
  }
}
```

The following figure shows the runtime behavior.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/PUiklydWSwaqRsSVHATujw/en-us_image_0000002828668771.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3B0EE0E77A865653868B6509D58E3E06FDB25F6F5FB29BE30A2A433CFE4B850)
