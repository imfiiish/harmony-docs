---
title: "Rotation Transition Animation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rotation-transition-animation
fileName: arkts-rotation-transition-animation
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Animation > Transition Animation"
updated: "2026-12-02 11:51:55"
---
# Rotation Transition Animation

Rotation transition animations are designed to create seamless visual transitions when the screen display orientation changes. There are two approaches to choose from:

[Rotation transition animation with layout switching](#rotation-transition-animation-with-layout-switching): This animation is your go-to solution for an out-of-the-box implementation experience. It can be achieved by simply configuring automatic rotation (or setting the window display orientation) in the **module.json5** file.

[Rotation transition animation with opacity changing](#rotation-transition-animation-with-opacity-changing): This animation adds a touch of sophistication with fade-in and fade-out effects for components during screen rotations. It requires additional setup beyond the **module.json5** configuration, including the preparation of two sets of visuals.

#### Rotation Transition Animation with Layout Switching

The rotation transition animation with layout switching is crafted to synchronize the rotation of windows and application views with the screen's orientation change. It's the system's default offering, making it easy for you to implement without the need for complex configurations. When the screen orientation changes, the system automatically initiates a window rotation animation, resizing the window to fit the new orientation. Your application is then prompted to reconfigure its layout to align with the resized window, creating a layout animation that matches the window's rotation parameters.

This animation is activated once the user rotates the screen.

```
@Entry
@Component
struct RotationTest {
  build() {
    Stack() {
      // Replace $r('app.media.tree') with the actual resource file.
      Image($r('app.media.tree'))
        .position({ x: 0, y: 0 })
        .size({ width: 100, height: 100 })
        .id('image1')
    }
    .backgroundColor(Color.White)
    .size({ width: '100%', height: '100%' })
  }
}
```

Add **"orientation": "auto_rotation"** to the **abilities** list in the **module.json5** file of the project.

```
{
  "orientation": "auto_rotation"
}
```

The rotation transition animation with layout switching ensures a seamless transition of size and position for windows and application views that rotate in synchronization.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/IasvPVpKSZeAmqxB2nmgDg/en-us_image_0000002828669165.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=221AE83D041C7782F547FE1471AF70241086BF5D1000C18C64EFC1F374863E9B)

#### Rotation Transition Animation with Opacity Changing

The rotation transition animation with opacity changing is activated upon changes in the screen display orientation. It applies a default opacity transition to components that are added or removed during the rotation, allowing for an elegant appearance and disappearance of components. This feature listens for window rotation events and switches the visual effects of components within these events. If the root nodes of the disappearing and appearing views have not been set with a transition effect, it will automatically apply a default opacity transition (that is, [TransitionEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-transition-animation-component#transitioneffect10).OPACITY), creating a smooth fade-in and fade-out effect.

```
import { display } from '@kit.ArkUI';

@Entry
@Component
struct RotationTest {

  // Get the screen display orientation obtained by listening to the window's windowSizeChange event.
  @StorageLink('orientation') myOrientation: display.Orientation = display.Orientation.PORTRAIT;

  build() {
    Stack() {

      // Switch the component's visual effect when the screen display orientation changes.
      if (this.myOrientation === display.Orientation.PORTRAIT || this.myOrientation === display.Orientation.PORTRAIT_INVERTED) {
        // Replace $r('app.media.sky') with the actual resource file.
        Image($r('app.media.sky'))
          .size({ width: 100, height: 100 })
          .id('image1')

        // You can also implement opacity changes for rotation transition animations by setting TransitionEffect.OPACITY.
        // .transition(TransitionEffect.OPACITY)
      } else {
        // Replace $r('app.media.tree') with the actual resource file.
        Image($r('app.media.tree'))
          .position({ x: 0, y: 0 })
          .size({ width: 200, height: 200 })
          .id('image2')

        // You can also implement opacity changes for rotation transition animations by setting TransitionEffect.OPACITY.
        // .transition(TransitionEffect.OPACITY)
      }
    }
    .backgroundColor(Color.White)
    .size({ width: '100%', height: '100%' })
  }
}
```

Listen for the **windowSizeChange** event to manage the transitions. For example, you can add processing logic to the [onWindowStageCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onwindowstagecreate) method in the **EntryAbility.ets** file to obtain the display orientation of the screen.

```
import { display, window } from '@kit.ArkUI';
import { hilog } from '@kit.PerformanceAnalysisKit';

const DOMAIN = 0x0000;
const TAG: string = 'EntryAbility';
// ...
  onWindowStageCreate(windowStage: window.WindowStage): void {
    // ...
    hilog.info(DOMAIN, TAG, '%{public}s', 'Ability onWindowStageCreate');
    let mainWindow: window.Window;
    try {
      mainWindow = windowStage.getMainWindowSync();
      let displayClass: display.Display = display.getDefaultDisplaySync();
      AppStorage.setOrCreate('orientation', displayClass.orientation);
      // Listen for the window's windowSizeChange event, which is triggered during screen rotation.
      mainWindow.on('windowSizeChange', (data) => {
        hilog.info(DOMAIN, TAG, 'Succeeded in enabling the listener for window size changes. Data: ' + data);
        let displayClass: display.Display | null = null;
        try {
          displayClass = display.getDefaultDisplaySync();
          hilog.info(DOMAIN, TAG, 'display orientation is ' + displayClass.orientation);
          // Obtain the screen display orientation.
          AppStorage.set('orientation', displayClass.orientation);
        } catch {
          return;
        }
      })
    } catch {
      hilog.error(DOMAIN, TAG, '%{public}s', 'error');
      return;
    }
    // ...

    windowStage.loadContent('pages/Index', (err) => {
      if (err.code) {
        hilog.error(DOMAIN, TAG, 'Failed to load the content. Cause: %{public}s', JSON.stringify(err) ?? '');
        return;
      }
      hilog.info(DOMAIN, TAG, 'Succeeded in loading the content.');
    });
  }

  // ...
```

Add **"orientation": "auto_rotation"** to the **abilities** list in the **module.json5** file of the project.

```
{
  "orientation": "auto_rotation"
}
```

The rotation transition animation with opacity changing manages the transition of size and position for the window and smoothly switches between application views, providing a fade-out effect for the disappearing view and a fade-in effect for the appearing view.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/Z8QkNM9-RG67R36AScTHmg/en-us_image_0000002800269282.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF8A681199FD33E4AEC15C0F8FE5F6F159B66B5F17107B36408FEA90E086934F)
