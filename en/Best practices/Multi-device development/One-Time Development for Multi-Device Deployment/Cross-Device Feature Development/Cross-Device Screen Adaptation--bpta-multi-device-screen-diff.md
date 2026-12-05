---
title: "Cross-Device Screen Adaptation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-screen-diff
fileName: bpta-multi-device-screen-diff
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device Feature Development"
updated: "2026-11-23 13:49:44"
---
# Cross-Device Screen Adaptation

#### Overview

The cross-device adaptation technology aims to provide consistent cross-device UI, for example, ensuring the layout integrity in scenarios such as foldable screen opening and closing and free window adjustment. Its core strategy is to eliminate the truncation and whitespace issues caused by screen size differences through dynamic layout adjustment and responsive design, and ensure visual continuity during interaction state switching.

This topic is intended for intermediate and senior developers. Before you get started, you are advised to learn about [One-Time Development for Multi-Device Deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview) and [Breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1532120147301).

This topic covers the following content:

- Adapting to cross-device screens: Adapt pages to different screen sizes of multiple devices. For details, see Adapting Pages to Different Screen Sizes. In scenarios such as short videos, you are advised to consider immersive experience and size adaptation of videos on multiple devices. For details, see Adapting Videos to Different Screen Sizes.
- Adapting to foldable device screens: In addition to adapting pages to different screen sizes, you are advised to adapt to the continuous open-close state and semi-folded state.

#### Adapting to Cross-Device Screens

#### Adapting Pages to Different Screen Sizes

Adapting pages to different screen sizes is essentially adapting to different window sizes. The screen differences of smartphones, foldables, tablets, and PCs are ultimately reflected in the width, height, and aspect ratio of the app display window. Therefore, the core of adaptation is to abstract responsive capabilities based on window properties and dynamically adjust the UI with window size changes through [breakpoint](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1532120147301) adaptation, ensuring stable display in any window specifications. For details, see [Breakpoint-based UI Refresh](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section175001836203617). With one-time breakpoint-based layout adaptation, multiple window modes such as split-screen, floating window, and freeform window can be supported, ensuring smooth and continuous response to changes in different forms. The display effects are as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/RQZ8Q00lQuymbeWK3p0QiQ/en-us_image_0000002823964021.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=28A6AEEA69BFEC4D00A1AC0914C935F6C424DA1090ABE0897B60E8CEA52BB2D5)

For details about the common responsive layouts of different screen types during cross-device UI development, see [Screen Type-based Layout](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-screen-layout), including the adaptation of common window forms such as [bar phone in portrait mode](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-screen-layout#section1919517165814) and [large screen in landscape mode](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-screen-layout#section6493354468) and special window forms such as [small square screen](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-screen-layout#section1395830175918).

#### Adapting Videos to Different Screen Sizes

Adapting videos to different screen sizes ensures that videos of different aspect ratios can be properly displayed on different device screens, without stretching distortion or excessive cropping of key content. To improve the video watching experience, you can display the video in full screen and reduce UI interference, so that users can focus more on the video content. The display effects are as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/t4Gd_1sXTuC6iI2P-Dm0_g/en-us_image_0000002823964015.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A16738E34F0AAE7731646E49A9C23EF35C731D93A2B9A0FA29197E0FF6E4DD12)

To achieve this effect, you need to consider the adaptation rules of videos of different sizes on different window sizes. Videos can be classified into 9:16 and non-9:16 videos based on the aspect ratio.

The adaptation rules in this topic are applicable to windows whose width is greater than 320 vp.

**Adapting Videos with Non-9:16 Aspect Ratios**

Videos with non-9:16 aspect ratios include vertical videos (height > width) and horizontal videos (width > height). The red area is the recommended video display area. The following figure shows the adaptation suggestions, where the horizontal coordinates indicate the window aspect ratios.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/vI_E6At3TMaLSF7DL6OpLw/en-us_image_0000002795404026.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC45310F0C2CE0C31042A4EB7BACD7F51EA420B0EE8774E4709CC4642358B0C5)

**Adapting Videos with 9:16 Aspect Ratios**

The following figure shows the effect of adapting to videos with 9:16 aspect ratios in the breakpoint range. The red area is the recommended video display area.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/4VWsOws6RQCZYBgQ_uuvGA/en-us_image_0000002795563970.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=50334F5451D792FAC52F23E8AACB4A9E6F9FBE956749ACDC18FDEC6CD1B6C941)

When the horizontal breakpoint is sm and the vertical breakpoint is lg, different adaptation suggestions are provided due to device size differences. For details, see the following figure. The horizontal coordinates indicate the window aspect ratios.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/P-3A8qsqQ06F97HqZPAWMA/en-us_image_0000002795404030.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=110A2C27835DC7139E1D751946D412528B80F37C563E81D649314C77908C81FD)For other window sizes that do not meet the requirements of the horizontal breakpoint sm and vertical breakpoint lg, it is recommended that the top status bar and bottom tab bar be designed in immersive mode, the content area height be equal to the window height, and the content area width be equal to the content area height multiplied by the video aspect ratio.

**Obtaining Window Information**

As described in the preceding content, when videos are adapted to different window sizes, parameters such as the window size and avoid area need to be obtained for calculation. The following methods will be used during adaptation:

- getWindowProperties(): Returns windowRect.width and windowRect.height, which indicate the width and height of the window respectively.
- getWindowAvoidArea(): Returns the AvoidArea object that contains the avoid area information of the current device.
- The screen window size may change. For example, the window size can be adjusted at will in freeform mode. You need to use on('windowSizeChange') to listen for the window size change. When the window size changes, the content area size needs to be recalculated according to the adaptation rules to ensure the video display effect.
- The system avoid area may change. For example, when switching from the full-screen mode to the floating window mode, you can use on('avoidAreaChange') to monitor the size change of the system avoid area. When the size of the avoid area changes, the content area size should be recalculated based on the adaptation rules.

For details about the sample code, see [Short Video Adaptation Based on the adaptive_video Library](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-short-video-base-adaptivevideo).

#### Adapting to Foldable Device Screens

Foldable devices usually have two or more screens that can be displayed independently, such as Mate X5, Mate XT, and MateBook Fold. When adapting to foldable device screens, you need to pay attention to the [opening-closing continuity](#section16541144511135) and [semi-folded state](#section32851531135) in addition to the page adaptation to different screen sizes.

#### Opening-Closing Continuity

Opening-closing continuity means that the page content is continuous and the tasks and related state before the switch can be saved and continued, or can be quickly restored, providing continuous user experience. The main standards are that the page does not redirect and the focus remains unchanged. For details, see [Opening-Closing Continuity](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/foldable-0000002352875141#section5560057912). It is recommended that the breakpoint be used to implement the continuity capability for the app page and functionality, and the [on('windowSizeChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#onwindowsizechange7) API be used for listening.

The **display** module provides APIs for listening for the folding status. You are advised to use the APIs for the adaptation to some app functionality, such as adaptation to [semi-folded state](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/foldable-0000002352875141#section3969613141113) and [configuring camera preview aspect ratios across multiple devices](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-camera#section882216138497). However, these APIs cannot be used for the adaptation to continuity during folding status changes in the page layout.

- Folding status listening APIs are not recommended to implement responsive layout and continuity. Otherwise, the layout cannot be adjusted in a timely manner when the window changes but the folding status remains unchanged, causing page exceptions.
- During the unfolding and folding of a bi-fold phone, the time sequence for triggering various listening callbacks is as follows:
  - Unfolded state to folded state: foldStatusChange (semi-folded state) -> foldStatusChange (folded state) -> foldDisplayModeChange -> windowSizeChange
  - Folded state to unfolded state: foldStatusChange (semi-folded state) -> foldDisplayModeChange -> windowSizeChange -> foldStatusChange (unfolded state)

The following table lists the common APIs.

| API | Description |
| --- | --- |
| [getWindowWidthBreakpoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getwindowwidthbreakpoint13) | Obtains the width breakpoint value of the window where this instance is located. |
| [getWindowHeightBreakpoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getwindowheightbreakpoint13) | Obtains the height breakpoint value of the window where this instance is located. |
| [on('windowSizeChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#onwindowsizechange7) | Subscribes to the window size change event. |
| [off('windowSizeChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#offwindowsizechange7) | Unsubscribes from the window size change event. |
| [display.isFoldable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displayisfoldable10) | Checks whether the device is foldable. |
| [display.getCurrentFoldCreaseRegion](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetcurrentfoldcreaseregion10) | Obtains the crease area of the foldable device in the current mode. |
| [display.getFoldStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetfoldstatus10) | Obtains the current folding status of the foldable device. |
| [display.getFoldDisplayMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetfolddisplaymode10) | Obtains the display mode of the foldable device. |
| [display.on('foldStatusChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displayonfoldstatuschange10) | Subscribes to fold status change events of the foldable device. |
| [display.off('foldStatusChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displayofffoldstatuschange10) | Unsubscribes from fold status change events of the foldable device. |
| [display.on('foldDisplayModeChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displayonfolddisplaymodechange10) | Subscribes to display mode change events of the foldable device. |
| [display.off('foldDisplayModeChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displayofffolddisplaymodechange10) | Unsubscribes from display mode change events of the foldable device. |

**Refreshing the UI Layout After the Phone is Folded or Unfolded**

Folding state changes of a bi-fold phone will cause the window size to change. You can register the **on('windowSizeChange')** event listener for window size changes, recalculate the current breakpoint in the callback function, and update the UI layout to ensure that the UI is synchronous with the current window size. This can effectively handle UI adaptation requirements in multiple scenarios such as device unfolding/folding, split-screen mode switching, and screen rotation, providing users with a smooth bi-fold phone experience.

```
private onWindowSizeChange: (windowSize: window.Size) => void = (windowSize: window.Size) => {
  AppStorage.setOrCreate('currentWidthBreakpoint', this.uiContext!.getWindowWidthBreakpoint());
  AppStorage.setOrCreate('currentHeightBreakpoint', this.uiContext!.getWindowHeightBreakpoint());
};
```

After the breakpoint change callback is triggered, you need to update the UI layout based on breakpoints to ensure layout continuity before and after the bi-fold phone is folded and unfolded. For details, see [Breakpoint-based UI Refresh](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section175001836203617).

**Ensuring Reading Focus Remains Unchanged for Scrollable Components**

For continuity during switchover between folding states of the bi-fold phone, you need to ensure the reading focus remains unchanged for scrollable components such as the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list), [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow), and [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll) components. Currently, these components maintain the reading focus position based on a swiping offset before the folding state changes. However, because an internal height of the component may change before and after the folding state is switched, it is difficult to ensure the reading focus remains unchanged even with the same swiping offset. Therefore, special processing measures need to be taken for the foregoing scrollable components.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/uhJXo8bQQoCDn_zjfZMmiA/en-us_image_0000002795563974.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA8E63A500A77ABE7477EDEA87895DB46112873F39FB65CBA8E4D213E0EA8986)

- List
  The **List** component can use [onScrollIndex()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#onscrollindex) to listen for the child component's entering or leaving the list display area, and obtain the index at the top of the list display area. After obtaining the index at the top, the callback for listening for the state changes of the bi-fold phone can call the [scrollToIndex()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scrolltoindex) method provided by the **Scroller** to scroll the list to the position of the specified index, ensuring the reading focus remains unchanged. The following is an example:
  Register the callback function for listening to index value changes in **aboutToAppear** to trigger the update.
  ```
  aboutToAppear(): void {
    let callback: Callback<display.FoldStatus> = (data: display.FoldStatus) => {
      if (data === display.FoldStatus.FOLD_STATUS_EXPANDED) {
        this.barOpacity = 1;
        this.listScroller.scrollToIndex(this.currentIndex);
      } else if (data === display.FoldStatus.FOLD_STATUS_FOLDED) {
        this.listScroller.scrollToIndex(this.currentIndex);
      }
      hilog.info(0x0000, TAG, 'Listening enabled. Data: ' + JSON.stringify(data));
    };
    try {
      display.on('foldStatusChange', callback);
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'TestLog', `Failed to update fold status. Code: ${err.code}, message: ${err.message}`);
    }
  }
  ```
  Update the index value in the **scrollToIndex()** method of the **List** component.
  ```
  List({
    space: CommonConstants.LIST_SPACE[0],
    scroller: this.listScroller,
  }) {
    // ...
  }
  .onScrollIndex((start: number) => {
    this.currentIndex = start;
  })
  ```
- WaterFlow
  The **WaterFlow** component needs to perform special judgment based on the scenario. If the number of columns displayed in the **WaterFlow** component does not change before and after the state changes of the bi-fold phone, the system can use the default swiping offset before the folding state changes to ensure the reading focus remains unchanged. If the number of columns displayed in the **WaterFlow** component changes after the state changes of the bi-fold phone, you need to change **WaterFlowLayoutMode** to **SLIDING_WINDOW**. For details, see [WaterFlowLayoutMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#waterflowlayoutmode12). Then, the reading focus of the **WaterFlow** component is automatically maintained based on the minimum index of the WaterFlow display area.
  ```
  WaterFlow({ layoutMode: WaterFlowLayoutMode.SLIDING_WINDOW }) {
    LazyForEach(this.dataSource, (item: number) => {
      FlowItem() {
        Column() {
          Text('Num' + item).fontSize(12).height('16')
        }
      }
      .onAppear(() => {
        if (item + 20 == this.dataSource.totalCount()) {
          for (let i = 0; i < 100; i++) {
            this.dataSource.addLastItem();
          }
        }
      })
      .width('100%')
      .height(this.itemHeightArray[item % 100])
      .backgroundColor(this.colors[item % 5])
    }, (item: string) => item)
  }
  .columnsTemplate(this.waterFlowColumnsTemplate)
  ```
- Scroll
  The **Scroll** component ensures the reading focus remains unchanged based on the swiping offset before the folding. However, unlike the **List** component, the **Scroll** component cannot ensure the reading focus remains unchanged based on the list item index. The **Scroll** component provides the [scrollBy()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scrollby9) method to swipe a specified distance. You need to calculate the swipe distance based on the actual service scenario, and perform adaptation for the **Scroll** component to maintain the reading focus by using the **scrollBy()** method.

#### Semi-Folded State

Foldable devices in the semi-folded state can be placed stably on a desk, achieving a hands-free experience. It is suitable for tasks that do not require frequent interaction, such as video calls, video playback, taking photos, and listening to music. For details about the design specifications, see [Semi-Folded State](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/foldable-0000002352875141#section183378919119). The upper and lower screens of a foldable device in the semi-folded state need to be properly arranged so that the displayed content avoids the crease. For details, see [Semi-Folded State of Foldable Screens](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-folded-hover).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/PhBURMjzRvGC2lQsLB3IVA/en-us_image_0000002824004005.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=259764DC60FD2D111665A4227913811E716A6BF4B7698B2D0C394A5F3A3BA8AB)
