---
title: "Semi-Folded State of Foldable Screens"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-folded-hover
fileName: bpta-folded-hover
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device UI Development > Special Layouts"
updated: "2026-11-23 13:49:59"
---
# Semi-Folded State of Foldable Screens

#### Overview

Foldable screens offer a unique handheld operation experience called semi-folded state, which allows users to half-fold the device and place it on a table for a hands-free experience. Semi-folded state is suitable for tasks that do not require frequent interaction, such as video calls, video playback, photo-taking, and music listening. When the foldable screen enters the semi-folded state, the crease area in the middle can be difficult to operate and the display content may become distorted. Therefore, avoid placing important content or interactive elements in the area where the screen folds.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/lblsrVN1R_uIN1vEjBC87w/en-us_image_0000002795564932.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F9047D04B1854F1767ECA37F04DEA54FE90D55E50137885614258051F5DD667)

This topic dives into three approaches to implement the semi-folded state:

- Use the FolderStack component to implement the semi-folded state for low-interaction scenarios like full-screen video playback.
- Use the FoldSplitContainer component to implement the semi-folded state for multi-column content scenarios, such as displaying the game image alongside the operation area.
- Customize the semi-folded state implementation for complex page layouts or to specify the action that triggers semi-folded state.

Among the three methods to implement the semi-folded state, the **FolderStack** component is easy to use, which automatically adapts to device posture changes and supports custom page layouts. The **FoldSplitContainer** component is also easy to use, but its fixed dual-column and triple-column layouts limit its usage scenarios. A custom implementation of the semi-folded state requires you to monitor device posture changes and adjust layouts manually. This approach supports custom layouts and allows precise control over semi-folded state activation (for example, only in half-folding landscape mode) and window rotation policies, resulting in greater flexibility.

|  | FolderStack | FoldSplitContainer | Custom Semi-Folded State |
| --- | --- | --- | --- |
| Support custom layouts in unfolded/folded state | Yes | No. Only allow fixed two-column or three-column layout. | Yes |
| Allow entering the semi-folded state from other pages | Yes | Yes | Yes |
| Allow entering the semi-folded state page from customized device state. | No | No | Yes |
| Support custom rotation policy for the semi-folded window. | No | No | Yes |
| Development difficulty | Easy | Easy | Hard |

This topic uses the full-screen playback page of a video playback application as an example to describe how to implement the custom semi-folded state using the **FolderStack** component. It uses a game page as an example to describe how to implement the semi-folded state using the **FoldSplitContainer** component.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/5-2UxE_WReKoZLQQHdpNJg/en-us_image_0000002795564936.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A812839AE0DDD4EFAEAE45DE3F91DD66DB66E4DAFEFA74DA4B399836C1E84553)

#### Implementing the Semi-Folded State Using FolderStack

#### Implementation Principles

[FolderStack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-folderstack) is a system-provided ArkTS component that inherits from the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-stack-layout) component. It provides the capability of listening for whether the device enters semi-folded state and rearranging the layout accordingly.

**FolderStack** uses the **upperItems** field to implement the semi-folded layout. When the device enters semi-folded state, the components modified by the **upperItems** field are stacked on the upper half of the screen, while other components are arranged on the lower half of the screen, avoiding the crease area of the foldable screen.

**FolderStack** must be stretched across the entire screen. Otherwise, it functions as a **Stack** component.

#### How to Develop

To implement the semi-folded state, use **FolderStack** as the parent container of the page and register the ID of the video playback component with the **upperItems** array. In this way, the video playback component is automatically displayed in the upper half screen, while the video control component and top return component are displayed in the lower half screen.

```
FolderStack({ upperItems: ['upper'] }) {
  VideoPlayView({ avPlayerUtil: this.avPlayerUtil })
    .id('upper')

  VideoControlView({ avPlayerUtil: this.avPlayerUtil })

  BackTitleView({
    title: Const.PAGE_TITLES[0]
  })
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/yI1hqlTbR9aUgvcY5laMjw/en-us_image_0000002795404992.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=197E9B06049474134E843A8ADF651CC5FFE1BC1D61CB97906B30BF7B55BBA759)

#### Implementing the Semi-Folded State Using FoldSplitContainer

#### Implementation Principles

[FoldSplitContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-foldsplitcontainer) is a system-provided ArkTS component of the split-column type. It supports area layout control for dual-column and triple-column in the unfolded, semi-folded, and folded states. The dual-column layout is a top-and-bottom split, while the triple-column layout adds a sidebar to the dual-column configuration.

The **primary** and **secondary** parameters of **FoldSplitContainer** specify the layout of the upper and lower areas in the dual-column layout, respectively. The **extra** parameter specifies the layout of the sidebar area in the triple-column layout. The **LayoutOptions** parameter specifies the proportion of each area. When the device enters semi-folded state, **FoldSplitContainer** automatically avoids the bend area of the foldable screen.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/fxjqi5DEQG69LrKk8lRjow/en-us_image_0000002824004969.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E24FDE670307308270EA18FDDA11FF44AE05277278314569F2BC0110E4D09B8)

#### How to Develop

Register the upper and lower screen components with the callbacks of the **primary** and **secondary** parameters. In this way, the page is displayed in the upper and lower columns, and the crease area is automatically avoided in the semi-folded state. The following example uses a dual-column layout. Therefore, the **extra** parameter is not specified.

```
FoldSplitContainer({
  primary: () => {
    this.primaryArea();
  },
  secondary: () => {
    this.secondaryArea();
  }
})
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/3mks1ntMRayML4o5Yolieg/en-us_image_0000002823964983.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1FA3DE4D8422695E0E6C4C5EEA7B78B569C0A87D1C539D347B1877A193A4B1B4)

#### Custom Semi-Folded State

#### Implementation Principles

To customize the semi-folded state, you need to avoid the crease area when the foldable screen enters a half-folded state, and adjust the size and position of components within the page. This process can be divided into two parts: monitoring the semi-folded state and adjusting the layout.

1. Monitor the semi-folded state: Use the display.on('foldStatusChange') API to monitor whether the device enters the semi-folded state. Use the getlivecreaseregion() API to obtain the fold crease area, and determine the folding direction based on the aspect ratio of the crease area. If the width of the crease area is greater than its height, the crease is perpendicular to the display orientation of the screen. If both the semi-folded state and the aspect ratio of the crease area are met, the device is considered to be in the semi-folded state.
2. Adjusting the layout: After the device enters semi-folded state, use display.getCurrentFoldCreaseRegion() to obtain the position and size of the crease area on the foldable screen, and calculate and set the sizes and positions of the upper and lower half-screen components.

When the app exits or the page whose folded state change needs to be monitored exits, call [display.off('foldStatusChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetcurrentfoldcreaseregion10) to cancel the listening.

#### How to Develop

The UI structure of the video playback page in the custom semi-folded state is flexible. This structure mainly implements monitoring of the semi-folded state and the layout re-arrangement.

1. Use the state variable isHover to listen for the semi-folded state. When the folding state of the foldable screen changes, the system determines the semi-folded state and updates the value of isHover.
  The [multi-device scene library](https://gitcode.com/HarmonyOS_Samples/MultiDeviceLibrary/blob/master/README.en.md) encapsulates the conditions for determining the semi-folded state and provides the **isHover** state variable. You can efficiently configure the semi-folded state scenarios without considering the differences between foldable devices.
  Import the multi-device scenario library to **EntryAbility** and initialize it.
  ```
  const abilityRegi: AbilityRegister = new AbilityRegister(data);
  AppStorage.setOrCreate('multidevicelibrary.abilities', abilityRegi.registerContext('defaults'));
  ```
  Obtain the semi-folded state variable **isHover** and the crease area variables **creaseTopVp** and **creaseHeightVp** from the multi-device scenario library.
  ```
  @StorageLink('multidevicelibrary.abilities') @Watch('hoverChange') ctx:
    DefaultContext<Record<keyof string, ConditionValue>> | undefined = undefined;
  @State isHover: boolean = this.ctx?.getField('isHover') as boolean ?? false;
  @State creaseTopVp: number = this.ctx?.getField('creaseTopVp') as number ?? 0;
  @State creaseHeightVp: number = this.ctx?.getField('creaseHeightVp') as number ?? 0;
  private videoHeight: number = DeviceScreen.getDeviceHeight();
  private avPlayerUtil?: AvPlayerUtil;
  private xComponentController: XComponentController = new XComponentController();
  private DEFAULT_VIDEO_RATIO = 1.78
  
  hoverChange() {
    this.isHover = this.ctx?.getField('isHover') as boolean ?? false;
    this.creaseTopVp = this.ctx?.getField('creaseTopVp') as number ?? 0;
    this.creaseHeightVp = this.ctx?.getField('creaseHeightVp') as number ?? 0;
    Logger.info(`Hover state change ${this.isHover}, ${this.creaseTopVp}, ${this.creaseHeightVp}.`);
    try {
      if (this.windowObj) {
        const screenWidth: number = this.windowObj.getWindowProperties().windowRect.width;
        let currentVideoHeight = this.getUIContext().px2vp(screenWidth) / this.DEFAULT_VIDEO_RATIO;
        this.videoHeight = currentVideoHeight > this.creaseTopVp ? this.creaseTopVp : currentVideoHeight;
      }
    } catch (error) {
      Logger.error(`Window properties get failed, code: ${error.code}, message: ${error.message}.`);
    }
  }
  ```
2. When the device is in the hover state (isHover is true), you can calculate the component height based on creaseTopVp.
  ```
  try {
    if (this.windowObj) {
      const screenWidth: number = this.windowObj.getWindowProperties().windowRect.width;
      let currentVideoHeight = this.getUIContext().px2vp(screenWidth) / this.DEFAULT_VIDEO_RATIO;
      this.videoHeight = currentVideoHeight > this.creaseTopVp ? this.creaseTopVp : currentVideoHeight;
    }
  } catch (error) {
    Logger.error(`Window properties get failed, code: ${error.code}, message: ${error.message}.`);
  }
  ```
  ```
  XComponent({
    id: 'home',
    type: XComponentType.SURFACE,
    controller: this.xComponentController
  })
    .onLoad(() => {
      // ...
    })
    .aspectRatio(this.DEFAULT_VIDEO_RATIO)
    .height(this.isHover ? this.videoHeight : -1)
  ```
3. Determine whether the component is in the semi-folded state based on isHover and adjust the component layout accordingly.
  When the component is in the semi-folded state, move the video playback component to the upper part of the screen.
  ```
  Column() {
    XComponent({
      id: 'home',
      type: XComponentType.SURFACE,
      controller: this.xComponentController
    })
    // ...
  }
  .justifyContent(this.isHover ? FlexAlign.Start : FlexAlign.Center)
  .height(CommonConstants.FULL_PERCENT)
  .width(CommonConstants.FULL_PERCENT)
  ```
  Remain the video control component at the lower half of the screen, and no adjustment is required.
  ```
  Column() {
    Row() {
      TimeText({ time: this.currentTime })
        .margin({
          left: 36,
          right: 2
        })
      // ...
  }
  .height(CommonConstants.FULL_PERCENT)
  .width(CommonConstants.FULL_PERCENT)
  .justifyContent(FlexAlign.End)
  .visibility(Visibility.Visible)
  ```

**Figure 1**Hover effect of the video playback page 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/s3GMLYxjS2Cf9Ro4YkXPUg/en-us_image_0000002824004971.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBFDBA5C4A14218A093C1816EC5ABDABEC442ADDF7FEFA019F2D2C49ED280A11)

#### Sample Code

- Multi-Device Scene Library
