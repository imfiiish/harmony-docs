---
title: "Optimization for Minimizing Redundant Re-rendering"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-redundancy-refresh-guide
fileName: bpta-redundancy-refresh-guide
lang: en
section: "Best practices > Application Quality > Performance  > Performance Optimization Cases > Optimizing UI Rendering Performance"
updated: "2026-11-23 13:53:13"
---
# Optimization for Minimizing Redundant Re-rendering

#### Overview

A variable in a custom component becomes a state variable when decorated by a state decorator (such as @State and @Prop). Any change to a state variable causes re-rendering of all UI components that use the variable. Improper use of state variables can lead to performance issues such as redundant re-rendering. To address this issue, you can use [HiDumper](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hidumper), a tool that helps locate state variables and their impact on components. HiDumper provides insights into state management, including state variables of custom components, synchronization objects, and associated components. This information helps you understand the scope of state variables affecting the UI and write more efficient, high-performance application code.

The following uses an example to describe how to locate and resolve redundant re-rendering issues using HiDumper.

#### Sample Code

In the following code, custom components **ComponentA** and **SpecialImage** are created. Each component has some state variables and UI components. ComponentA has the **Move** and **Scale** buttons. When a button is tapped, the value of the state variable is changed to refresh the corresponding component.

```
// constant declaration
const animationDuration: number = 500; // Move animation duration
const opacityChangeValue: number = 0.1; // The value of each change in opacity
const opacityChangeRange: number = 1; // Range of opacity changes
const translateYChangeValue: number = 180; // The value of translateY each time it changes
const translateYChangeRange: number = 250; // The range in which translateY changes
const scaleXChangeValue: number = 0.6; // The value of scaleX for each change
const scaleXChangeRange: number = 0.8; // The value of scaleX for each change

// Style Attribute Classes
class UIStyle {
  public translateX: number = 0;
  public translateY: number = 0;
  public scaleX: number = 0.3;
  public scaleY: number = 0.3;
}

@Component
struct ComponentA {
  @Link uiStyle: UIStyle; // Properties of uiStyle used by multiple components

  build() {
    Column() {
      // Components that use state variables
      SpecialImage({ specialImageUiStyle: this.uiStyle })
      Column() {
        // Replace with the image resource file you use.
        Image($r('app.media.startIcon'))
          .height('150vp')
          .width('150vp')
          .scale({
            x: this.uiStyle.scaleX,
            y: this.uiStyle.scaleY
          })
        Text('Hello World')
          .fontWeight(FontWeight.Bold)
      }
      .translate({
        x: this.uiStyle.translateX,
        y: this.uiStyle.translateY
      })
      .width('95%')
      .height('200vp')
      .margin({
        top: '10vp',
        left: '15vp',
        right: '15vp'
      })
      .borderRadius('16vp')
      .backgroundColor(Color.White)
      // Modify the value of a state variable via a button click callback, causing the corresponding component to refresh.
      Column() {
        Button('Move')
          .width('80%')
          .onClick(() => {
            this.getUIContext().animateTo({ duration: animationDuration }, () => {
              this.uiStyle.translateY = (this.uiStyle.translateY + translateYChangeValue) % translateYChangeRange;
            })
          })
        Button('Scale')
          .width('80%')
          .onClick(() => {
            this.uiStyle.scaleX = (this.uiStyle.scaleX + scaleXChangeValue) % scaleXChangeRange;
          })
          .margin({
            top: '10vp',
            left: '15vp',
            right: '15vp'
          })
      }
      .height('35%')
      .justifyContent(FlexAlign.End)
      .width('100%')
    }
  }
}

@Component
struct SpecialImage {
  @Link specialImageUiStyle: UIStyle;
  private opacityNum: number = 0.5; // Default transparency

  private isRenderSpecialImage(): number {
    // Image transparency increases by 0.1 each time it is rendered, cycling between 0 and 1.
    this.opacityNum = (this.opacityNum + opacityChangeValue) % opacityChangeRange;
    return this.opacityNum;
  }

  build() {
    Column() {
        // Replace with the image resource file you use.
      Image($r('app.media.startIcon'))
        .size({ width: 78, height: 78 })
        .scale({
          x: this.specialImageUiStyle.scaleX,
          y: this.specialImageUiStyle.scaleY
        })
        .opacity(this.isRenderSpecialImage())
      Text("SpecialImage")
        .fontWeight(FontWeight.Bold)
    }
    .width('95%')
    .margin({
      top: '10vp',
      left: '15vp',
      right: '15vp'
    })
    .borderRadius('16vp')
    .height('200vp')
    .backgroundColor(Color.White)
  }
}

@Entry
@Component
struct DFXStateBeforeOptimization {
  @State uiStyle: UIStyle = new UIStyle();

  build() {
    Column() {
      ComponentA({
        uiStyle: this.uiStyle
      })
    }
    .width('100%')
    .height('100%')
    .backgroundColor(0xDCDCDC)
  }
}
```

Run the preceding example and tap the **Move** and **Scale** buttons respectively. You can see that the **SpecialImage** component is refreshed when you tap the buttons, as shown in the following figure.

**Figure 1**Effect when the Scale and Move buttons are tapped before code modification

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/d34k18N_RnOGeG0Icgc7yg/en-us_image_0000002823964391.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=1707536EC86BCEC1E5E52C5D91B7DD411790F0D30059576F8FEB495D930E7DF8)

When the **Move** button is tapped, check that the **SpecialImage** component rotates, causing redundancy refresh.

#### Troubleshooting

The following uses the sample code and HiDumper to describe how to locate the redundancy refresh issue.

1. Open an application on the device and go to the page where **ComponentA** is located.

2. Run the following command to obtain the window ID of the example application. The name of the running example application package is **performancelibrary**. In the command output, you can find mapping **WinId** of **performancelibrary0**, which is the window ID of the application. Alternatively, when the application is running in the foreground, the value of **Focus window** is the window ID of the application. In this example, the window ID of the application is **11**. The window ID must be specified for commands used in subsequent processes.

```
hdc shell "hidumper -s WindowManagerService -a '-a'"
```

**Figure 2**Obtaining the window ID of the application using the command line interface

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/hcRm1LWGQI-Hp3tAKRkLEg/en-us_image_0000002795564338.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=55A150EC48B44353E363C7D72DE226054D9AA3BB30E00314B6E7B0EBE877FA23)

3. Based on the window ID **11** obtained in the previous step, run the **-viewHierarchy** command with the **-r** parameter to recursively print the custom component tree of the application.

```
hdc shell "hidumper -s WindowManagerService -a '-w 11 -jsdump -viewHierarchy -r'"
```

The result of printing the custom component tree of the application is as follows:

```
-----------------ViewPUHierarchy-----------------
[-viewHierarchy, viewId=4, isRecursive=true]

|--DFXStateBeforeOptimization[4]ViewPU {isViewActive: true, isDeleting_: false}
  |--ComponentA[6]ViewPU {isViewActive: true, isDeleting_: false}
    |--SpecialImage[8]ViewPU {isViewActive: true, isDeleting_: false}
```

Find the target component **ComponentA** in the command output. The number in the brackets is the node ID of **ComponentA**: **6**.

4. Run the **-stateVariables** command with the **-viewId** parameter (the parameter value is the node ID of **ComponentA**) to obtain the state variable information of **ComponentA**.

```
hdc shell "hidumper -s WindowManagerService -a '-w 11 -jsdump -stateVariables -viewId=6'"
```

The state variables of **ComponentA** are as follows:

```
--------------ViewPUState Variables--------------
[-stateVariables, viewId=6, isRecursive=false]

|--ComponentA[6]
  @Link 'uiStyle'[-1]
  |--Owned by @Component 'ComponentA'[6]
  |--Sync peers: {
    @Link 'specialImageUiStyle'[-2] <@Component 'SpecialImage'[8]>
  }
  dependencies: variable assignment affects elmtIds: Column[9], Image[10]
  |--Dependent elements: Column[9], Image[10]; @Component 'SpecialImage'[8], Image[18]
```

The result shows that **ComponentA** has the state variable **uiStyle** of the **@Link** type. The details of each state variable contain the owning component, synchronization objects, and associated components of the state variable.

5. Take the state variable **uiStyle** as an example.

(1) **Sync peers** indicates that **uiStyle** has the state variable **specialImageUiStyle** of the **@Link** type in the custom component **SpecialImage** to subscribe to data changes.

(2) **Dependent elements** indicates the **SpecialImage** components associated with the state variable and its synchronization objects.

Therefore, when **uiStyle** changes, the custom component **SpecialImage** and system components **Column[9]** and **Image[10]** are affected accordingly.

In this example, the **SpecialImage** component uses only the **scaleX** and **scaleY** properties transferred from **uiStyle** to **specialImageUiStyle**. However, when you tap **Move** to modify the **translateY** property in **uiStyle**, the change of **uiStyle** also causes the update of the **SpecialImage** component. Therefore, the **scaleX** and **scaleY** properties in **uiStyle** can be extracted to the state variable **scaleStyle**, and the **translateX** and **translateY** properties can be extracted to the state variable **translateStyle**. Only **scaleStyle** is transferred to the component **SpecialImage** to avoid unnecessary updates.

Class nesting exists after extraction. To cope with this issue, you need to use the **@Observed/@ObjectLink** decorator to decorate the corresponding class and state variables. The modified code is as follows:

```
// constant declaration
const animationDuration: number = 500; // Move animation duration
const opacityChangeValue: number = 0.1; // The value of each change in opacity
const opacityChangeRange: number = 1; // Range of opacity changes
const translateYChangeValue: number = 180; // The value of translateY each time it changes
const translateYChangeRange: number = 250; // The range in which translateY changes
const scaleXChangeValue: number = 0.6; // The value of scaleX for each change
const scaleXChangeRange: number = 0.8; // The value of scaleX for each change

// Style property class, nested ScaleStyle, TranslateStyle
@Observed
class UIStyle {
  translateStyle: TranslateStyle = new TranslateStyle();
  scaleStyle: ScaleStyle = new ScaleStyle();
}

// Zoom Property Class
@Observed
class ScaleStyle {
  public scaleX: number = 0.3;
  public scaleY: number = 0.3;
}

// Displacement Attribute Class
@Observed
class TranslateStyle {
  public translateX: number = 0;
  public translateY: number = 0;
}

@Component
struct ComponentA {
  @ObjectLink scaleStyle: ScaleStyle;
  @ObjectLink translateStyle: TranslateStyle;

  build() {
    Column() {
      SpecialImage({
        specialImageScaleStyle: this.scaleStyle
      })
      // Other UI components
        Column() {
        // Replace with the image resource file you use.
          Image($r('app.media.startIcon'))
            .height('150vp')
            .width('150vp')
            .scale({
              x: this.scaleStyle.scaleX,
              y: this.scaleStyle.scaleY
            })
          Text('Hello World')
            .fontWeight(FontWeight.Bold)
        }

      .translate({
        x: this.translateStyle.translateX,
        y: this.translateStyle.translateY
      })
      .width('95%')
      .height('200vp')
      .margin({
        top: '10vp',
        left: '15vp',
        right: '15vp'
      })
      .borderRadius('16vp')
      .backgroundColor(Color.White)
      // Modify the value of a state variable via a button click callback, causing the corresponding component to refresh.
      Column() {
        Button('Move')
          .width('80%')
          .onClick(() => {
            this.getUIContext().animateTo({ duration: animationDuration }, () => {
              this.translateStyle.translateY =
                (this.translateStyle.translateY + translateYChangeValue) % translateYChangeRange;
            })
          })
        Button('Scale')
          .width('80%')
          .onClick(() => {
            this.scaleStyle.scaleX = (this.scaleStyle.scaleX + scaleXChangeValue) % scaleXChangeRange;
          })
          .margin({
            top: '10vp',
            left: '15vp',
            right: '15vp'
          })
      }
      .height('35%')
      .justifyContent(FlexAlign.End)
      .width('100%')
    }
  }
}

@Component
struct SpecialImage {
  @Link specialImageScaleStyle: ScaleStyle;
  private opacityNum: number = 0.5; // Default transparency

  // isRenderSpecialImage function
  private isRenderSpecialImage(): number {
    // Image transparency increases by 0.1 each time it is rendered, cycling between 0 and 1.
    this.opacityNum = (this.opacityNum + opacityChangeValue) % opacityChangeRange;
    return this.opacityNum;
  }

  build() {
    Column() {
        // Replace with the image resource file you use.
      Image($r('app.media.startIcon'))
        .size({ width: 78, height: 78 })
        .scale({
          x: this.specialImageScaleStyle.scaleX,
          y: this.specialImageScaleStyle.scaleY
        })
        .opacity(this.isRenderSpecialImage())
      Text("SpecialImage")
        .fontWeight(FontWeight.Bold)
    }
    .width('95%')
    .margin({
      top: '10vp',
      left: '15vp',
      right: '15vp'
    })
    .borderRadius('16vp')
    .height('200vp')
    .backgroundColor(Color.White)
  }
}

@Entry
@Component
struct DFXStateAfterOptimization {
  @State uiStyle: UIStyle = new UIStyle();

  build() {
    Stack() {
      ComponentA({
        scaleStyle: this.uiStyle.scaleStyle,
        translateStyle: this.uiStyle.translateStyle,
      })
    }
    .width('100%')
    .height('100%')
    .backgroundColor(0xDCDCDC)
  }
}
```

The following figure shows the running effect of the modified example. **SpecialImage** is refreshed only when the **Scale** button is tapped. That is, it is not refreshed when the **Move** button is tapped.

**Figure 3**Effect when the Scale and Move buttons are tapped after code modification

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/roJDpYAARjiGiy2wkUl5Cg/en-us_image_0000002795404404.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B41C6375CB7EF7A67F3673EF30A1A7A2DCCB303A2D4DCF35B2E6A601F923498)

You can perform the preceding steps to obtain the state variable information of **ComponentA** again. The state variable **scaleStyle** in **ComponentA** affects **SpecialImage[8]** and **Image[18]**, and the state variable **translateStyle** affects **Column[9]**, but the change of **translateStyle** does not cause the refresh of **SpecialImage**.

```
--------------ViewPUState Variables--------------
[-stateVariables, viewId=6, isRecursive=false]

|--ComponentA[6]
  @ObjectLink 'scaleStyle'[-1]
  |--Owned by @Component 'ComponentA'[6]
  |--Sync peers: {
    @Link 'specialImageScaleStyle'[-3] <@Component 'SpecialImage'[8]>
  }
  dependencies: variable assignment affects elmtIds: Image[10]
  |--Dependent elements: Image[10]; @Component 'SpecialImage'[8], Image[18]
  @ObjectLink 'translateStyle'[-2]
  |--Owned by @Component 'ComponentA'[6]
  |--Sync peers: none
  dependencies: variable assignment affects elmtIds: Column[9]
  |--Dependent elements: Column[9]
```
