---
title: "Landscape/Portrait Mode Switching of Video Apps"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-landscape-and-portrait-development
fileName: bpta-landscape-and-portrait-development
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > Entertainment"
updated: "2026-11-23 13:52:38"
---
# Landscape/Portrait Mode Switching of Video Apps

#### Overview

Landscape/portrait mode switching of video apps refers to the process of switching the playback screen of a video app from portrait mode to landscape mode by using a full-screen button, thereby providing better viewing experience.

Currently, landscape/portrait mode switching of videos is implemented in HarmonyOS apps in the following ways:

- Set the window rotation policy to rotate the entire window.
- Redirect to a page with a different display orientation, with only the child page rotated.

This topic provides the implementation solutions of the preceding methods. You can select either way based on the app experience requirements.

- Implementing Landscape/Portrait Mode Switching Through Window Rotation
- Implementing Landscape/Portrait Mode Switching Through Page Redirection

#### Window Rotation Description

Currently, there are four window rotation modes in HarmonyOS, as shown in the following figures.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/ffhXOrpYSeuBh6ry9tHIJA/en-us_image_0000002824004445.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBC3B7F8DA510E9242C04DF47780AD07EAB888A4054E10A78301DFB62049E9BA)

You can set the window rotation policy in either of the following ways:

- Set the orientation field in the module.json5 file.
- Call the setPreferredOrientation() API of the window manager.

The two methods are used in different scenarios.

- The orientation field in the module.json5 file takes effect when the window starts. It is typically used for scenarios where the app displays in landscape or portrait mode on startup.
- The setPreferredOrientation() API is usually used for scenarios where the display orientation needs to be changed after the app starts.

#### Configuring the orientation Field in the module.json5 File

The **orientation** field is used to configure the window display status when the app starts. If the app needs to be displayed in the default landscape or portrait mode when it starts, you are advised to set this field. For details about the supported parameters, see the **orientation** field of [abilities](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#abilities) in the **module.json5** file.

```
{
  "module": {
    // ...
    "abilities": [
      {
        "name": "EntryAbility",
        // ...
        // Set default window orientation
        "orientation": "portrait",
        // ...
      }
    ],
    // ...
    "requestPermissions": [
      {
        "name": "ohos.permission.ACCELEROMETER"
      }
    ]
  }
}
```

You can configure the **orientation** field based on the default rotation behavior of the app.

- For apps in portrait mode, you are advised to set the default rotation policy to portrait.
- For apps in landscape mode, such as a game app, which is displayed in landscape mode by default when it starts, the following situations may occur:
  - Only the landscape mode is supported. You are advised to set the default rotation policy to landscape.
  - Switching between landscape mode and inverse landscape mode is supported. You are advised to set the default rotation policy to auto_rotation_landscape.
- For apps supporting rotation, you are advised to set the default rotation policy to auto_rotation_restricted.
- For apps in portrait mode on a bar phone or folded screen, and those that are rotatable by default on a tablet or an unfolded screen, you are advised to set the default rotation policy to follow_desktop.

In scenarios where rotation lock needs to be controlled through the Control Panel, you can select a rotation policy field that ends with "restricted." The fields end with this word indicate that the rotation behavior is controlled by the rotation lock in the Control Panel. When the rotation lock is turned on, the window does not rotate with the sensor. When the rotation lock is turned off, the window rotates with the sensor.

For example, in the following app, when the rotation lock in the Control Panel is turned off, the app page is switched with the mobile phone rotation. When the rotation lock is turned on, the app page is not switched. To achieve this effect, set the **orientation** field to **auto_rotation_restricted**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/bv_eASkiS3eNhu-6_iFehA/en-us_image_0000002823964455.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6C25B2FD62F433ED32FFC1A96A61585053D2339883705458BC36D94A8AD7046)

#### Calling the setPreferredOrientation() API of Window Management

For apps that require landscape/portrait mode switching, you can call the [setPreferredOrientation()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setpreferredorientation9) API to set the display orientation. Typical scenarios include video and image apps. The following figure shows the effect of landscape/portrait mode switching of a video app.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/4paW78nkSjOZhiPkW-dARw/en-us_image_0000002823964459.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=398F8DE2719EA57B139003DFFDB8EEAC9DA6170A0237B465BB7D648337AE5576)

By default, such apps are displayed in portrait mode when they start. However, the video playback page can be displayed in landscape mode. You need to ensure that your app allows users to temporarily change the display orientation of the window. When the [setPreferredOrientation()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setpreferredorientation9) API is used to change the window display orientation, the window retains the last set orientation. Even if the page is redirected, the window display orientation does not change.

#### Implementing Landscape/Portrait Mode Switching Through Window Rotation

To implement the landscape/portrait mode switching of an app, you need to consider the following technical aspects:

1. Set the window rotation policy.
2. Listen for window changes.
3. Adapt the layout.

#### Setting the Window Rotation Policy

First, set the rotation policy when the app starts. For details, see [Configuring the orientation Field in the module.json5 File](#section1188593118171). For example, in multi-device development, to meet the different requirements of bar phones and tablets, you can set **orientation** to **follow_desktop**.

On the page where the landscape/portrait mode switching is required, you can call the [setPreferredOrientation()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setpreferredorientation9) API provided by window management to change the window display orientation to **landscape** or **portrait**. For example, the video playback page supports both portrait and landscape modes. You can call this API to switch between the two modes.

When using the **setPreferredOrientation()** API, you are advised to select the specific parameters based on the rotation policy of the app. To set the rotation policy, encapsulate the following methods. The procedure is as follows:

1. Obtain UIAbilityContext using this.getUIContext().getHostContext() and obtain the windowStage instance through context.
2. Obtain the windowClass instance through the windowStage.getMainWindowSync() API, and then call the setPreferredOrientation() API to set the window orientation.

```
@Component
export struct VideoPlayView {
  // ...
  private windowClass: window.Window | undefined;
  private context = this.getUIContext().getHostContext() as common.UIAbilityContext;
  // ...
  aboutToAppear(): void {
    // ...
      this.windowClass = this.context.windowStage.getMainWindowSync();  // Obtains the window instance
    // ...
  }
  // ...

  // Set window orientation.
  setOrientation(orientation: window.Orientation) {
    // Encapsulates the setPreferredOrientation interface
    this.windowClass?.setPreferredOrientation(orientation).then(() => {
      Logger.info(`setWindowOrientation ${orientation} Succeeded`);
    }).catch((err: BusinessError) => {
      let error = err as BusinessError;
      Logger.error(TAG, `setWindowOrientation ${orientation} err, code: ${error.code}, message: ${error.message}`);
    })
  }
  // ...
}
```

For example, during video playback, the landscape/portrait mode needs to be controlled by the rotation orientation of the device, and the landscape mode needs to be set by the user when the rotation lock is turned on. To achieve these effects, the following conditions must be met:

1. The app rotates with the sensor.
2. The app is controlled by the rotation lock in the Control Panel.
3. The app allows users to temporarily set the window orientation, for example, by tapping the full-screen button.

If the preceding conditions are met, you can use the [setPreferredOrientation()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setpreferredorientation9) API of window management to set the enum type of **orientation** to implement rotation. When a user taps the full-screen button, the landscape/portrait mode switching needs to be triggered. If the rotation lock is turned off, the window rotates with the sensor. Therefore, you can use the capabilities of the following enums to temporarily rotate the window and enable it to follow the sensor.

| Name | Value | Description |
| --- | --- | --- |
| USER_ROTATION_PORTRAIT | 13 | Temporarily rotates to portrait mode, and then automatically rotates with the sensor, under the restriction of the rotation lock in the Control Panel. The specific orientations available for rotation are determined by the system. |
| USER_ROTATION_LANDSCAPE | 14 | Temporarily rotates to landscape mode, and then automatically rotates with the sensor, under the restriction of the rotation lock in the Control Panel. The specific orientations available for rotation are determined by the system. |

Generally, the window of the video playback app does not rotate to the reverse portrait mode (determined by the UX requirement). The window can only rotate to the portrait, landscape, and reverse landscape mode. When the full-screen button is tapped, the window rotates to the landscape mode by default and can rotate to the reverse landscape mode with the sensor. The following figure shows the window in portrait and landscape modes.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/UkgBEF7QQeSvLPHzcj-Iuw/en-us_image_0000002824004441.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=B82C694E37A5402C903EA3F99D02E0409A63E08892E9052EE6BBB522D9028AB2)

When a user taps a button to enter or exit the full-screen mode, the corresponding logic processing needs to be triggered. The required orientation states are as follows:

When the landscape mode is set, the display orientation of the corresponding window is set to **USER_ROTATION_LANDSCAPE**, and the window is temporarily rotated to the landscape mode. For example, accessing the playback page switches the window from portrait mode to landscape mode.

```
SymbolGlyph($r('sys.symbol.arrow_up_left_and_arrow_down_right'))
// ...
  .onClick(() => {
    if (WindowUtils.isExpandedOrHalfFolded()) {
      // When the device is folded or half-folded,
      // the playback mode is set to landscape mode, and the window rotation is set to auto-rotate.
      this.isLandscape = true;
      this.setOrientation(window.Orientation.AUTO_ROTATION);
    } else {
      // In a non-expanded state, such as when folded, set the window orientation to landscape.
      this.setOrientation(window.Orientation.USER_ROTATION_LANDSCAPE);
    }
  })
```

When the portrait mode is set, the display orientation of the corresponding window is set to **USER_ROTATION_PORTRAIT**, and the window is temporarily rotated to the portrait mode. For example, exiting the playback page switches the window from landscape mode to portrait mode.

```
Button({ type: ButtonType.Circle }) {
  SymbolGlyph($r('sys.symbol.chevron_backward'))
    .fontColor([$r('sys.color.icon_on_primary')])
    .fontSize($r('sys.float.Title_M'))
}
// ...
.onClick(() => {
  // Exit the current page if not in landscape mode
  if (!this.isLandscape) {
    this.navStack?.pop();
    return;
  }
  // ...
    // Set the window orientation to portrait
    this.setOrientation(window.Orientation.USER_ROTATION_PORTRAIT);
    // ...
})
```

Calling [setPreferredOrientation()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setpreferredorientation9) will change the display orientation of the window. Therefore, if you call this API to rotate the window to landscape mode when entering the video playback page, you also need to call this API to restore the window to portrait mode when exiting the page.

#### Listening for Window Changes

If the sensor changes or the user manually sets the window orientation, the window display and size will change accordingly. In this case, you need to adapt the layout based on the window size.

On the page where the landscape/portrait mode switching is required, call the window.[on('windowSizeChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#onwindowsizechange7) API to listen for the window size change. You are advised to perform this operation in the **aboutToAppear()** function as follows:

```
// Listen for window size changes.
this.windowClass.on('windowSizeChange', (size) => {
  // ...
})
```

Unregister the listener in the **aboutToDisappear()** function.

```
aboutToDisappear(): void {
  // Remove window size listener
  WindowUtils.windowClass.off('windowSizeChange');
}
```

Note that when the app does not rotate with the sensor, if the user manually triggers the **setOrientation()** method to set the window to landscape mode, the window remains in landscape mode even if the smartphone is in the vertical orientation. In this case, the window height and width correspond to the width and height in portrait mode. The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/E1kUexcPS6auOkaZbejqUg/en-us_image_0000002795564404.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=079754F8FD426AC810FC1BCEDA12BD8BDFDE54D1A755EFA91F8F0886CAC19B51)

When the video details page is displayed, listen for the window size changes and adjust the width and height of **XComponent** based on the status changes.

```
// Listen for window size changes.
this.windowClass.on('windowSizeChange', (size) => {
  // Detect screen orientation in the window resize listener
  this.windowHeight = this.getUIContext().px2vp(size.height);
  this.windowWidth = this.getUIContext().px2vp(size.width);
  this.setXComponentSize();
  // ...
})
```

#### Adapting the Layout

For video playback apps, only the playback window needs to support the landscape/portrait mode switching. Therefore, you only need to adapt the video playback components to landscape mode and full-screen mode. You can use the UI status update feature to switch the playback window to the full-screen mode.

Decorate the playback window size with the **@State** decorator and set it to the [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent).

```
@State xComponentWidth: number = 0;
@State xComponentHeight: number = 0;
```

Bind the state variables to the video playback component.

```
XComponent({ id: 'video_player_id', type: XComponentType.SURFACE, controller: this.xComponentController })
  .onLoad(() => {
    // ...
  })
  // Bind the width and height state variables to the XComponent.
  .width(this.xComponentWidth)
  .height(this.xComponentHeight)
```

In the callback for listening for window changes, dynamically adapt **XComponentWidth** and **XComponentHeight** to the layout of the video playback component in landscape and portrait modes. In landscape mode, the width and height of the video playback component must be the same as those of the window, and the video playback component enters the full-screen mode. In portrait mode, the width of the video playback component is the same as that of the window, and the height is the window width multiplied by the ratio of video playback window. The video playback component exits the full-screen mode. The following figure shows the width and height attributes during rotation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/5H3-L_2mSJOYCXXtDJY7aA/en-us_image_0000002824004439.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=34E6B79AE98A2214060D86172C85C8DA6F0DB3D9F9519F1B033A968753E0E634)

When listening for window changes, you can call the [display.getDefaultDisplaySync()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetdefaultdisplaysync9) API to obtain the **display** object of the screen and determine the actual landscape/portrait mode based on the **Orientation** attribute of the **display** object. Then, set the rotation policy based on the landscape/portrait mode and the folding status of the foldable screen. The implementation is as follows:

Note that you are advised to use immersive development for achieving the full-screen video effect. For details about how to implement the immersive effect, see [Immersive Effect Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-develop-apply-immersive-effects).

```
// Listen for window size changes.
this.windowClass.on('windowSizeChange', (size) => {
  // Detect screen orientation in the window resize listener
  this.windowHeight = this.getUIContext().px2vp(size.height);
  this.windowWidth = this.getUIContext().px2vp(size.width);
  this.setXComponentSize();
  let displayClass: display.Display = display.getDefaultDisplaySync();
  let orientation: display.Orientation = displayClass.orientation;

  if (orientation === display.Orientation.LANDSCAPE || orientation === display.Orientation.LANDSCAPE_INVERTED) {
    // Set full-screen playback to true in landscape mode
    this.isLandscape = true;
  } else {
    if (!WindowUtils.isExpandedOrHalfFolded() && !this.isVideoLock) {
      // When not expanded and unlocked, set the fullscreen playback flag to false
      this.isLandscape = false;
      this.setOrientation(window.Orientation.USER_ROTATION_PORTRAIT);
    }
  }
  // Folded mode landscape playback, set to auto-rotate with the sensor
  if (this.isLandscape && WindowUtils.isFolded() && this.isVideoLock) {
    this.setOrientation(window.Orientation.AUTO_ROTATION_LANDSCAPE);
  }
  // Play in full-screen mode and set to rotate automatically according to the sensor
  if (this.isLandscape && WindowUtils.isExpandedOrHalfFolded()) {
    this.setOrientation(window.Orientation.AUTO_ROTATION);
  }
})
```

#### Implementing Screen Lock

Some video apps support screen lock. In full-screen mode, you can hide function buttons and temporarily lock screen rotation to prevent users from touching other operation buttons by mistake. After the screen is locked, the app can switch between landscape mode and reverse landscape mode, but cannot switch from landscape mode to portrait mode. After the screen is unlocked, if the current screen is in portrait mode, the app should be restored to portrait mode. The following figure shows the screen lock function in full-screen mode.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/Gz9rwrK3Qgy63OEA_A5y0A/en-us_image_0000002824004443.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=020BFB71F422AA6BA0C8125B22F0E774D981B5FB852F8642E78D451C9BE60A97)

To implement the preceding functions, you need to consider the following cases:

1. Check the state of rotation lock. If it is enabled, no further action is required.
2. When the screen is locked, set the rotation policy to AUTO_ROTATION_LANDSCAPE, that is, the screen can be switched between landscape mode and reverse landscape mode, which is not controlled by the rotation lock.
3. When the screen is unlocked, the screen can be switched between landscape mode, portrait mode, and reverse landscape mode, which is controlled by the rotation lock.

You can implement the following code based on the preceding inference:

```
Image(this.isVideoLock ? $r('app.media.icon_lock') : $r('app.media.icon_lock_open'))
// ...
  .onClick(() => {
    // Set video lock status
    this.isVideoLock = !this.isVideoLock;
    // ...
    if (this.isVideoLock) {
      // If landscape mode is locked, then set to AUTO_ROTATION_LANDSCAPE.
      this.setOrientation(window.Orientation.AUTO_ROTATION_LANDSCAPE);
    } else {
      // Otherwise, set the window orientation to auto-rotate.
      this.setOrientation(window.Orientation.AUTO_ROTATION);
    }
  })
```

If you need to process the rotation logic of the foldable screen separately, encapsulate the **isExpandedOrHalfFolded()** method to determine whether the current device is in the unfolded state. When the device is in the unfolded state, the rotation logic is not triggered.

```
static isExpandedOrHalfFolded(): boolean {
  let isExpandedOrHalfFolded: boolean = false;
  try {
    isExpandedOrHalfFolded = display.getFoldStatus() === display.FoldStatus.FOLD_STATUS_EXPANDED ||
      display.getFoldStatus() === display.FoldStatus.FOLD_STATUS_HALF_FOLDED
  } catch (err) {
    let error = err as BusinessError;
    Logger.error(TAG, `isExpandedOrHalfFolded err, error code: ${error.code}, error message: ${error.message}`);
  }
  return isExpandedOrHalfFolded;
}
```

To listen for the status of the device control panel, call the [setting.registerKeyObserver()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-settings#settingsregisterkeyobserver11) API, where [general](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-settings#general).ACCELEROMETER_ROTATION_STATUS indicates whether to enable auto-rotation. If the return value is **0**, the rotation lock is enabled. In this case, you do not need to execute the rotation logic in the code for processing the lock function. You can refer to the following code to listen for the status of the device control panel:

```
// Monitor the status of the rotation lock switch in the status bar
settings.registerKeyObserver(this.context, settings.general.ACCELEROMETER_ROTATION_STATUS,
  settings.domainName.DEVICE_SHARED, () => {
    this.orientationLockState =
      settings.getValueSync(this.context, settings.general.ACCELEROMETER_ROTATION_STATUS,
        settings.domainName.DEVICE_SHARED);
  })
```

When the rotation lock in the control panel is disabled, you can use the lock button in the app to perform logical judgment. In the locked state, call the **setOrientation()** method to set the display orientation to **AUTO_ROTATION_LANDSCAPE**. In this case, the screen can be rotated to the landscape mode or reverse landscape mode. After the screen is unlocked, set the display orientation to **AUTO_ROTATION_UNSPECIFIED**. In this case, the screen can be rotated to the landscape mode, portrait mode, or reverse landscape mode.

```
if (this.isVideoLock) {
  // If landscape mode is locked, then set to AUTO_ROTATION_LANDSCAPE.
  this.setOrientation(window.Orientation.AUTO_ROTATION_LANDSCAPE);
} else {
  // Otherwise, set the window orientation to auto-rotate.
  this.setOrientation(window.Orientation.AUTO_ROTATION);
}
```

#### Implementing Landscape/Portrait Mode Switching Through Page Redirection

You can create a portrait-mode page and a landscape-mode page, and implement landscape/portrait mode switching through page-level layered rotation.

#### Implementation Principle of Layered Rotation

In a video app, the final image displayed on the screen can be divided into the video layer (video playback components), UI layer (UI components), and system layer (status bar and navigation bar). Page-level layered rotation refers to the landscape/portrait mode switching through page redirection. During page switching, only the video layer is rotated. The following figure illustrates the implementation principle.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/XjAdDl2mT0WCQHFNEy7Nhw/en-us_image_0000002795404472.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=77322AAD5FAA70D6C464B276212709A38C2F6A4C755F25CD0D3952430BD9F21B)

1. Use the preferredOrientation property of NavDestination to set the display orientation of the page, and use NavPathStack to switch between pages.
2. Use the custom declarative node (BuilderNode) to mount the video playback component and use NodeController to migrate the video node between pages. For details, see Implementing Video Playback Node Migration.
3. Use the custom transition animation callback (customNavContentTransition) of Navigation to configure the custom navigation animation. For details, see Customizing Page Transition Animation.
4. Encapsulate the shared element transition to implement the video rotation effect. During page switching, execute the video rotation animation in the page transition animation callback. For details, see Implementing Video Rotation Animation.

This example implements page transition animations through the [shared element transition](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-shared-element-transition). You can also select a proper [transition animation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-animation-transition) based on the actual scenario.

#### Implementing Video Playback Node Migration

[BuilderNode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-user-defined-arktsnode-buildernode) provides the component pre-building capability. For declarative components (such as **XComponent**) that take a long time to initialize, **BuilderNode** can effectively reduce the initialization time and improve the component loading efficiency. Therefore, you are advised to use **BuilderNode** to mount the video playback component.

To implement continuous video playback on different pages, you can use **NodeContainer** to mount the video playback node and use **NodeController** to remove the video node from the original page and migrate it to the new page. The implementation process is as follows:

1. Use the XComponent component to create a video playback component. The procedure is as follows:
  1. Create an XComponent and an XComponentController object, and bind the controller object to XComponent.
  2. Initialize AVPlayer in the onLoad() event of XComponent and pass the surface ID of the XComponent to implement video playback.
  3. Use the global custom builder function to encapsulate the custom Video component and create the videoBuilder function.
  ```
  @Component
  struct VideoNode {
    @State videoRatio: number = 16 / 9;
    // Create XComponentController object.
    private xComponentController: XComponentController = new XComponentController();
    private player?: AVPlayerUtil;
    private context = this.getUIContext().getHostContext() as common.UIAbilityContext;
    // ...
    build() {
      XComponent({ id: 'video_player_id1', type: XComponentType.SURFACE, controller: this.xComponentController })
        .aspectRatio(this.videoRatio)
        .onLoad(() => {
          try {
            this.player = new AVPlayerUtil(this.context);
            // Bind XComponent to AVPlayer using ID.
            this.player.setSurfaceId(this.xComponentController.getXComponentSurfaceId());
            // Creating an AVPlayer to play video.
            this.player.initPlayer('videoTest.mp4', (ratio: number) => {
              // Set the video width/height ratio to the global state
              AppStorage.setOrCreate('videoRatio', ratio);
            })
          } catch (err) {
            let error = err as BusinessError;
            Logger.error(TAG, `initPlayer err, error code: ${error.code}, error message: ${error.message}`);
          }
        })
    }
  }
  // Build a global video playback component.
  @Builder
  export function videoBuilder() {
    VideoNode()
      .id('myVideoComponent')
  }
  ```
2. Mount the video playback component to BuilderNode and use NodeController to manage custom nodes. The procedure is as follows:
  1. Use wrapBuilder to encapsulate the videoBuilder function.
  2. Call the build() API of BuilderNode to create a component tree.
  3. Return the entity node (FrameNode) of the component tree in the makeNode() callback of NodeController. When the NodeContainer component bound to NodeController is created, the returned node is automatically mounted to the NodeContainer component.
  ```
  export class VideoNodeController extends NodeController {
    private static instance: VideoNodeController;
    private rootNode: BuilderNode<[]> | null = null;
    // Use wrapBuilder to encapsulate the global @Builder
    private wrapBuilder: WrappedBuilder<[]> = wrapBuilder(videoBuilder);
    private isRemove: boolean = false;
    // ...
    // Callback when the NodeContainer bound to the instance is created.
    makeNode(uiContext: UIContext): FrameNode | null {
      Logger.info(TAG, `makeNode`)
      // Whether to remove the node.
      if (this.isRemove) {
        return null;
      }
      if (this.rootNode === null) {
        this.rootNode = new BuilderNode(uiContext);
        // Create a component tree based on the passed wrapBuilder.
        this.rootNode.build(this.wrapBuilder);
      }
      // Returning the entity node of the component tree.
      return this.rootNode.getFrameNode();
    }
    // ...
  }
  ```
3. On the portrait page, bind the NodeController to the NodeContainer.
  ```
  @Component
  export struct DetailPlay {
    // ...
    @State nodeController: VideoNodeController = VideoNodeController.getInstance();
    // ...
    build() {
      NavDestination() {
        Column() {
          RelativeContainer() {
            // Bind the NodeController to the NodeContainer
            NodeContainer(this.nodeController)
            // ...
          }
          // ...
      }
      // Set the page display orientation portrait.
      .preferredOrientation(window.Orientation.PORTRAIT)
      // ...
    }
  }
  ```
  On the landscape-mode page, bind the **NodeController** and **NodeContainer**.
  ```
  @Component
  export struct MyPageLandscape {
    // ...
    // Obtaining the VideoNodeController instance
    @State nodeController: VideoNodeController = VideoNodeController.getInstance();
    // Page display orientation, default is landscape.
    @State displayOrientation: window.Orientation = window.Orientation.LANDSCAPE;
    // ...
    build() {
      NavDestination() {
        Stack() {
          // Bind the NodeController to the NodeContainer
          NodeContainer(this.nodeController)
          // ...
        }
        // ...
      }
      // Set the page display orientation.
      .preferredOrientation(this.displayOrientation)
      // ...
    }
  }
  ```
4. After the page is switched, call the custom method onRemove() of NodeController to remove the video node of the original page.
  ```
  // This method is called when the page transition animation is completed.
  private doFinishTransition(): void {
    // ...
    // Remove the video node from the original page.
    this.nodeController.onRemove();
  }
  ```
  In **onRemove()**, set **isRemove** to **true**, call the [rebuild()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller#rebuild) API to notify the **NodeContainer** component, and mount **null** to the [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) to remove the node. Then, reset the **isRemove** flag to ensure that the node of the new page is generated properly.
  ```
  onRemove(): void {
    Logger.info(TAG, 'onRemove')
    this.isRemove = true;
    // Trigger rebuild when the component is moved out of the node
    this.rebuild();
    this.isRemove = false;
  }
  ```

#### Customizing Page Transition Animation

1. Create the CustomTransition class of Navigation, which is used to register, obtain, and delete the animation callback of a page. This class contains the following methods:
  - getInstance(): Obtains the instance of the animation configuration class and uses the static method to share the instance between pages.
    ```
    static delegate = new CustomTransition();
    // Return the CustomTransition instance.
    static getInstance() {
      return CustomTransition.delegate;
    }
    ```
  - registerNavParam(): Registers the animation callback of the current page when the page is loaded.
    ```
    // Register the transition animation callback of the current page.
    registerNavParam(name: string,
      animationCallback: (operation: boolean, isExit: boolean, transitionProxy: NavigationTransitionProxy) => void,
      timeout: number): void {
      // Overwrite if already exists.
      if (customTransitionMap.has(name)) {
        let param = customTransitionMap.get(name);
        if (param !== undefined) {
          param.animation = animationCallback;
          param.timeout = timeout;
          return;
        }
      }
      // Creating a Transition Animation callback when it does not exist.
      let params: AnimateCallback = { timeout: timeout, animation: animationCallback };
      customTransitionMap.set(name, params);
    }
    ```
  - unRegisterNavParam(): Deletes the animation callback of the current page when the page is uninstalled.
    ```
    // Unregister the transition animation callback of the current page.
    unRegisterNavParam(name: string): void {
      customTransitionMap.delete(name);
    }
    ```
  - getAnimateParam(): Obtains the animation callbacks of the original and new pages in the custom transition animation callback method.
    ```
    // Obtain the transition animation callback.
    getAnimateParam(name: string): AnimateCallback {
      let result: AnimateCallback = {
        animation: customTransitionMap.get(name)?.animation,
        timeout: customTransitionMap.get(name)?.timeout,
      };
      return result;
    }
    ```
2. Implement the custom transition animation callback method in the customNavContentTransition() event of Navigation to customize the navigation transition animation for portrait- and landscape-mode pages. The procedure is as follows:
  1. Check whether the original page and new page exist. If either of them does not exist, undefined is returned, indicating the default animation is executed.
    ```
    // If the parameters related to jumping are not defined, no custom animation will be performed.
    if (!from || !to || !from.name || !to.name || !from.navDestinationId || !to.navDestinationId) {
      return undefined;
    }
    
    // If it is the homepage, no custom animation will be performed.
    if (from.index === -1 || to.index === -1) {
      return undefined;
    }
    
    // Control custom transition routes using the names of from and to.
    if (!isCustomTransitionEnable(from.name, to.name)) {
      return undefined;
    }
    ```
  2. Obtain the animation callback methods of the original and new pages through the getAnimateParam() method implemented by creating the CustomTransition class of Navigation
    ```
    // It is necessary to check whether the transition page has registered an animation
    // in order to decide whether to perform a custom transition.
    let fromParam: AnimateCallback = CustomTransition.getInstance().getAnimateParam(from.navDestinationId);
    let toParam: AnimateCallback = CustomTransition.getInstance().getAnimateParam(to.navDestinationId);
    if (!fromParam.animation || !toParam.animation) {
      return undefined;
    }
    ```
  3. Create a custom transition animation protocol object (NavigationAnimatedTransition) to define the transition animation for the Navigation route redirection.
    ```
      // After all judgments are made, construct customAnimation for the system to call
      // and execute the custom transition animation.
      let customAnimation: NavigationAnimatedTransition = {
        // Transition Completed Callback
        onTransitionEnd: (isSuccess: boolean) => {
          Logger.info(`onTransitionEnd success: ${isSuccess}`)
        },
        // Animation timeout end time
        timeout: 1000,
        // Custom transition animation execution callback.
        // transitionProxy: Custom transition animation delegate object
        transition: (transitionProxy: NavigationTransitionProxy) => {
          Logger.info('customAnimation transition');
          // Run the current page animation
          if (fromParam.animation) {
            fromParam.animation(operation === NavigationOperation.PUSH, true, transitionProxy)
          }
    
          // Execute jump-to-target page animation
          if (toParam.animation) {
            toParam.animation(operation === NavigationOperation.PUSH, false, transitionProxy)
          }
        }
      }
      return customAnimation;
    }
    ```
  4. In the customNavContentTransition() event of the Navigation page, pass the custom transition animation callback method.
    ```
    build() {
      Navigation(this.pageStack) {
        // ...
      }
      // ...
      // Bind custom transition animation.
      .customNavContentTransition(this.customTransition)
    }
    ```
    When the portrait mode is switched to the landscape mode, the **toParam.animation()** animation of the new page is executed. When the landscape mode is switched back to the portrait mode, the **fromParam.animation()** animation of the original page is executed. Therefore, you only need to implement the custom transition animation of the landscape-mode page.
3. Obtain the NavPathStack object in the onReady() event of NavDestination, and register the animation callback of the current page in the onReady() event of the landscape-mode page.
  ```
  build() {
    // ...
    .onReady((ctx: NavDestinationContext) => {
      if (ctx.navDestinationId) {
        this.pageId = ctx.navDestinationId;
        this.stack = ctx.pathStack;
        let param = ctx.pathInfo.param as Record<string, object>
        this.nodeRectInfo = param.nodeRectInfo as RectInfoInPx;
        this.prePageDoFinishTransition = param.DoDefaultTransition as () => void;
        // Register the animation callback of the current page.
        CustomTransition.getInstance().registerNavParam(this.pageId,
          (isPush: boolean, isExit: boolean, transitionProxy: NavigationTransitionProxy) => {
            if (WindowUtils.isExpandedOrHalfFolded()) {
              // Play animation, foldable screen in unfolded state
              this.animationProperties.doAnimationFoldable(this.nodeRectInfo, isPush, isExit, transitionProxy,
                this.prePageDoFinishTransition);
            } else {
              // Perform animation, non-foldable screen expanded state
              this.animationProperties.doAnimation(this.nodeRectInfo, isPush, isExit, transitionProxy,
                this.prePageDoFinishTransition);
            }
          }, 2000);
      }
    })
  }
  ```

#### Implementing Video Rotation Animation

1. Use the animateTo() API to implement rotation animation by setting the width, height, translate, and rotate attributes of the landscape-mode page. For details, see animateTo. The key information is described as follows:
  - nodeInfoPx indicates the size information of the video node transferred from the portrait page, including the distance from the video node to the four edges of the screen and the width and height of the video node.
  - WindowUtils indicates the window size obtained based on the display orientation of the current page. When the landscape mode is switched to the portrait mode, the window size of the landscape-mode page is obtained. In this case, the value of WindowUtils.windowWidthPx is equal to the window height of the portrait-mode page.
  - The value of X indicates the distance between the center point of the video node and the top of the screen in portrait mode on a bar phone. The value of Y indicates the distance between the center point of the video node and the right side of the screen in portrait mode on a bar phone. Based on the difference between the video center points on the portrait- and landscape-mode pages, you can obtain the offsets of the video node on the X axis and Y axis. The following figure shows the effect.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/zkzTc2dDS4Cj1SpltZH4vA/en-us_image_0000002795564406.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=A117B68CD69FA90408E0D5604362AE10949955FCB87FCCEF920BF75F02473E80)
  When switching from the portrait-mode page to the landscape-mode page, calculate the initial values of the animatable attributes, that is, the **width**, **height**, **translateX**, **translateY**, and **rotate** data on the portrait-mode page.
  ```
  // Calculate the center point of the vertical screen
  let notFullCenterX: number = nodeInfoPx.top + nodeInfoPx.height / 2;
  let notFullCenterY: number = WindowUtils.windowWidthPx - (nodeInfoPx.left + nodeInfoPx.width / 2)
  // Calculate the center coordinates after landscape rotation
  let fullCenterX: number = WindowUtils.windowHeightPx / 2;
  let fullCenterY: number = nodeInfoPx.height / 2;
  // Offset position required to calculate the center point
  let initTranslateX: number = notFullCenterX - fullCenterX;
  let initTranslateY: number = notFullCenterY - fullCenterY;
  
  // Set the video width, height, translation, and rotation angle properties before animation.
  this.width = this.uiContext.px2vp(nodeInfoPx.width)
  this.height = this.uiContext.px2vp(nodeInfoPx.height)
  this.translateX = this.uiContext.px2vp(initTranslateX)
  this.translateY = this.uiContext.px2vp(initTranslateY)
  this.rotate = -90;
  
  this.uiContext.animateTo({
    duration: 500,
    curve: Curve.EaseInOut,
    onFinish: () => {
      if (transitionProxy) {
        // Complete transition animation
        transitionProxy.finishTransition();
      }
      AppStorage.setOrCreate('videoBackgroundColor', Color.Black);
    }
  }, () => {
    // Properties after setting the animation
    // Changes to properties in a closure function will trigger animation effects
    this.width = '100%';
    this.height = '100%';
    this.translateX = 0;
    this.translateY = 0;
    this.rotate = 0;
  })
  ```
  When returning to the portrait-mode page from the landscape-mode page, calculate the animatable attribute of the video node in the closure of the [animateTo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#animateto) API. After the animation is complete, remove the video node from the landscape-mode page.
  ```
  let notFullCenterX: number = nodeInfoPx.top + nodeInfoPx.height / 2;
  let notFullCenterY: number = WindowUtils.windowHeightPx - (nodeInfoPx.left + nodeInfoPx.width / 2);
  let fullCenterX: number = WindowUtils.windowWidthPx / 2;
  let fullCenterY: number = nodeInfoPx.height / 2;
  let initTranslateX: number = notFullCenterX - fullCenterX;
  let initTranslateY: number = notFullCenterY - fullCenterY;
  this.uiContext.animateTo({
    duration: 500,
    curve: Curve.EaseInOut,
    onFinish: () => {
      if (transitionProxy) {
        transitionProxy.finishTransition();
      }
      prePageOnFinish();
    }
  }, () => {
    // Changes to properties in a closure function will trigger animation effects
    this.width = this.uiContext!.px2vp(nodeInfoPx.width);
    this.height = this.uiContext!.px2vp(nodeInfoPx.height);
    this.translateX = this.uiContext!.px2vp(initTranslateX);
    this.translateY = this.uiContext!.px2vp(initTranslateY);
    this.rotate = -90;
  })
  ```
2. Execute the video rotation animation in the page transition animation callback method. When the device is fully unfolded or half-folded, execute the doAnimationFoldable() animation. Otherwise, execute the doAnimation() animation.
  ```
  // Register the animation callback of the current page.
  CustomTransition.getInstance().registerNavParam(this.pageId,
    (isPush: boolean, isExit: boolean, transitionProxy: NavigationTransitionProxy) => {
      if (WindowUtils.isExpandedOrHalfFolded()) {
        // Play animation, foldable screen in unfolded state
        this.animationProperties.doAnimationFoldable(this.nodeRectInfo, isPush, isExit, transitionProxy,
          this.prePageDoFinishTransition);
      } else {
        // Perform animation, non-foldable screen expanded state
        this.animationProperties.doAnimation(this.nodeRectInfo, isPush, isExit, transitionProxy,
          this.prePageDoFinishTransition);
      }
    }, 2000);
  ```
  The following figure shows the effect on a bar phone.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/OIrvV3DwSzSHO1LYsPjJUQ/en-us_image_0000002823964457.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=E28022EAADC3AD0CC01E6B4672FCA8B1DA743F614D4609D034849FC1826894AC)
3. Call window.getLastWindow() to obtain the top window object in the app and call on('windowSizeChange') to enable the listening for window size changes. When the folding status of the foldable screen is changed, the width and height of the video node are adjusted accordingly.
  ```
  window.getLastWindow(this.getUIContext().getHostContext()).then((windowClass) => {
    WindowUtils.windowWidthPx = windowClass.getWindowProperties().windowRect.width;
    WindowUtils.windowHeightPx = windowClass.getWindowProperties().windowRect.height;
    this.defaultVideoWidth = this.getUIContext().px2vp(WindowUtils.windowWidthPx);
    this.defaultVideoHeight = this.getUIContext().px2vp(WindowUtils.windowWidthPx / this.videoRatio);
    windowClass.on('windowSizeChange', (data) => {
      // ...
      // Updating the window size during the orientation switching between landscape and portrait modes.
      WindowUtils.windowWidthPx = data.width;
      WindowUtils.windowHeightPx = data.height;
      // Only dynamically change the size of the video component container
      // when the page is displayed, such as when collapsing or expanding.
      if (this.isDetailShow) {
        this.defaultVideoWidth = this.getUIContext().px2vp(data.width);
        this.defaultVideoHeight = this.getUIContext().px2vp(data.width / this.videoRatio);
      }
      // Foldable screen expanded state settings page video width and height
      if (WindowUtils.isExpandedOrHalfFolded() && !this.isDetailShow) {
        this.defaultVideoWidth = this.getUIContext().px2vp(data.width);
        this.defaultVideoHeight = this.getUIContext().px2vp(data.width / this.videoRatio);
        AppStorage.setOrCreate('defaultVideoHeight', this.defaultVideoHeight);
      }
    });
  ```
4. When the folding status of the foldable screen is changed on the landscape-mode page, use the display.on('foldStatusChange') API to listen for the changes and adapt the UI.
  - When the unfolded foldable screen is folded, call the pop() API to return to the portrait-mode page and call the prePageDoFinishTransition() method passed by the portrait-mode page to remove the video node on the landscape-mode page. You can return to the portrait-mode page or set the display orientation to landscape mode based on the actual service scenario.
  - When the folded foldable screen is unfolded, the video is still played in portrait mode. Therefore, set the display orientation to PORTRAIT.
  ```
  // Handling UI adaptation for video playback with collapse and expand functionality
  foldStatusChangeUI() {
    try {
      let beforeFoldedStatus: display.FoldStatus = display.getFoldStatus();
      // Handling UI adaptation for video playback with collapse and expand functionality
      let callback: Callback<display.FoldStatus> = (data: display.FoldStatus) => {
        // Full-screen playback: Expanded / Semi-expanded -> Collapsed detail page playback
        if ((beforeFoldedStatus === display.FoldStatus.FOLD_STATUS_EXPANDED ||
          beforeFoldedStatus === display.FoldStatus.FOLD_STATUS_HALF_FOLDED) &&
          data === display.FoldStatus.FOLD_STATUS_FOLDED) {
          CustomTransition.getInstance().unRegisterNavParam(this.pageId);
          this.stack?.pop(false);
          this.prePageDoFinishTransition();
        }
        // Full-screen playback: collapsed state -> expanded state full playback
        if (beforeFoldedStatus === display.FoldStatus.FOLD_STATUS_HALF_FOLDED &&
          data === display.FoldStatus.FOLD_STATUS_EXPANDED) {
          this.displayOrientation = window.Orientation.PORTRAIT;
        }
        beforeFoldedStatus = data;
      };
      display.on('foldStatusChange', callback);
    } catch (err) {
      let error = err as BusinessError;
      Logger.error(TAG, `on foldStatusChangeUI err, code: ${error.code}, message: ${error.message}`);
    }
  }
  ```
  The following figure shows the effect on a foldable screen.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/5APN0dWPRQ2r47JnCD9nlQ/en-us_image_0000002795404470.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=E69B49D503E7E7D868A10767F2E9C3B5E4DEBD829203D3F40189662690E173F0)

#### Performance Optimization

When the window rotates, the change in screen size triggers a re-layout of the page. To improve the smoothness of landscape/portrait mode switching, you are advised to optimize the performance.

Freezing the custom components

During the landscape/portrait mode switching, the entire window rotates, triggering a re-layout of the page. However, only the playback content may need to be displayed. For other components, you can use the custom component freezing feature to avoid UI updates caused by rotation. For example, the details below the video may be a separate component and does not need to be rotated together with the video component.

```
@Component({ freezeWhenInactive: true })
  // Added custom component freezing function
struct VideoDetailView {
  build() {
    Scroll() {
      // ...
    }
  }
}
```

Using **autoResize** for images

If some oversized images on the rotated page have not been properly cropped, you can set the [autoResize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#autoresize) attribute to crop the images to a proper size for rendering. This attribute sets the component's display area to match the image source size during rendering, which reduces memory usage. For example, if the original image size is 1920 × 1080 px and the display area is 200 × 100 px, the sampling size is reduced to 200 × 100 px during decoding.

```
@Builder
function ImageItem(imageSrc: ResourceStr) {
  Stack({}) {
    Image(imageSrc)
      .width('100%')
      .height('100%')
      .autoResize(true) // Use auto_resize attributes on images
      .borderRadius(8)
      .objectFit(ImageFit.Fill)
      .backgroundColor('#1AFFFFFF')
  }
}
```

Checking time-consuming operations

Check whether the current page has redundant **OnAreaChange** events, **blur**, or **linearGradient** attributes. These attributes are time-consuming. Determine whether to optimize them as required.

#### FAQs

#### How to hide the Tabs bar when a video in the Tabs bar is played in landscape mode?

**Symptom**

Some videos on the home page can be directly played without going to the details page. Currently, the width and height of **XComponent** can be set to rotate the video directly on the home page. However, after the video is played in full screen mode, the **Tabs** bar does not disappear. Instead, it rotates with the page and exists on the page.

**Solution**

When entering full screen, hide the **Tabs** bar; when exiting full screen, display the **Tabs** bar.

```
@Component
struct TabsView {
  @State isLayoutFullScreen: boolean = false

  build() {
    Tabs() {
      // ...
    }
    // Hide the height of the Tabs tab bar by whether the user needs to click to enter the full screen and hide it
    .barHeight(this.isLayoutFullScreen ? 0 : 50)
  }
}
```

#### Sample Code

- Video Landscape/Portrait Mode Switching
