---
title: "Controlling Window Appearance (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/window-appearance
fileName: window-appearance
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > Window Manager > Other Development Scenarios"
updated: "2026-12-02 11:50:54"
---
# Controlling Window Appearance (ArkTS)

#### When to Use

Window appearance describes the display form and visual effect of a window on the screen. Currently, you can set the window appearance by configuring shaped windows, window shadows, window rounded corners, as well as the window background color.

You can customize the window appearance based on UI design and interaction requirements. For example:

- Display a subwindow or [global floating window](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/global-floating-window-guide) as an irregular-shaped window by setting the window mask.
- Adjust the shadow effect of a subwindow or global floating window by setting the blur radius of the window edge shadow.
- Adjust the edge display effect of a subwindow or global floating window by setting window rounded corners.
- Make the window background consistent with the app page or theme style by setting the window background color.

#### Shaped Window

An irregular-shaped window is a window with a non-rectangular shape, and a mask is used to describe the shape of the irregular-shaped window. Only subwindows and global floating windows can be set as irregular-shaped windows.

You can set the mask of a shaped window through the [setWindowMask()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowmask12) or [setWindowMaskWithAlpha()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowmaskwithalpha) API to define the visible region of the window.

After setting the mask, the window will be displayed according to the mask shape, the [window shadow](#window-shadow) will be disabled, and the corner radius of the window will become **0**.

- Use the [setWindowMask()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowmask12) API to set the mask for a shaped window.
  The mask only supports a two-dimensional array input with integer values of **0** and **1**. The number of rows in the array corresponds to the window height, and the number of columns corresponds to the window width. **0** indicates that the corresponding pixel is transparent and non-interactive, while **1** indicates that the corresponding pixel is opaque and interactive.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/GxkMauEnTtuuRnDNRVjTWg/en-us_image_0000002828549483.png?HW-CC-KV=V1&HW-CC-Date=20261205T130425Z&HW-CC-Expire=31536000000&HW-CC-Sign=3BB94B908B49CE3F47874D61F5BF527C868FCA4CAD3DEB6BC2D9E6E6FD1D0E2C)
- Starting from API version 26.0.0, the [setWindowMaskWithAlpha()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowmaskwithalpha) API is supported for setting the mask of a shaped window.
  The mask supports array input with values in the range [0, 255], where the array length equals the window width multiplied by the window height. An integer value of **0** indicates that the corresponding pixel is transparent and non-interactive, **255** indicates that the corresponding pixel is opaque and interactive, and values between **0** and **255** indicate that the corresponding pixel is partially transparent and interactive. This API offers better performance than [setWindowMask()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowmask12) and is recommended.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/2T0xLTMiSOmGPDfV8F2BhQ/en-us_image_0000002828669411.png?HW-CC-KV=V1&HW-CC-Date=20261205T130425Z&HW-CC-Expire=31536000000&HW-CC-Sign=9AC88BF9CD1ED3767D57945250CF852EF455EFDA3D18C6FF274EE1DC5D917006)

The following takes setting an irregular-shaped window for a subwindow as an example. This example mainly implements the following effects:

1. Tap **Create Sub Window** to create a subwindow.
2. After the subwindow is created, tap **setWindowMask for Sub Window** to set the subwindow mask using the [setWindowMaskWithAlpha()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowmaskwithalpha) API. The subwindow undergoes the following changes:
  - The subwindow becomes a triangle.
  - The shadow and rounded corners of the subwindow disappear.
  - The upper-left part of the subwindow's rectangular area becomes transparent and non-interactive. Tapping the Create Test Window button allows the event to pass through to that button, creating a green test window.

```
import { window } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  // ...
  private windowMaskSub: window.Window | undefined = undefined;

  // ...
  setWindowMask(window: window.Window) {
    let windowMask: Uint8Array = new Uint8Array(this.winWidth * this.winHeight);
    for (let i = 0; i < this.winHeight; i++) {
      for (let k = 0; k < this.winWidth; k++) {
        if ((i + k) < (this.winHeight + this.winWidth) / 2) {
          windowMask[i * this.winWidth + k] = 0;
        } else {
          windowMask[i * this.winWidth + k] = 255;
        }
      }
    }
    window.setWindowMaskWithAlpha(windowMask, this.winWidth, this.winHeight);
  }

  build() {
    Row() {
      Scroll(){
        Column() {
          // ...
          Row() {
            Button('setWindowMask for Sub Window')
              .width('90%')
              .type(ButtonType.Capsule)
              .margin({
                top: 10
              }).fontSize(18)
              .onClick(() => {
                if(this.windowMaskSub) {
                  this.setWindowMask(this.windowMaskSub);
                }
              })
          }
        }
        .width('100%')
      }
    }
    .height('100%')
  }

}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/m7iaqk13R52zlv9oSPhX0g/en-us_image_0000002800269528.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130425Z&HW-CC-Expire=31536000000&HW-CC-Sign=A182009873D46929AEEF3479E58834F652BA95880E9344C591592B919D604CD3)

#### Window Shadow

A window shadow is a projection effect displayed at the window edge, which enhances the sense of depth between the window and the background, creating a visual effect of the window floating above the background.

- You can use the [setWindowShadowRadius()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowshadowradius17) API to set the blur radius of the window edge shadow. This is only supported for subwindows and global floating windows.
  Here, a global floating window is used as an example to set the blur radius of its window shadow.
  ```
  // pages/page1.ets
  import { window } from '@kit.ArkUI';
  
  @Entry
  @Component
  struct SliderDemo {
    // ...
  
    // Set the blur radius of the window edge shadow.
    setShadowRadius(val: number) {
      const floatWindowObj = AppStorage.get<window.Window>('floatWindow');
      floatWindowObj?.setWindowShadowRadius(val);
    }
  
    build() {
      // ...
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/ZTMTE0nNQPeNi2rdqf1G7Q/en-us_image_0000002800109592.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130425Z&HW-CC-Expire=31536000000&HW-CC-Sign=83F3DED99111FB10891AC565203C93F7020488476C467F4A0D8784232AE88087)

#### Setting Window Corner Radius

- You can use the [setWindowCornerRadius()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowcornerradius17) API to set the corner radius of a window. This is only supported for subwindows and global floating windows.
  Here, a global floating window is used as an example to set its window corner radius.
  ```
  // pages/page1.ets
  import { window } from '@kit.ArkUI';
  
  @Entry
  @Component
  struct SliderDemo {
    // ...
  
    // Set the corner radius.
    setCornerRadius(val: number) {
      const floatWindowObj = AppStorage.get<window.Window>('floatWindow');
      floatWindowObj?.setWindowCornerRadius(val);
    }
  
    build() {
      // ...
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/G5o4Vu_UR2-jtiIW-Eod1w/en-us_image_0000002828549485.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130425Z&HW-CC-Expire=31536000000&HW-CC-Sign=E37F2B1E4823120B1EB559878FCAA1CB34E75DE3F60A3262D1AF78E714879237)

#### Window Background Color

The window background color is used to control the background display effect of the window content area or the window container area.

You can choose to set the background color of the app content area or the window container area including the title bar based on business scenarios, to achieve effects such as transparent page backgrounds and unified overall window color schemes.

- You can use the [setWindowBackgroundColor()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowbackgroundcolor9) API to adjust the background color of the window content area, which primarily affects the part of the window that carries UI content. You can pass a case-insensitive hexadecimal RGB or ARGB color to adjust the background color. Starting from API version 18, the [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) type is supported.
- You can use the [setWindowContainerColor()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowcontainercolor20) API to set the background color of the main window container area on PCs, 2-in-1 devcies, or tablets. The window container background color covers the entire window area, including the title bar and content area. If not in the [freeform window](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/window-terminology#freeform-window) state, the effect is equivalent to [setWindowBackgroundColor()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowbackgroundcolor9). This API does not support setting the main window background to transparent when it is not in focus.
- When both [setWindowContainerColor()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowcontainercolor20) and [setWindowBackgroundColor()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowbackgroundcolor9) are used, the content area displays the color set by [setWindowBackgroundColor()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowbackgroundcolor9), while the title bar displays the color set by [setWindowContainerColor()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowcontainercolor20).
- Starting from API version 26.0.0, the [setWindowContainerModalColor()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowcontainermodalcolor) API is supported for setting the background color of the main window container area on PCs or 2-in-1 devices to accommodate different UI design requirements. The background color set through this API applies to the entire window container area, including the title bar and content area. This API supports setting the main window background to transparent when it is not in focus.

- When the [setWindowContainerColor()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowcontainercolor20) or [setWindowContainerModalColor()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowcontainermodalcolor) API is not called to set the window container area background color, the container area background color defaults to following the system color mode: '#FFF0F0F0' in light mode and '#FF1A1A1A' in dark mode.
- The background color can only be set after [loadContent()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#loadcontent9-1) or [setUIContent()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setuicontent9-1) takes effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/y7L31n1kTDSjxHXeoa_yoQ/en-us_image_0000002828669413.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130425Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D4FCB30540B306DC372AC4C586897B993E5413C787C16AC1EFBF715196965B2)

Here, [setWindowBackgroundColor()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowbackgroundcolor9) is used as an example to set the window content area background color:

```
import { ColorMetrics, window } from '@kit.ArkUI';
import { hilog } from '@kit.PerformanceAnalysisKit';

const DOMAIN = 0x0000;

@Entry
@Component
struct Index {
  @StorageLink('mainWindow') mainWindow: window.Window | undefined = undefined;

  @State alpha: number = 0;
  @State red: number = 0;
  @State green: number = 0;
  @State blue: number = 0;
  @State statusText: string = 'Move the sliders to change the current window background color.';
  @State applyModeText: string = 'Current mode: string (#AARRGGBB)';

  // Convert channel values from 0 to 255 into two-digit hexadecimal strings for concatenating #AARRGGBB.
  private toHex(value: number): string {
    return Math.round(value).toString(16).padStart(2, '0').toUpperCase();
  }

  // Generate a hexadecimal string of the current window background color in ARGB order.
  private getColorValue(): string {
    return `#${this.toHex(this.alpha)}${this.toHex(this.red)}${this.toHex(this.green)}${this.toHex(this.blue)}`;
  }
  // ...
  // Set the window background color directly using ColorMetrics.rgba(...).
  private applyByColorMetrics(): void {
    if (!this.mainWindow) {
      this.statusText = 'Current window is unavailable.';
      return;
    }

    try {
      const alpha = Math.round(this.alpha) / 255;
      const colorMetrics = ColorMetrics.rgba(Math.round(this.red), Math.round(this.green),
                            Math.round(this.blue), alpha);
      this.mainWindow.setWindowBackgroundColor(colorMetrics);
      this.applyModeText = 'Current mode: ColorMetrics.rgba(...)';
      this.statusText = `setWindowBackgroundColor(ColorMetrics.rgba(${Math.round(this.red)}, ${Math.round(this.green)}, ${Math.round(this.blue)}, ${alpha.toFixed(2)})) success`;
      hilog.info(DOMAIN, 'backgroundColor', this.statusText);
    } catch (err) {
      this.statusText = `setWindowBackgroundColor by ColorMetrics failed: ${JSON.stringify(err)}`;
      hilog.error(DOMAIN, 'backgroundColor', this.statusText);
    }
  }

  // ...
}
```
