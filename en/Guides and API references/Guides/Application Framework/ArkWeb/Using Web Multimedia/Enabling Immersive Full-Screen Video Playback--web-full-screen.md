---
title: "Enabling Immersive Full-Screen Video Playback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-full-screen
fileName: web-full-screen
lang: en
section: "Guides and API references > Guides > Application Framework > ArkWeb > Using Web Multimedia"
updated: "2026-12-02 11:50:01"
---
# Enabling Immersive Full-Screen Video Playback

ArkWeb provides events for entering and exiting the full-screen mode. An application can listen for these events to enter and exit the immersive full-screen mode.

When a video loaded from a third-party H5 page in the **Web** component is played in full screen, the video expands only to the entire **Web** component area and cannot be displayed in system full screen (as shown in Figure 2). To achieve the immersive full-screen video playback effect at the system level (as shown in Figure 3), the app must listen for the event of entering the full-screen mode and adjust the attributes of other components on the UI.

| Figure 1 Exiting the full-screen mode | Figure 2 Non-immersive full-screen mode | Figure 3 Immersive full-screen mode |
| --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/8F4hQTcMQkWj_PutoKwR5w/en-us_image_0000002828669445.png?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=515F96BC7D0EA97620F2A0F66CB2556947925225FCA3862C16F312A19EB68F69) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/OwjSpqAMSFC3PlXgTNg6rQ/en-us_image_0000002800269562.png?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=36402BD0AEE917C68119B955F664FE4BA3EE1D6F818099B0C897E001124798E4) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/JleLB9tOSL6SmCRHY6-jaw/en-us_image_0000002800109626.png?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=909718D4B87936162D10D6B63BF33E1521E059CF66B9CCCE4DDC2B275A839359) |

The **Web** component can listen for the click event of the full-screen button through the [onFullScreenEnter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onfullscreenenter9) and [onFullScreenExit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onfullscreenexit9) callbacks. Specifically, onFullScreenEnter indicates that the **Web** component enters the full-screen mode, and onFullScreenExit indicates that the **Web** component exits the full-screen mode. In these two listening events, you can adjust certain global variables based on the specific service scenario, such as the visibility state of components and the margin attribute of components, to achieve the UI effect of exiting and entering the immersive full-screen mode, as shown in Figure 1 and Figure 3.

The [visibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-visibility#visibility) attribute is a common component attribute provided by ArkUI. You can control the visibility state of a component by setting different values of the component attribute visibility.

```
import { webview } from '@kit.ArkWeb';

@Entry
@Component
struct ShortWebPage {
  controller: webview.WebviewController = new webview.WebviewController();
  CONSTANT_HEIGHT = 100;
  @State marginTop: number = this.CONSTANT_HEIGHT;
  @State isVisible: boolean = true; // Customize the isVisible flag to determine whether to display the component.

  build() {
    Column() {
      Text('TextTextTextText')
        .width('100%')
        .height(this.CONSTANT_HEIGHT)
        .backgroundColor('#e1dede')
        .visibility(this.isVisible ? Visibility.Visible :
          Visibility.None) // When the isVisible flag is true, the component is visible; otherwise, the component is invisible and does not participate in layout or occupy space.
      Web({
        src: $rawfile('FullScreen.html'), // Example website.
        controller: this.controller
      })
        .onFullScreenEnter((event) => {
          console.info('onFullScreenEnter...');
          // When the full screen is displayed, the isVisible flag is false, the component is invisible, not involved in layout, and no placeholder is used for it.
          this.isVisible = false;
        })
        .onFullScreenExit(() => {
          console.info('onFullScreenExit...');
          // When the full screen is exited, the isVisible flag is true, and the component is visible.
          this.isVisible = true;
        })
        .width('100%')
        .height('100%')
        .zIndex(10)
        .zoomAccess(true)
    }.width('100%').height('100%')
  }
}
```

#### FAQs

The following are issues that may occur during full-screen playback.

#### How to Switch Between Portrait and Landscape Orientation When Tapping the Full-Screen Button After the Web Component Loads a Video

**Symptom**

Tapping the full-screen button during video playback enters the immersive full-screen interface, but the screen does not switch to landscape orientation.

**Possible Causes**

Web component full-screen mode only changes the content layout and does not trigger the app window orientation switch.

**Solution**

When the Web component enters full-screen mode, the window's portrait and landscape orientation does not change automatically. You need to use the [onFullScreenEnter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onfullscreenenter9) and [onFullScreenExit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onfullscreenexit9) methods of the Web component to listen for the component entry and exit full-screen mode events.

```
Web({ src:$rawfile("video.html"), controller: this.controller }) // Note: replace it.
  .domStorageAccess(true)
  .expandSafeArea([SafeAreaType.SYSTEM])
  .onFullScreenEnter(() => {
    this.isFullScreen = true;
    this.changeOrientation(true);
  })
  .onFullScreenExit(() => {
    this.isFullScreen = false;
    this.changeOrientation(false);
  })
```

Use the setPreferredOrientation method provided by Window to set the portrait and landscape orientation.

```
// Change the device orientation between portrait and landscape.
private changeOrientation(isLandscape: boolean) {
  // Obtain the context information of the UIAbility instance.
  let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  // Call this API to manually change the device orientation between portrait and landscape.
  window.getLastWindow(context).then((lastWindow) => {
    lastWindow.setPreferredOrientation(isLandscape ? window.Orientation.LANDSCAPE : window.Orientation.PORTRAIT);
  }).catch((err: Error) => {
    console.error(`Failed to obtain the window: ${err.message}.`);
  });
}
```

When customizing the swipe operation, determine whether the current video is in full-screen mode. If it is in full-screen mode, first execute the logic to exit full-screen mode by swiping.

```
 onBackPress(): boolean | void {
    if (this.isFullScreen) {
      this.isFullScreen = false;
      this.changeOrientation(false);
      return true;
    } else {
      this.getUIContext().getRouter().back();
      return true;
    }
  }
```

Complete Sample Code:

```
import { webview } from '@kit.ArkWeb';
import { window } from '@kit.ArkUI';
import { common } from '@kit.AbilityKit';

@Entry
@Component
struct WebVideo {
  controller: webview.WebviewController = new webview.WebviewController();
  @State isFullScreen: boolean = false;

  // Change the device orientation between portrait and landscape.
  private changeOrientation(isLandscape: boolean) {
  // Obtain the context information of the UIAbility instance.
  let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  // Call this API to manually change the device orientation between portrait and landscape.
    window.getLastWindow(context).then((lastWindow) => {
      lastWindow.setPreferredOrientation(isLandscape ? window.Orientation.LANDSCAPE : window.Orientation.PORTRAIT);
    }).catch((err: Error) => {
      console.error(`Failed to obtain the window: ${err.message}.`);
    });
  }

  onBackPress(): boolean | void {
    if (this.isFullScreen) {
      this.isFullScreen = false;
      this.changeOrientation(false);
      return true;
    } else {
      this.getUIContext().getRouter().back();
      return true;
    }
  }

  build() {
    Column() {
      Web({
        src:$rawfile('video.html'), // Replace it.
        controller: this.controller
      })
        .domStorageAccess(true)
        .expandSafeArea([SafeAreaType.SYSTEM])
        .onFullScreenEnter(() => {
          this.isFullScreen = true;
          this.changeOrientation(true);
        })
        .onFullScreenExit(() => {
          this.isFullScreen = false;
          this.changeOrientation(false);
        })
    }
    .height('100%')
    .width('100%')
    .backgroundColor('#000000')
  }
}
```
