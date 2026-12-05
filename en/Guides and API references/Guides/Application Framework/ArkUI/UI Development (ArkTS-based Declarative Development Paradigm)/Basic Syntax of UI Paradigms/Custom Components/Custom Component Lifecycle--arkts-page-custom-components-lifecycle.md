---
title: "Custom Component Lifecycle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-page-custom-components-lifecycle
fileName: arkts-page-custom-components-lifecycle
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Basic Syntax of UI Paradigms > Custom Components"
updated: "2026-12-02 11:51:30"
---
# Custom Component Lifecycle

The following lifecycle callbacks are provided for the lifecycle of a custom component, which is one decorated with [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component) or [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2):

- [aboutToAppear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#abouttoappear): Invoked when the custom component is about to appear. Specifically, it is invoked after a new instance of the custom component is created and before its **build** function is executed.
- [onDidBuild](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#ondidbuild12): Invoked after the build function triggered by the first rendering of the component is executed. This API is not invoked when the component is re-rendered. You can use this callback for actions that do not directly affect the UI, such as tracking data reporting.
- [aboutToDisappear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#abouttodisappear): Invoked when the custom component is about to be destroyed. Do not change state variables in the **aboutToDisappear** function. Modifying the [@Link variable](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-link) may lead to unstable application behavior.

For details about the page lifecycle and related content, see [Page Routing](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-routing#lifecycle).

The preceding figure shows the lifecycle of a custom component.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/xrG2QXWjTbqKCtNIQhO68g/en-us_image_0000002828668519.png?HW-CC-KV=V1&HW-CC-Date=20261205T130416Z&HW-CC-Expire=31536000000&HW-CC-Sign=7023151CDF83E34B263AE19CC83B9461F2DE6C3D4D05E02FD867579ADAB345C3)

Based on the preceding flowchart, this document describes the initial creation, re-rendering, and deletion of custom components.

#### Custom Component Creation and Rendering

1. Custom component creation: An instance of a custom component is created by the ArkUI framework.
2. Initialization of custom component member variables: The member variables are initialized with locally defined defaults or component constructor parameters. The initialization happens in the document order, which is the order in which the member variables are defined.
3. If you define aboutToAppear, this method is executed before the **build** function is executed.
4. On initial render, the **build** function is executed for rendering built-in components. If the child component is a custom component, the rendering creates an instance of the child component. During initial render, the framework records the mapping between state variables and components. When a state variable changes, the framework drives the related components to update.
5. If you define onDidBuild, this method is executed after the **build** function is executed.

#### Custom Component Re-rendering

Re-rending of a custom component is triggered when its state variable is changed by an event (for example, click) or by an update to the associated attribute in [LocalStorage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage) or [AppStorage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage).

1. The framework detects the change and starts re-rendering.
2. Based on the mapping between state variables and components recorded by the framework, only the components associated with the changed state variables are refreshed to implement minimum update.

#### Custom Component Deletion

For example, if the branch of the if component changes or the number of arrays in the ForEach loop rendering changes, the component is removed.

1. Before the component is deleted, the **aboutToDisappear** callback is invoked to mark the component for deletion. The node deletion mechanism of ArkUI is as follows: The backend node is directly removed from the component tree, the backend node is destroyed, and the frontend node is de-referenced. When the frontend node has no reference, the Ark VM garbage collection is performed.
2. The custom component and its variables will be deleted. If the component has synchronized variables (such as [@Link](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-link), [@Prop](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-prop), [@StorageLink](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage#storagelink)), they will be deregistered from the [state data source](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-glossary#state-data-source).

You are not advised to use async await in aboutToDisappear. If asynchronous operations (such as Promise or callback methods) are used in this lifecycle, the custom component will be retained in the Promise closure until the callback method is executed. This will prevent the custom component from being garbage collected.

#### Nested Custom Components

The following example details the call sequence of the custom component lifecycle when custom components are nested:

```
import { hilog } from '@kit.PerformanceAnalysisKit';

@Entry
@Component
struct Parent {
  @State showChild: boolean = true;
  @State btnColor: string = '#FF007DFF';

  // Called when Parent is about to appear.
  aboutToAppear() {
    hilog.info(0x0000, 'testTag', 'Parent aboutToAppear');
  }

  // Called after the build function triggered by Parent's first render completes.
  onDidBuild() {
    hilog.info(0x0000, 'testTag', 'Parent onDidBuild');
  }

  // Called before Parent is destroyed.
  aboutToDisappear() {
    hilog.info(0x0000, 'testTag', 'Parent aboutToDisappear');
  }

  build() {
    Column() {
      // When this.showChild is true, create the Child component and invoke Child aboutToAppear and Child onDidBuild.
      if (this.showChild) {
        Child()
      }
      Button(this.showChild ? 'delete Child' : 'add Child')
        .width(300)
        .margin(20)
        .backgroundColor(this.btnColor)
        .onClick(() => {
          // When this.showChild is false, delete the Child child component and invoke Child aboutToDisappear.
          // When this.showChild is true, add the Child component and invoke Child aboutToAppear and Child onDidBuild.
          this.showChild = !this.showChild;
        })
    }
    .width('100%')
  }
}

@Component
struct Child {
  @State title: string = 'Hello World';

  // Called before Child is destroyed.
  aboutToDisappear() {
    hilog.info(0x0000, 'testTag', 'Child aboutToDisappear');
  }

  // Called after the build function triggered by Child's first render completes.
  onDidBuild() {
    hilog.info(0x0000, 'testTag', 'Child onDidBuild');
  }

  // Called when Child is about to appear.
  aboutToAppear() {
    hilog.info(0x0000, 'testTag', 'Child aboutToAppear');
  }

  build() {
    Text(this.title)
      .fontSize(50)
      .margin(20)
      .onClick(() => {
        this.title = 'Hello ArkUI';
      })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/KI-0yCfSROev10Dswvl2_A/en-us_image_0000002800268638.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130416Z&HW-CC-Expire=31536000000&HW-CC-Sign=FFE7E8FFCFC19FC91BCD63B4F0A530AEB594138BBBDD136C73E07E8810CB7446)

In the preceding example, the Index page contains two custom components: Parent and Child. The Parent and Child components declare their own lifecycle functions (aboutToAppear, onDidBuild, and aboutToDisappear).

- The initialization process of cold start is as follows: Parent aboutToAppear --> Parent build --> Parent onDidBuild --> Child aboutToAppear --> Child build --> Child onDidBuild. This demonstrates the lazy expansion feature of custom components. That is, the aboutToAppear function of the Child component is executed only after the onDidBuild function of the Parent component is executed. The log output is as follows:

```
Parent aboutToAppear
Parent onDidBuild
Child aboutToAppear
Child onDidBuild
```

- Click the button to change showChild to false, delete the Child component, and execute the aboutToDisappear method of the Child component.
- If you exit the application, the following lifecycle functions are triggered: Parent aboutToDisappear --> Child aboutToDisappear. This demonstrates that custom components are deleted from the parent to the child. The log output is as follows:

```
Parent aboutToDisappear
Child aboutToDisappear
```

- Minimize the application or switch to another application. The Index page is not destroyed, so the aboutToDisappear function of the component is not executed.
- If the default value of showChild is false, the initialization process of cold start is as follows: Parent aboutToAppear --> Parent build --> Parent onDidBuild. The log output is as follows:

```
Parent aboutToAppear
Parent onDidBuild
```

- If the default value of showChild is false, the application exits directly. In this case, only the Parent aboutToDisappear method is executed.
- If the default value of showChild is false, click the button to change the value of showChild to true and add the child component. The adding process is as follows: Child aboutToAppear --> Child build --> Child onDidBuild. The log output is as follows:

```
Child aboutToAppear
Child onDidBuild
```

When **showChild** is set to the default value **true**, the lifecycle of this example is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/kTumsI3tRbij0B37yYWJug/en-us_image_0000002800108700.png?HW-CC-KV=V1&HW-CC-Date=20261205T130416Z&HW-CC-Expire=31536000000&HW-CC-Sign=B36A449839048EBB3E210820D8131D08D9698C18DCD9DCA82F768BAC5A31A96C)
