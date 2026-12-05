---
title: "Immersive Effect Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-develop-apply-immersive-effects
fileName: arkts-develop-apply-immersive-effects
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Component Layouts"
updated: "2026-12-02 11:50:41"
---
# Immersive Effect Development

#### Overview

In a typical full-screen application window, the UI elements consist of the top [status bar](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/status-bar-0000001776775568), the main application interface, and the bottom navigation area (displayed as a [navigation bar](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/navigation-0000001957075737) or three-button navigation, depending on user settings). In immersive layouts, the status bar and navigation area are usually referred to as an avoid area, while the reset of the screen is referred to as a safe area. You can create an immersive effect for your application by fine-tuning the visibility and appearance of the aforementioned elements.

To create an immersive application experience, focus on the following key design elements:

- UI element avoidance: The bottom navigation area can respond to click events. It is not recommended that other interactive UI elements and key application information be placed in this area. The status bar displays system information. In the case of a conflict, UI elements should avoid the status bar.
- Immersive effect processing: Adjust the status bar color and navigation area visibility to blend seamlessly with the UI elements, ensuring a smooth and cohesive visual experience.

Based on the preceding design requirements, the immersive effect can be implemented in the following methods:

- Full-screen layout scheme: Lay out your application window in full screen, extending UI elements to the status bar and navigation area. When the avoid area is not hidden, you can query the status bar and navigation area through the related API to avoid interaction, and set attributes such as the color and visibility of the status bar or navigation area to match the UI elements. When the avoid area is hidden, set the full-screen layout through corresponding APIs.
- Component safe area scheme: Keep your application window within the safe area and extending drawn content (such as the background color and background image) to the status bar and navigation area. With this scheme, UI elements are only extended but cannot be separately deployed to the status bar and navigation area. To deploy UI elements separately to the status bar and navigation area, you are advised to adopt the full-screen layout scheme.

#### Full-Screen Layout Scheme

The full-screen layout solution involves the following two application scenarios: [Application Extended Layout, Full-screen Display, with Avoid Area Not Hidden](#application-extended-layout-full-screen-display-with-avoid-area-not-hidden) and [Application Extended Layout with Hidden Avoid Areas](#application-extended-layout-with-hidden-avoid-areas).

#### Application Extended Layout, Full-screen Display, with Avoid Area Not Hidden

Call the [setWindowLayoutFullScreen()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowlayoutfullscreen9) API to extend the UI elements to the status bar and navigation area. Then, call the [getWindowAvoidArea()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#getwindowavoidarea9) and [on('avoidAreaChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#onavoidareachange9) APIs to obtain and dynamically listen for the change information about the avoid area, based on which the page layout is dynamically adjusted. Set the attributes such as the color and visibility of the status bar or navigation area to match the UI elements.

1. Call **setWindowLayoutFullScreen()** to set the window to full screen mode.
  ```
  // EntryAbility.ets
  import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';
  import { window } from '@kit.ArkUI';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  export default class EntryAbility extends UIAbility {
    // ...
  
    onWindowStageCreate(windowStage: window.WindowStage): void {
      windowStage.loadContent('pages/Index', (err, data) => {
        if (err.code) {
          return;
        }
  
        let windowClass: window.Window = windowStage.getMainWindowSync(); // Obtain the main window of the application.
        // 1. Set the window to full screen.
        let isLayoutFullScreen = true;
        windowClass.setWindowLayoutFullScreen(isLayoutFullScreen).then(() => {
          console.info('Succeeded in setting the window layout to full-screen mode.');
        }).catch((err: BusinessError) => {
          console.error(`Failed to set the window layout to full-screen mode. Code is ${err.code}, message is ${err.message}`);
        });
        // Perform steps 2 and 3.
      });
    }
  }
  ```
2. Use the [getWindowAvoidArea()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#getwindowavoidarea9) API to obtain the blocked area of the current layout (the status bar and navigation bar are used as examples).
  ```
  // EntryAbility.ets
  // 2. Obtain the avoid area.
  let type = window.AvoidAreaType.TYPE_NAVIGATION_INDICATOR; // Here a navigation bar is used as an example.
  let avoidArea = windowClass.getWindowAvoidArea(type);
  let bottomRectHeight = avoidArea.bottomRect.height; // Obtain the height of the navigation area.
  AppStorage.setOrCreate('bottomRectHeight', bottomRectHeight);
  
  type = window.AvoidAreaType.TYPE_SYSTEM; // The status bar is used as an example.
  avoidArea = windowClass.getWindowAvoidArea(type);
  let topRectHeight = avoidArea.topRect.height; // Obtain the height of the status bar area.
  AppStorage.setOrCreate('topRectHeight', topRectHeight);
  ```
3. Register a listening function to dynamically obtain the real-time data of the avoid area. Common scenarios for triggering this event are as follows: transitions between full-screen mode, floating mode, and split-screen mode of the application window; rotation of the application window; transitions between folded and unfolded states of a foldable device; transfer of the application window between multiple devices.
  ```
  // EntryAbility.ets
  // 3. Register a listener function to dynamically obtain the data of the avoid area.
  windowClass.on('avoidAreaChange', (data) => {
    if (data.type === window.AvoidAreaType.TYPE_SYSTEM) {
      let topRectHeight = data.area.topRect.height;
      AppStorage.setOrCreate('topRectHeight', topRectHeight);
    } else if (data.type == window.AvoidAreaType.TYPE_NAVIGATION_INDICATOR) {
      let bottomRectHeight = data.area.bottomRect.height;
      AppStorage.setOrCreate('bottomRectHeight', bottomRectHeight);
    }
  });
  ```
4. UI elements in the layout need to avoid blocking the status bar and navigation area.
  The size of the avoid area may be 0. If the obtained avoid area is 0, you should adapt the page area and layout to avoid issues such as content being too close to the edges or being cropped, which could compromise the appearance and functionality of the application interface.
  In the following example, set a top padding with a value the same as the height of the status bar, and a bottom padding with a value the same as the height of the bottom navigation area to avoid the status bar and navigation bar, respectively. If the top and bottom paddings are removed, UI elements would overlap with the status bar and navigation bar. For details, see the two figures in the following step.
  ```
  // Index.ets
  @Entry
  @Component
  struct Index {
    @StorageProp('bottomRectHeight')
    bottomRectHeight: number = 0;
    @StorageProp('topRectHeight')
    topRectHeight: number = 0;
  
    build() {
      Column() {
        Row() {
          Text('Top Content').fontSize(40).textAlign(TextAlign.Center).width('100%')
        }.backgroundColor('#2786d9')
  
        Row() {
          Text('Display Content 2').fontSize(30)
        }.backgroundColor(Color.White).padding(20).borderRadius(15).width('80%')
  
        Row() {
          Text('Display Content 3').fontSize(30)
        }.backgroundColor(Color.White).padding(20).borderRadius(15).width('80%')
  
        Row() {
          Text('Display Content 4').fontSize(30)
        }.backgroundColor(Color.White).padding(20).borderRadius(15).width('80%')
  
        Row() {
          Text('Display Content 5').fontSize(30)
        }.backgroundColor(Color.White).padding(20).borderRadius(15).width('80%')
  
        Row() {
          Text('Bottom Content').fontSize(40).textAlign(TextAlign.Center).width('100%')
        }.backgroundColor('#96dffa')
      }
      .width('100%')
      .height('100%')
      .alignItems(HorizontalAlign.Center)
      .backgroundColor('#d5d5d5')
      .justifyContent(FlexAlign.SpaceBetween)
      // The value of top padding is the same as the height of the status bar area, and the value of bottom padding is the same as the height of the navigation area.
      .padding({
        top: this.getUIContext().px2vp(this.topRectHeight),
        bottom: this.getUIContext().px2vp(this.bottomRectHeight)
      })
    }
  }
  ```
5. Set the text color and background color of the status bar and the display or hiding of the navigation area based on the actual UI display so as to achieve harmonious display effect. By default, the status bar and navigation area are transparent, and the background color of the application interface is transparently transmitted.
  In this example, only two colors are used in UI elements. Therefore, the text color and background color of the status bar are not set, and the navigation area is not hidden.
  **Figure 1** Layout with avoiding the status bar and navigation area (illustrated with the navigation area as a navigation bar)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/pWmiuA2iTjSWrPc5vsrcrw/en-us_image_0000002800109056.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=E412958642C418D31E66E352FDBDF3D931EE688B52E399F80E1F8972116CCEF7)
  **Figure 2** Layout without avoiding the status bar and navigation area, resulting in overlapping UI elements (illustrated with the navigation area as a navigation bar)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/Fgnug1qHRcGcVXV2ZC43Hg/en-us_image_0000002828548953.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=8AF5F5032F2C903A03DFC61C34BA839632C4236D55B6FF97F741EA27CEF02CB3)

#### Application Extended Layout with Hidden Avoid Areas

In this scenario, both the status bar and navigation area should be hidden, making it ideal for immersive experiences like gaming or watching movies. Users can swipe up from the bottom of the screen to display the navigation bar or three-button navigation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/6DaqVqzVSTGFxg-J7lHW9A/en-us_image_0000002828668877.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=C015336F038FB0F313BD51BFFA422D7580BC6EAACD55C2574A01A2B9F940F118)

1. Call **setWindowLayoutFullScreen()** to set the window to full screen mode.
  ```
  // EntryAbility.ets
  import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';
  import { window } from '@kit.ArkUI';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  export default class EntryAbility extends UIAbility {
    // ...
  
    onWindowStageCreate(windowStage: window.WindowStage): void {
      windowStage.loadContent('pages/Index', (err, data) => {
        if (err.code) {
          return;
        }
  
        let windowClass: window.Window = windowStage.getMainWindowSync(); // Obtain the main window of the application.
        // 1. Set the window to full screen.
        let isLayoutFullScreen = true;
        windowClass.setWindowLayoutFullScreen(isLayoutFullScreen).then(() => {
          console.info('Succeeded in setting the window layout to full-screen mode.');
        }).catch((err: BusinessError) => {
          console.error(`Failed to set the window layout to full-screen mode. Code is ${err.code}, message is ${err.message}`);
        });
        // Hide the status bar and navigation area in step 2.
      });
    }
  }
  ```
2. Call the [setSpecificSystemBarEnabled()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setspecificsystembarenabled11) API to set the visibility of the status bar and navigation area. In this scenario, the status bar and navigation area are hidden.
  ```
  // EntryAbility.ets
  // 2. Hide the status bar.
  windowClass.setSpecificSystemBarEnabled('status', false).then(() => {
    console.info('Succeeded in setting the status bar to be invisible.');
  }).catch((err: BusinessError) => {
    console.error(`Failed to set the status bar to be invisible. Code is ${err.code}, message is ${err.message}`);
  });
  // 2. Hide the navigation area.
  windowClass.setSpecificSystemBarEnabled('navigationIndicator', false).then(() => {
    console.info('Succeeded in setting the navigation indicator to be invisible.');
  }).catch((err: BusinessError) => {
    console.error(`Failed to set the navigation indicator to be invisible. Code is ${err.code}, message is ${err.message}`);
  });
  ```
3. You do not need to avoid the navigation area.
  ```
  // Index.ets
  @Entry()
  @Component
  struct Index {
    build() {
      Row() {
        Column() {
          Row() {
            Text('Top Content').fontSize(40).textAlign(TextAlign.Center).width('100%')
          }.backgroundColor('#2786d9')
  
          Row() {
            Text('Display Content 2').fontSize(30)
          }.backgroundColor(Color.White).padding(20).borderRadius(15).width('80%')
  
          Row() {
            Text('Display Content 3').fontSize(30)
          }.backgroundColor(Color.White).padding(20).borderRadius(15).width('80%')
  
          Row() {
            Text('Display Content 4').fontSize(30)
          }.backgroundColor(Color.White).padding(20).borderRadius(15).width('80%')
  
          Row() {
            Text('Display Content 5').fontSize(30)
          }.backgroundColor(Color.White).padding(20).borderRadius(15).width('80%')
  
          Row() {
            Text('Bottom Content').fontSize(40).textAlign(TextAlign.Center).width('100%')
          }.backgroundColor('#96dffa')
        }
        .width('100%')
        .height('100%')
        .alignItems(HorizontalAlign.Center)
        .justifyContent(FlexAlign.SpaceBetween)
        .backgroundColor('#d5d5d5')
      }
    }
  }
  ```

#### Component Safe Area Scheme

If the **setWindowLayoutFullScreen()** API is not called to set the window to full screen, the window is laid out within the safe area by default.

By default, the window background is displayed in full screen. However, UI elements are arranged in the safe area so that they are not blocked by the status bar or navigation area.

**Figure 3** Automatic avoidance of the status bar and navigation area

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/jzcB5IYcQgepzqr6lVNrxQ/en-us_image_0000002800268998.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=6052C9445385B141BFD3FDC99111D6DA55D9AB7382234DA7B106ADE7AD22FDF0)

If the colors of the status bar and navigation area do not match the color of application UI elements, use either of the following methods to achieve the immersive effect:

- If the status bar and the navigation area have the same color, set the background color of the application window. The background color of the window can be set using [setWindowBackgroundColor()][setWindowBackgroundColor()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowbackgroundcolor9).
  ```
  import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';
  import { window } from '@kit.ArkUI';
  
  export default class EntryAbility extends UIAbility {
    // ...
  
    onWindowStageCreate(windowStage: window.WindowStage): void {
      windowStage.loadContent('pages/Index', (err) => {
        if (err.code) {
          return;
        }
  
        // Set the color of the entire window to be the same as that of the application element.
        windowStage.getMainWindowSync().setWindowBackgroundColor('#d5d5d5');
      });
    }
  }
  ```
  Below is an example where the status bar and the navigation area have the same color.
  ```
  // xxx.ets
  @Entry
  @Component
  struct Example {
    build() {
      Column() {
        Row() {
          Text('Top Content').fontSize(40).textAlign(TextAlign.Center).width('100%')
        }.backgroundColor('#2786d9')
  
        Row() {
          Text('Display Content 2').fontSize(30)
        }.backgroundColor(Color.White).padding(20).borderRadius(15).width('80%')
  
        Row() {
          Text('Display Content 3').fontSize(30)
        }.backgroundColor(Color.White).padding(20).borderRadius(15).width('80%')
  
        Row() {
          Text('Display Content 4').fontSize(30)
        }.backgroundColor(Color.White).padding(20).borderRadius(15).width('80%')
  
        Row() {
          Text('Display Content 5').fontSize(30)
        }.backgroundColor(Color.White).padding(20).borderRadius(15).width('80%')
  
        Row() {
          Text('Bottom Content').fontSize(40).textAlign(TextAlign.Center).width('100%')
        }.backgroundColor('#96dffa')
      }
      .width('100%').height('100%')
      .alignItems(HorizontalAlign.Center)
      .backgroundColor('#d5d5d5')
      .justifyContent(FlexAlign.SpaceBetween)
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/vE_rs_h6TdqyAKC01251gQ/en-us_image_0000002800109058.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=54EB221414533EB7E0E86B385AF32D4D892DF00846CDC8D42598BFD1C5B9436F)
- If the status bar and the navigation area have different colors, use the [expandSafeArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area#expandsafearea) attribute to expand the safe area.
  ```
  // xxx.ets
  @Entry
  @Component
  struct Example {
    build() {
      Column() {
        Row() {
          Text('Top Content').fontSize(40).textAlign(TextAlign.Center).width('100%')
        }.backgroundColor('#2786d9')
        // Set the top drawing to extend into the status bar.
        .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP])
  
        Row() {
          Text('Display Content 2').fontSize(30)
        }.backgroundColor(Color.White).padding(20).borderRadius(15).width('80%')
  
        Row() {
          Text('Display Content 3').fontSize(30)
        }.backgroundColor(Color.White).padding(20).borderRadius(15).width('80%')
  
        Row() {
          Text('Display Content 4').fontSize(30)
        }.backgroundColor(Color.White).padding(20).borderRadius(15).width('80%')
  
        Row() {
          Text('Display Content 5').fontSize(30)
        }.backgroundColor(Color.White).padding(20).borderRadius(15).width('80%')
  
        Row() {
          Text('Bottom Content').fontSize(40).textAlign(TextAlign.Center).width('100%')
        }.backgroundColor('#96dffa')
        // Expand the safe area to the bottom edge (navigation area).
        .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.BOTTOM])
      }
      .width('100%').height('100%')
      .alignItems(HorizontalAlign.Center)
      .backgroundColor('#d5d5d5')
      .justifyContent(FlexAlign.SpaceBetween)
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/pLYN4AVxR7e9VNVa20Yf8w/en-us_image_0000002828548955.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=6CC062181E7CCD0F4285757DAC2C18AE4DCBEF6AF7DE392F141BCC39526B902E)

#### Principles of the expandSafeArea Attribute

- During the layout, UI elements are placed based on the size of the safe area.
- After the layout, the boundary (excluding margin) of the component with **expandSafeArea** set is checked whether it intersects the boundary of the safe area.
- If the component for which **expandSafeArea** is set intersects the boundary of the safe area, the size of the component area is further expanded to cover the non-safe areas such as the status bar and navigation area based on the attributes transferred by **expandSafeArea**.
- In the preceding process, only the component size is changed, and no secondary layout is performed. Therefore, the sizes and positions of subnodes and sibling nodes are not affected.
- The **expandSafeArea** attribute can be set separately for a subnode. The subnode can extend its size to the non-safe area as long as its boundary overlaps with the safe area, and the clip attributes such as **clip** are not set for the parent component.
- If a component has the **expandSafeArea** attribute set, ensure that the component is not configured with a fixed width and height. A fixed percentage is acceptable.
- You can inset a certain amount of space into the safe area of a component using the universal attribute **safeAreaPadding**. The special space serves as both a layout constraint and a safe area for certain built-in components.
  - The space specified by **safeAreaPadding** is located inside the regular padding. The layers of a container, from outermost to innermost, are as follows: **border**, **padding**, **safeAreaPadding**, and content area. In scenarios where the available space within the container is insufficient to accommodate the **safeAreaPadding** after the border and padding have been applied, the space is preferentially allocated to the left and upper **safeAreaPadding**, followed by the right and lower **safeAreaPadding**. Once the size of the **safeAreaPadding** has been established, the remaining space is used as the content area.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/LoL8xnQuQ5mlVt8ULJoB4g/en-us_image_0000002828668879.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BD138315E4F7DAC5581DE76A27D873EC925CED5630D501173113FE59ECCB2F6)
  - Built-in components such as **Navigation**, **List**, **Scroll**, and **Tabs** can use the outer layer or the container's **safeAreaPadding** attribute to expand their clipping area.

#### Background Image and Video Scenario

Set the size of the background image and **Video** component to the size of the safe area and configure the **expandSafeArea** attribute.

When using **expandSafeArea** to extend into safe areas, the **Video** component's content display area does not support expansion.

```
// xxx.ets
@Entry
@Component
struct SafeAreaExample1 {
  build() {
    Stack() {
      Image($r('app.media.bg'))
        .height('100%').width('100%')
        .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.BOTTOM]) // Extend the image component area to the status bar and navigation area.
    }.height('100%').width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/h3s2yW6_T3qFlv1bQTkjdQ/en-us_image_0000002800269000.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADAD3867AF66F928E58123ED51E76A7E23DC89484F91BAAEF4C48095FAC4F0F3)

#### Scrolling Scenario

The **expandSafeArea** attribute on the scroll container takes effect. However, if the parent component is a scroll container, the **expandSafeArea** attribute on child components does not take effect. You can use either of the following methods to implement the immersive effect for child components of a scroll container:

1. Set the same background color for the parent scroll container and the child components, and apply the **expandSafeArea** attribute to the parent scroll container to expand the safe area.
  ```
  // xxx.ets
  @Entry
  @Component
  struct ScrollExample {
    scroller: Scroller = new Scroller()
    private arr: number[] = [1, 2, 3, 4, 5, 6, 7, 8, 9]
  
    build() {
      Stack({ alignContent: Alignment.TopStart }) {
        Scroll(this.scroller) {
          Column() {
            ForEach(this.arr, (item: number) => {
              Stack() {
                Text('Display Content ' + item.toString()).fontSize(30)
              }
              .width('80%').padding(20).borderRadius(15).backgroundColor(Color.White).margin({ top:30, bottom:30 })
            }, (item: string) => item)
          }.width('100%').backgroundColor('rgb(213,213,213)')
        }.backgroundColor('rgb(213,213,213)')
        .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.BOTTOM])
      }.width('100%').height('100%')
      .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.BOTTOM])
    }
  }
  ```
  **Figure 4** Setting expandSafeArea for a scroll container to implement the immersive effect
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/CPYhFXhESb2Xq9ZOFZIdSg/en-us_image_0000002800109060.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=25A3AE99DE0257FDDCBB011B8CC182414D7973CD0BE2C0C9FF43315E647F9C1B)
2. Set the same background color for the parent scroll container and the child components, and set the **clipContent** attribute of the parent scroll container to **ContentClipMode.SAFE_AREA** to extend the content clipping area to the avoid area.
  ```
  // xxx.ets
  @Entry
  @Component
  struct ScrollExample {
    scroller: Scroller = new Scroller()
    private arr: number[] = [1, 2, 3, 4, 5, 6, 7, 8, 9]
  
    build() {
      Stack({ alignContent: Alignment.TopStart }) {
        Scroll(this.scroller) {
          Column() {
            ForEach(this.arr, (item: number) => {
              Stack() {
                Text('Display Content ' + item.toString()).fontSize(30)
              }
              .width('80%').padding(20).borderRadius(15).backgroundColor(Color.White).margin({ top:30, bottom:30 })
            }, (item: string) => item)
          }.width('100%').backgroundColor('rgb(213,213,213)')
        }.backgroundColor('rgb(213,213,213)')
        .clipContent(ContentClipMode.SAFE_AREA)
      }.width('100%').height('100%')
    }
  }
  ```

**Figure 5** Setting clipContent for a scroll container to implement the immersive effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/52TyHFEgSrqn_4jb7a318Q/en-us_image_0000002828548957.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=20290304C4998540A8F032C6FBE54E835A17D6705313323D8F20F2E41D0191D6)

#### Bottom Tab Scenario

The background color of the tab bar must extend to the navigation area (navigation bar is used as an example here). However, the operable elements in the tab bar must be above the navigation area.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/-PuRTni-TNOlu9zvLaXH8A/en-us_image_0000002828668883.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=156A26E684565C9E6D13BC4FA8793B4CB07E22365CDD977E9024C1DB9F5F2D81)

For the tabs at the bottom, the **Navigation** and **Tabs** components implement tab extension by default. Ensure that the bottom boundary of the **Navigation** and **Tabs** components overlaps with the bottom navigation area. If the **expandSafeArea** API is explicitly called, the safe area effect is specified by the **expandSafeArea** parameter.

If a custom tab bar is implemented without using the preceding components, you can set the **expandSafeArea** attribute for the bottom element to extend its background.

**Figure 6** Top and bottom UI elements with and without the expandSafeArea setting

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/TFxX1iyEQ--7jF_VHQr6Sw/en-us_image_0000002800269002.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=99F63D214207ACA6AD1F98F2D2F29A14F32E6715093F0FC6322272BDB79A0CFE)

```
// xxx.ets
@Entry
@Component
struct Example {
  build() {
    Column() {
      Row() {
        Text('Top Content').fontSize(40).textAlign(TextAlign.Center).width('100%')
      }.backgroundColor('#2786d9')
      // Expand the safe area to the top edge (status bar).
      .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP])

      Row() {
        Text('Display Content 2').fontSize(30)
      }.backgroundColor(Color.White).padding(20).borderRadius(15).width('80%')

      Row() {
        Text('Display Content 3').fontSize(30)
      }.backgroundColor(Color.White).padding(20).borderRadius(15).width('80%')

      Row() {
        Text('Display Content 4').fontSize(30)
      }.backgroundColor(Color.White).padding(20).borderRadius(15).width('80%')

      Row() {
        Text('Display Content 5').fontSize(30)
      }.backgroundColor(Color.White).padding(20).borderRadius(15).width('80%')

      Row() {
        Text('Bottom Content').fontSize(40).textAlign(TextAlign.Center).width('100%')
      }.backgroundColor('#96dffa')
      // Expand the safe area to the bottom edge (navigation area).
      .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.BOTTOM])
    }
    .width('100%').height('100%')
    .alignItems(HorizontalAlign.Center)
    .backgroundColor('#d5d5d5')
    .justifyContent(FlexAlign.SpaceBetween)
  }
}
```

#### Image and Text Scenario

If the component on the status bar is different from that on the navigation area, extending the window background color or image could not achieve the immersive effect. In this case, you need to configure the **expandSafeArea** attribute as follows: Set **expandSafeArea([SafeAreaType.SYSTEM],[SafeAreaEdge.TOP])** for the top component. Set **expandSafeArea([SafeAreaType.SYSTEM],[SafeAreaEdge.BOTTOM])** for the bottom component.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/NExvKV0wQiOBIi-cd4dejQ/en-us_image_0000002800109062.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=49D73C044F00C93B5594E4DEBD4719CEA0B0351262F48384287C97FD89CA7077)

```
@Entry
@Component
struct Index {
  build() {
    Swiper() {
      Column() {
        Image($r('app.media.start'))
          .height('50%').width('100%')
          // Expand the image to the status bar.
          .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP])
        Column() {
          Text('HarmonyOS Lesson 1')
            .fontSize(32)
            .margin(30)
          Text ('With a step-by-step learning path, developers regardless of their experience can master the ArkTS declarative development paradigm and experience a simpler and more friendly HarmonyOS application development journey.')
            .fontSize(20).margin(20)
        }.height('50%').width('100%')
        .backgroundColor(Color.White)
        // Expand the background of the text content area to the navigation bar.
        .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.BOTTOM])
      }
    }
    .width('100%')
    .height('100%')
    // Disable the default clip effect of the Swiper component so that subnodes can be drawn outside it.
    .clip(false)
  }
}
```
