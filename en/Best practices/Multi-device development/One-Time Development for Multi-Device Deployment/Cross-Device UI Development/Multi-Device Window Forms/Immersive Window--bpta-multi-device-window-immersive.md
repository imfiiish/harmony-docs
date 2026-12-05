---
title: "Immersive Window"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive
fileName: bpta-multi-device-window-immersive
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device UI Development > Multi-Device Window Forms"
updated: "2026-11-23 13:50:44"
---
# Immersive Window

#### Overview

The immersive mode is a design mode that reduces interference from irrelevant elements to make the app UI more focused on content display, thereby improving user experience. A full-screen app window typically consists of the following UI elements: [status bar](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/status-bar-0000001776775568), app UI, and bottom [navigation bar](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/navigation-0000001957075737). The status bar and navigation bar are called avoid areas in immersive mode, and the areas outside the avoid areas are called safe areas (as shown in the following figure). To develop an immersive page, you can extend the app page to the status bar and navigation bar to achieve the following purposes:

- Visual consistency: The color tone of the app page is consistent with that of the avoid areas (status bar and navigation bar), avoiding UI fragmentation and providing better visual experience.
- Layout extension: The visible area of the screen is fully utilized to extend the page content to the status bar and navigation bar (that is, the avoid areas outside the safe area), obtaining a larger layout space.
- Immersive experience: System elements are hidden in scenarios such as games and videos to provide an immersive full-screen experience.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/jRYeKT3OQCOF2-bG3UTzaw/en-us_image_0000002824004225.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6101C64C1DF17F2E8295360370FA96B3C098EB5FF0EA886DB6A1BEBD516ACFB1)

This topic describes the immersive development principles and implementation schemes, and provides solutions to adaptation problems in common immersive page development scenarios.

- Extension of the Top or Bottom Background
- Notch Avoidance
- Immersive Title Bar in the Freeform Window

#### How to Implement

The implementation of the immersive window is based on the following factors:

1. Immersive effect: Use specific methods, attributes, or APIs to extend pages beyond the safe area or title bar to the target area.
  The immersive effect of a page can be implemented at the window and component levels.
  - Window level: App-level global immersion, which takes effect on all pages.
  - Component level: The immersive effect takes effect on the current component. You can configure the immersive effect for multiple components on a single page.
2. Avoidance: Prevent page content from being blocked or conflicting with the system information (such as battery level and time), interaction features (such as navigation bar gestures), or window control keys (such as close and minimize) in the avoid areas.

#### Implementing the Immersive Effect

- Solution 1: Setting an immersive background for the component (component level)
  When a component overlaps the avoid area, set the [background()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#background10) attribute of the component to extend the component background to the avoid area while keeping the page layout in the safe area.
  The **background()** API is a component-level API. Different background colors can be set for different components and extended to the corresponding avoid area. For example, the red background can be set for the top component and extended to the top status bar, and the blue background can be set for the bottom component and extended to the bottom navigation bar. If the background color of the page is unified, you can set the **background()** attribute of the outermost parent component to implement the immersive effect of the page.
  In this solution, you only need to set the code attribute once to implement the immersive effect of the same component in different window modes and directions. However, the UI elements are only extended and cannot be independently arranged in the status bar and navigation bar. When the page supports scrolling, the scrolling area cannot be extended to the status bar and navigation bar.
  | Original Layout (Using backgroundColor()) | Immersive Component Background |
  | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/jnPqOrDRTcmmf-ag5Xq2iQ/en-us_image_0000002795564182.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=467F5BFDFD33547AE77572CDDA594AB5C14C2CFA9E83E2D55B44DACD062777D2) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/4niYZ03hR3mEaWxu4iXkuA/en-us_image_0000002795404254.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A786A801B7046C045CE3383ACB201FCCD60F72DC012FDE0D01855839C7135BC3) |
  [backgroundColor()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor): The background color is confined within the safe area.
  [background()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#background10): The background color extends to the top status bar and bottom navigation bar.
- Solution 2: Setting an immersive page for the component (component level)
  By setting [ignoreLayoutSafeArea()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area#ignorelayoutsafearea20) and setting the height to **LayoutPolicy.matchParent** to adapt to the parent component, the page background and layout extend to the top status bar and bottom navigation bar. This is a component-level solution and needs to be configured for each page separately. When the page content conflicts with the safe area, you need to manually avoid the conflict.
  | Original Layout | Immersive Component Page |
  | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/A3zTYi2cSlepWZmc_dW-Qg/en-us_image_0000002795404248.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF487557877507A8EC0F070DAB045951757EF3D96A170C7D0508937A79778260) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/gqkfZNzGTDavRc2efXw1Dw/en-us_image_0000002795404244.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA28E70A1D1F852D478CC9B3E74C2650DB7AEE8E4B64264B3E633FB00BC25F68) |
- Solution 3: Extending the safe area (component-level)
  Set the [expandSafeArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area#expandsafearea) attribute of the component to extend the safe area of the component to the status bar or navigation bar while keeping the child components in the safe area. You can specify the safe area type ([SafeAreaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area#safeareatype)) and extension direction ([SafeAreaEdge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area#safeareaedge)). For details about the solution, see [Component Safe Area Scheme](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-develop-apply-immersive-effects#component-safe-area-scheme).
  | Original Layout | Extension to Status Bar and Navigation Bar | Extension to Status Bar Only | Extension to Navigation Bar Only |
  | --- | --- | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/cSoVmQbgSdKDoBJmqn0CrQ/en-us_image_0000002795564198.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1FEC199C7374841D1133FAEDFF7C5AC96C70D711B6B4DFBB0827BDD515342481) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/7U-bPOvQQISSslcfGn-mPg/en-us_image_0000002823964251.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EC072C28C986A5D4A96B183DA6998A2EA130FC7126900D2FBE82DC612A6B8A3) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/vUfYVcNTTZaW56-zhxktmA/en-us_image_0000002824004229.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=CEA1623D9530BBE8B4E60C8BB21BFA45D8325CED0A27C9C62E631242CF9674CF) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/GGGdsLIqR9q1UnKggr_LEA/en-us_image_0000002795404242.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD1C11B5B70228482302F082E8037CFDD2809160F3D59E2E2786FCBDA0E8A4A9) |
  - Boundary overlapping requirements: The component must overlap the safe area boundary (for example, the top component must be close to the top of the screen).
  - Component size restrictions: When the expandSafeArea attribute is set for component drawing extension, the component cannot have a fixed width and height (except for percentage).
  - Scrollable container restriction: When the parent container is a scrollable container, setting the expandSafeArea attribute does not take effect.
- Solution 4: Setting the immersive window display (window-level)
  Call the [setWindowLayoutFullScreen()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowlayoutfullscreen9) API to set the window to the immersive layout. The page layout is extended from the safe area to the entire window (including the status bar and navigation bar). The layout extension effect is the same as that of [immersive component page](#table11224183514210).
  This is a window-level solution. When the immersive layout takes effect, the full-screen mode is enabled for all pages. You need to avoid non-safe areas on each page.

The following table compares the solutions.

| Item | Immersive Component Background | Immersive Component Page | Safe Area Extension | Immersive Window Display |
| --- | --- | --- | --- | --- |
| Level | Component | Component | Component | Window |
| Description | Only the background extends to the avoid area. The content is in the safe area by default. | Both the background and content extend to the avoid area. | Only the background extends to the avoid area. The content is in the safe area by default. The system safe area type and extension direction can be specified. | The layouts of all pages extend to the full screen, and automatic avoidance is not performed. |
| Usage scenario | Only the page background should be immersive. | The component content needs to completely cover the screen. | The extension area type needs to be specified for partial extension. | All pages of the app need to be immersive. |
| Advantage | Easy to use and understand. One-time configuration can adapt to different window modes and directions. Extension of multiple components with different backgrounds is supported. | Easy to use and understand. One-time configuration can adapt to different window modes and directions. | Different safe areas can be extended. Child components are still deployed in the safe area, and no additional avoidance processing is required. | Globally effective, with centralized adaptation logic. |
| Disadvantage | The scrolling content cannot extend to the avoid area. Separate configuration is required for each page. | The content is prone to conflict with the elements in the avoid area, and manual processing is required. Separate configuration is required for each page. | The scrolling content cannot extend to the avoid area. The parameters are complex and hard to understand. | You need to manually calculate the height of the avoid area and process all content avoidance. |

The immersive effect of a window is implemented by different pages, and the immersive effect of a page is implemented by the combination of immersive policies of different components. To implement the immersive effect of an app, you are advised to configure different immersive policies for each page through the component-level solution.

#### Avoidance Processing

The avoid area may contain content (such as the battery level and time in the status bar) or gesture interaction (such as tapping or swiping up on the navigation bar). After the immersive effect of the app page is implemented, UI elements in the avoid area may be blocked, or visual or interaction conflicts may occur. In this case, you can select a proper method to adapt to different scenarios.

- Use the Window.setWindowSystemBarEnable() or Window.setSpecificSystemBarEnabled() method to set the visibility of the status bar and navigation bar.
  | Displaying the Status Bar and Navigation Bar | Hiding the Status Bar and Navigation Bar |
  | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/VfpA-hy5RBKOXDdLgHIzqA/en-us_image_0000002823964239.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3D9C5CE02BE026BF4041E9FE0030B8C701A449695F6F3BBE01C19157A4E70E4) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/BDpE38i1RQynobtZ7IaaVQ/en-us_image_0000002795564190.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7CDD08D2749E2D6361D811F7112B5A712A6FE74861081D438F407D62D2DB0110) |
- Use the Window.getWindowAvoidArea() method to obtain the height of the avoid area and set the top and bottom padding of the app page to avoid the status bar and navigation bar.
  | Before Avoidance | After Avoidance |
  | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/X-04_5EITUaTRzm4QGpBAg/en-us_image_0000002795404262.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D8AD76B4991FE00ED71912AB70338DFCDF7336EBD658B71263B153586FA5F55) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/qKLWMlv3TS2T8Y4VjtVlrw/en-us_image_0000002795564188.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A2E698985DCE088F18D56E87B9D3DF95814E3F60E8F9662FF70814E0B3F05E9) |
- Use on('avoidAreaChange') to dynamically listen for the avoid area changes.
  - Use AvoidAreaType.TYPE_SYSTEM to obtain the status bar information.
  - Use AvoidAreaType.TYPE_NAVIGATION_INDICATOR to obtain the bottom navigation bar information.
  - Use AvoidAreaType.TYPE_CUTOUT to obtain the cutout area information.

#### Immersive Title Bar in the Freeform Window

In freeform window on PCs, tablets, and Mate XTs devices, you can set the title bar of an app window to be invisible to extend the app page to the title bar, implementing immersive display of the window. The component-level solution does not apply to the title bar of the freeform window. You need to customize the solution.

The title bar of a freeform window contains the app icon, app name, and three buttons (full screen/restore, minimize, and close). You can set the title bar to invisible to hide the app icon and app name, and retain the three buttons to implement the immersive window effect.

- Call setWindowDecorVisible(false) to hide the title bar and display only the three buttons in the upper-right corner. In this case, the app page is extended to the title bar area.
- Call setWindowDecorHeight() to set the height of the title bar and control the display of the three buttons in the upper-right corner.
- Call setDecorButtonStyle() to set the color, size, spacing, and corner radius of the buttons in the upper right corner.
- Call getTitleButtonRect() to obtain the position and size of the three buttons on the title bar, which are used to avoid page layout conflicts in different scenarios.
- Call on('windowTitleButtonRectChange') to register a listener for the size change of the three buttons in the upper right corner.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/ee9s-_wbSbqRM9qwi9VV1Q/en-us_image_0000002824004231.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=03729C87D8123D56253FDBC27025507F889820501543D0812035326216FC43B0)

#### Extension of the Top or Bottom Background

#### When to Use

The page background needs to be extended to the status bar and navigation bar, and the page content is displayed in the safe area.

| Full Screen | Split Screen | Floating Window |
| --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/1QbdCZxURjiP0EmrRKM3UQ/en-us_image_0000002824004237.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FA4435D4E755C8AB45A51F9DFB9F7F173FBAA742C5FFFD721A51C49920ED705) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/UL-bcYhcTqaLNC0np3_8yw/en-us_image_0000002823964243.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D9B0423A5A00AFC5E06362C904C25153F68D080BEC374D4E18A8B7A2DF886C4) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/xdIWGEvXR2GDjx7wzc-BUw/en-us_image_0000002823964233.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C7A82FAF8E0F1B33F0878D97E1DD791ACE7406C97BF232F0DC6F1DDC8449909) |

#### How to Develop

1. Solution 1: Setting an immersive background for the component
  Set [background()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#background10) for the component to extend the background. The content is automatically retained in the safe area and adapts to the avoid area changes in different window modes and directions.
  ```
  Column() {
    // ...
  }
  // Add a background for the component to achieve immersive background effect
  .background('#F1F3F5')
  ```
2. Solution 2: Setting an immersive page and avoid area for the component
  - Call ignoreLayoutSafeArea() and set the height to LayoutPolicy.matchParent to adapt to the parent component, and extend the page to the avoid area.
    ```
    Column() {
      // ...
    }
    // Expands the layout safe area of a component.
    .ignoreLayoutSafeArea()
    .height(LayoutPolicy.matchParent)
    ```
  - Call Window.getWindowAvoidArea() to obtain the heights of the status bar and navigation bar and record the heights using the status variable avoidSystem.
    ```
    // Get the avoid area.
    this.mainWindowInfo.avoidSystem = this.mainWindow.getWindowAvoidArea(window.AvoidAreaType.TYPE_SYSTEM);
    ```
  - Use the on('avoidAreaChange') event to listen for the avoid area changes and update the status variable avoidSystem in the listener callback.
    ```
    public onAvoidAreaChange: (avoidOptions: window.AvoidAreaOptions) => void =
      (avoidOptions: window.AvoidAreaOptions) => {
        if (avoidOptions.type === window.AvoidAreaType.TYPE_SYSTEM) {
          // Default area of the system.
          this.mainWindowInfo.avoidSystem = avoidOptions.area;
        } else if (avoidOptions.type === window.AvoidAreaType.TYPE_CUTOUT) {
          // Cutout area.
          this.mainWindowInfo.avoidCutout = avoidOptions.area;
          this.updateAvoidPadding(avoidOptions.area);
        } else if (avoidOptions.type === window.AvoidAreaType.TYPE_SYSTEM_GESTURE) {
          // Side return gesture area.
          this.mainWindowInfo.avoidSystemGesture = avoidOptions.area;
        } else if (avoidOptions.type === window.AvoidAreaType.TYPE_KEYBOARD) {
          // Fixed soft keyboard area.
          this.mainWindowInfo.avoidKeyboard = avoidOptions.area;
        } else if (avoidOptions.type === window.AvoidAreaType.TYPE_NAVIGATION_INDICATOR) {
          // Bottom navigation bar.
          this.mainWindowInfo.avoidNavigationIndicator = avoidOptions.area;
        }
      };
    ```
  - Set the top and bottom padding of the component to the heights of the status bar and navigation bar respectively so that the content is displayed only in the safe area.
    ```
    Column() {
      // ...
    }
    // ...
    // Set the top and bottom padding to avoid status bar and navigation bar.
    .padding({
      top: this.windowUtil?.mainWindowInfo.avoidSystem?.topRect.height + 'px',
      bottom: this.windowUtil?.mainWindowInfo.avoidNavigationIndicator?.bottomRect.height + 'px'
    })
    ```
  You are advised to use the preceding two solutions, which are easier to understand and implement than the immersive window display and safe area extension solutions. In addition, the two solutions automatically adapt to different window modes and directions.

#### Notch Avoidance

#### When to Use

In scenarios where the visible area of the screen needs to be fully utilized, to display important information or operation buttons on the status bar, you need to not only hide the original status bar and navigation bar, but also avoid the cutout area. In this case, you can make the background fully immersive and avoid the cutout area in the content area.

In the following scenarios, the cutout area size may change. Therefore, you need to listen for the avoid area height and other changes to ensure that the UI layout is adjusted timely.

- Window mode switching (full-screen, floating window, split-screen, etc.)
- Device rotation
- Foldable device status switching (unfolded/folded)

The following figures show the device rotation effect.

| Portrait with Top Notch | Landscape with Left Notch | Portrait with Bottom Notch | Inverted Landscape with Right Notch |
| --- | --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/4qAQ4kCaS6aPoXpzIazDCw/en-us_image_0000002795564192.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=BEA5B89A61E29F2C96960F0683ACF9CACBE0199BD507720E2E97E68E8E5D7BD0) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/VeWu-klnS5K-fpqjGCVL8Q/en-us_image_0000002795404260.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A04FB53D4FC82DFEB18C9FA7C396947700B110685FB137CF590B93F91D57CF1D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/2PGW09uWSKCzxg02vdvmuw/en-us_image_0000002824004221.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B1F1CB1C8EE0B2100524AD71BFEE41A8E46ACEC8E88F82AB006B846304AEAAC) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/27df-1A-TwK-ue-vk7M2lw/en-us_image_0000002824004215.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E895CC175F410FFC190CB71112BF1A99B8232722E8F0EB8BAF7D24C182570B0) |

#### How to Develop

1. Use ignoreLayoutSafeArea() and height(LayoutPolicy.matchParent) to implement an immersive page.
  ```
  Column() {
    // ...
  }
  // Expands the layout safe area of a component.
  .ignoreLayoutSafeArea()
  .height(LayoutPolicy.matchParent)
  ```
2. Use setWindowSystemBarEnable() to hide the status bar and navigation bar.
  ```
  // Hide the status bar and navigation bar.
  this.mainWindow.setWindowSystemBarEnable([]).catch((error: BusinessError) => {
    let err = error as BusinessError;
    hilog.error(0x0000, 'testLog', `setWindowSystemBarEnable failed. Code:${err.code}, message:${err.message}`);
  });
  ```
3. Use on('avoidAreaChange') to dynamically listen for the avoid area change, and obtain the cutout area information using AvoidAreaType.TYPE_CUTOUT.
  ```
  public onAvoidAreaChange: (avoidOptions: window.AvoidAreaOptions) => void =
    (avoidOptions: window.AvoidAreaOptions) => {
      if (avoidOptions.type === window.AvoidAreaType.TYPE_SYSTEM) {
        // Default area of the system.
        this.mainWindowInfo.avoidSystem = avoidOptions.area;
      } else if (avoidOptions.type === window.AvoidAreaType.TYPE_CUTOUT) {
        // Cutout area.
        this.mainWindowInfo.avoidCutout = avoidOptions.area;
        this.updateAvoidPadding(avoidOptions.area);
      } else if (avoidOptions.type === window.AvoidAreaType.TYPE_SYSTEM_GESTURE) {
        // Side return gesture area.
        this.mainWindowInfo.avoidSystemGesture = avoidOptions.area;
      } else if (avoidOptions.type === window.AvoidAreaType.TYPE_KEYBOARD) {
        // Fixed soft keyboard area.
        this.mainWindowInfo.avoidKeyboard = avoidOptions.area;
      } else if (avoidOptions.type === window.AvoidAreaType.TYPE_NAVIGATION_INDICATOR) {
        // Bottom navigation bar.
        this.mainWindowInfo.avoidNavigationIndicator = avoidOptions.area;
      }
    };
  ```
4. Determine the avoidance direction based on the position of the cutout area and record the direction in the status variable avoidAreaPadding.
  - If the cutout area is at the top, the top avoid distance is calculated as follows: Distance between the cutout area and the top edge of the screen + Height of the cutout area.
  - If the cutout area is on the left, the left avoid distance is calculated as follows: Distance between the cutout area and the left edge of the screen + Width of the cutout area.
  - If the cutout area is on the right, the right avoid distance is calculated as follows: Screen width – Distance between the cutout area and the left edge of the screen.
  - If the cutout area is at the bottom, the bottom avoid distance is calculated as follows: Screen height – Distance between the cutout area and the top edge of the screen.
  ```
  updateAvoidPadding(area: window.AvoidArea) {
    const avoidAreaPadding: Padding = {};
    try {
      // Top cutout area: set top padding.
      if (area.topRect.height > 0) {
        avoidAreaPadding.top = this.uiContext?.px2vp(area.topRect.height + area.topRect.top);
      }
      // Left cutout area: set left padding.
      if (area.leftRect.width > 0) {
        avoidAreaPadding.left = this.uiContext?.px2vp(area.leftRect.left + area.leftRect.width);
      }
      // Right cutout area: set right padding.
      if (area.rightRect.width > 0) {
        avoidAreaPadding.right = this.uiContext?.px2vp(display.getDefaultDisplaySync().width - area.rightRect.left);
      }
      // Bottom cutout area: set bottom padding.
      if (area.bottomRect.height > 0) {
        avoidAreaPadding.bottom = this.uiContext?.px2vp(display.getDefaultDisplaySync().height - area.bottomRect.top);
      }
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'TestLog', `Failed to set avoid padding. Code: ${err.code}, message: ${err.message}`);
    }
    this.mainWindowInfo.avoidAreaPadding = avoidAreaPadding;
  }
  ```
5. Set the padding of the component for avoidance.
  ```
  Column() {
    // ...
  }
  // ...
  // Set paddings to avoid notch.
  .padding(this.mainWindowInfo?.avoidAreaPadding)
  ```

#### Immersive Title Bar in the Freeform Window

#### When to Use

In a freeform window, you need to hide the default title bar and reserve the close, minimize, and maximize buttons so that the page can extend to the original title bar.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/1O8IpViXQP6iZcPHQ2Hy2Q/en-us_image_0000002823964249.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3E7D43B2AACB20D1C352E34C6B89F8A583F73220A6A6EF07C02A186DAF76E93)

#### How to Develop

1. Call setWindowDecorVisible(false) to hide the title bar and reserve the three buttons in the upper right corner.
  ```
  this.mainWindow.setWindowDecorVisible(false);
  ```
2. Call setWindowDecorHeight() to set the height of the title bar and control the display of the three buttons in the upper-right corner.
  ```
  this.mainWindow.setWindowDecorHeight(56);
  ```
3. Call setDecorButtonStyle() to set the size of the buttons in the upper right corner to be the same as that of the icon on the top of the page.
  ```
  this.mainWindow.setDecorButtonStyle({ buttonIconSize: 24 });
  ```
4. Call on('windowTitleButtonRectChange') to register a listener for the size change of the three buttons in the upper right corner for page layout avoidance.
  ```
  public onWindowButtonRectChange: (titleButtonRect: window.TitleButtonRect) => void =
    (titleButtonRect: window.TitleButtonRect) => {
      // Update the rectangle information of the title bar button.
      this.mainWindowInfo.titleButtonRect = titleButtonRect;
    }
  ```
5. Use the padding for layout avoidance.
  ```
  Column() {
    // ...
  }
  .padding({
    right: this.mainWindowInfo.isImmersive === ImmersiveType.IMMERSIVE ? this.mainWindowInfo.titleButtonRect?.width :
      0
  })
  ```

#### Sample Code

[Immersive Effect](https://gitcode.com/harmonyos_samples/Immersive)
