---
title: "Soft Keyboard Layout Adaptation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-keyboard-layout-adapt
fileName: bpta-keyboard-layout-adapt
lang: en
section: "Best practices > Feature development > Application Framework > Input Method"
updated: "2026-11-23 13:48:48"
---
# Soft Keyboard Layout Adaptation

#### Overview

The soft keyboard is an important way for users to interact with the system, but its appearance and dismissal can disrupt UI element positioning, leading to the following common adaptation issues:

- Important information being blocked. When the soft keyboard pops up, the text box or other important UI elements may be blocked by the keyboard. As a result, users cannot view or access them.
- Layout misplacement. The content may be lifted improperly when the soft keyboard pops up, affecting user experience.
- Over-lifted dialog boxes. The dialog box is lifted by the soft keyboard, resulting in poor user experience.

This article describes the following knowledge to help you understand the control of soft keyboard pop-up and dismissal, avoidance mechanisms, and solutions to common soft keyboard issues.

#### Soft Keyboard Pop-up, Dismissal, and Listening Mechanisms

When a user taps a text box, the soft keyboard is displayed by default. In certain scenarios, you need to control the pop-up and dismissal of the soft keyboard, for example, dismissing the soft keyboard when a user taps a blank area or automatically focusing the text box when a user accesses a page. You also need to adjust the page layout based on the soft keyboard status and height.

#### Actively Focusing the Text Box and Popping Up the Soft Keyboard

When accessing a page, a user expects that the text box on the page can be actively focused and the soft keyboard pops up automatically for information input. For example, when a user taps the search box on the app home page to access the search page, the soft keyboard pops up, as shown in the figure below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/g80yLZRWQQSi77qwGRrPHQ/en-us_image_0000002823965547.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=EDF196DFC4661472DAA339D46528D11E3EBA5A156AF30D0B9A84BDA0E99115E8)

You can implement this by setting **defaultFocus** of the text box to **true**.

```
TextInput()
  .defaultFocus(true)
```

#### Popping up the Soft Keyboard with Code

You can use the [requestFocus()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-focuscontroller#requestfocus12) method of **FocusController** to move the focus to the corresponding entity node on the component tree based on the component ID and display the soft keyboard. For example, when the emoji panel is switched to text input, the system soft keyboard is displayed upon taps on the emoji icon.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/RBmuClQMT8W7dIYdpsNZig/en-us_image_0000002823965559.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=43411E434FB9D17B1998896471B3A003D940F180FDA2565B63213EBB34A40A9F)

The sample code is as follows:

```
TextInput({ placeholder: 'Please enter a contact name' })
  .id('input1')

Button('login')
  .onClick(() => {
    this.getUIContext().getFocusController().requestFocus('input1');
  })
```

Before calling **requestFocus**, ensure that the **TextInput** component has been mounted. Do not call **requestFocus** when the component is not created.

#### Dismissing the Soft Keyboard with Code

Call the [clearFocus()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-focuscontroller#clearfocus12) method of **FocusController** to dismiss the soft keyboard. For example, when a user taps the **Search** button, the soft keyboard is hidden, as shown in the figure below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/s7Jv9AuHTFSKDR6gtQ0PVA/en-us_image_0000002824005529.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=771A3A81FA6620871C81BCEB88350B4BEDD2B30DF7495CA3D50C76745B8BB958)

The sample code is as follows:

```
Button('Search')
  .onClick(() => {
    this.getUIContext().getFocusController().clearFocus();
  })
```

You can also dismiss the keyboard using [stopEditing()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#stopediting10), which requires binding the text box to a **TextInputController**. However, this becomes cumbersome with multiple text boxes, as each would need its own **TextInputController**. In this case, you are advised to remove the focus via **clearFocus()**.

```
@Component
struct StopEditingCpt {
  private controller: TextInputController = new TextInputController();

  build() {
    Column() {
      TextInput({ placeholder: 'Input', controller: this.controller })

      Button('Search')
        .onClick(() => {
          this.controller.stopEditing();
        })
    }
  }
}
```

#### Listening for Soft Keyboard Height Changes

You can adjust component positions to adapt to the UI or display/hide some components by leveraging the soft keyboard height obtained and its pop-up state detected through listeners. Use the [on('keyboardHeightChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#onkeyboardheightchange7) method of the [window](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-window) module to listen for height changes of the soft keyboard and obtain the height of the soft keyboard in real time. In the following example, the emoji bar is displayed after the soft keyboard pops up, and is hidden with the soft keyboard.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/XWsuh-aXQsaMZzLs72k-EQ/en-us_image_0000002795405574.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=CEB6A49BBFA388E02747E06E1CD32EB9751C819EED81B4423CEDC38F7D869E7D)

Call the [on('keyboardHeightChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#onkeyboardheightchange7) method to obtain the soft keyboard height in real time (the return value is an integer, in pixels) and assign this value to the variable **keyboardHeight**. If the value of **keyboardHeight** is **0**, the soft keyboard and the emoji bar are both hidden. If the value of **keyboardHeight** is not **0**, the soft keyboard and the emoji bar are both displayed. The sample code is as follows:

```
import { window } from '@kit.ArkUI';
import { BusinessError } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

@Entry
@Component
struct GetKeyboardHeightDemo {
  @State keyboardHeight: number = 0; // Soft keyboard height

  aboutToAppear(): void {
    try {
      window.getLastWindow(this.getUIContext().getHostContext()).then(currentWindow => {
        currentWindow.on('keyboardHeightChange', (data: number) => {
          this.keyboardHeight = this.getUIContext().px2vp(data);
        })
      })
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'GetKeyboardHeightDemo',
        `getLastWindow failed, error code=${err.code}, message=${err.message}`);
    }
  }

  build() {
    Column() {
      // ...
      TextInput()

      if (this.keyboardHeight > 0) {
        Row() { // Emoji
          // ...
        }

        // ...
      }
    }
  }
}
```

#### Listening for Safe Area Height Changes

You can use the [on('avoidAreaChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#onavoidareachange9) method of the [window](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window) module to listen for changes of the system avoid area in the current window to obtain the visible content area size, and listen for the soft keyboard pop-up and dismissal events. Dynamically adjust the height of the components in the layout to adapt to the UI based on the visible area size after the soft keyboard pops up. For details, see **Listening for Soft Keyboard Pop-up Events to Implement Avoidance** in [FAQs](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-keyboard-layout-adapt#section085404710246).

```
import { KeyboardAvoidMode, window } from '@kit.ArkUI';
import { UIAbility } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

@Entry
@Component
struct GetSafeAreaHeightDemo {
  @State screenHeight: number = 0; // The height of the safe area
  @State isKeyBoardHidden: boolean = false; // Whether the soft keyboard is hidden

  aboutToAppear(): void {
    try {
      window.getLastWindow(this.getUIContext().getHostContext()).then(currentWindow => {
        let property = currentWindow.getWindowProperties();
        let avoidArea = currentWindow.getWindowAvoidArea(window.AvoidAreaType.TYPE_KEYBOARD);
        // Initialize the display area height
        this.screenHeight = this.getUIContext()
          .px2vp(property.windowRect.height - avoidArea.topRect.height - avoidArea.bottomRect.height);
        // Enables the monitoring of changes in the avoidance zone of the current window
        currentWindow.on('avoidAreaChange', data => {
          if (data.type !== window.AvoidAreaType.TYPE_KEYBOARD) {
            return;
          }
          if (data.area.bottomRect.height <= 0) {
            this.isKeyBoardHidden = true;
          } else {
            this.isKeyBoardHidden = false;
          }
          this.screenHeight = this.getUIContext()
            .px2vp(property.windowRect.height - data.area.topRect.height - data.area.bottomRect.height);
          hilog.info(0x0000, 'GetSafeAreaHeightDemo', `screen height is: ${this.screenHeight}`);
        })
      })
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'GetSafeAreaHeightDemo',
        `getLastWindow failed, error code=${err.code}, message=${err.message}`);
    }
  }

  build() {
    Column() {
      TextInput()
    }
  }
}
```

#### Soft Keyboard Avoidance Mechanism

To address the UI adaptation issue of the soft keyboard, you need to understand the avoidance mechanism of the soft keyboard in HarmonyOS.

#### Default Avoidance Effects

The soft keyboard avoids the text box by default in the system. The following describes the main avoidance effects based on the text box list.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/pWv4xK3qRx2QVkjrMjWdjg/en-us_image_0000002795565506.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F3718078DF6EFA79FD6089AA300A38F6047BA037E9B2BE4B3F526C7378DE914)

By default, the system executes the security avoidance policy for the text box position to ensure that the text box is not blocked by the soft keyboard.

- If the current text box is not blocked by the soft keyboard, the component is not lifted. As shown in the following left figure, the components are not lifted after TextInput 1 is tapped.
- If the current text box is blocked by the soft keyboard, the components are lifted to display the complete text box just above the soft keyboard. The components above the text box are lifted accordingly, and the components below the text box are not displayed, as shown in the following right figure.

| Description | If the current text box is not blocked by the soft keyboard, the component is not lifted. As shown in the following left figure, the components are not lifted after **TextInput 1** is tapped. | If the current text box is blocked by the soft keyboard, the components are lifted to display the complete text box just above the soft keyboard. The components above the text box are lifted accordingly, and the components below the text box are not displayed. You can see in the following right figure that **TextInput 12** is invisible. |
| --- | --- | --- |
| **Effect** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/M_GIx_wzQXiugRWftvT6rg/en-us_image_0000002824006049.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF978DDD4014DA96BC6239C2A84CDC41E4849E1973617390EBB51349A0C44B6E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/A6wV8v6uT0WzchdeekyOyw/en-us_image_0000002795406070.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB4D9E3B67D11D4D4AA3E101D6FAE890236A16F709EF84D3E95D85190917AEAE) |

**Rules for avoiding text boxes in dialog boxes**

Dialog box avoidance can be configured via **BaseDialogOptions** by setting the **KeyboardAvoidMode**. When using the default avoidance mode (**Default**), if the soft keyboard pops up and covers the text box, the entire dialog box will lift upward. To enhance UX aesthetics, a default spacing of 16 vp is applied.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/k9jSSmA5Sg6C3QoxPRKD5Q/en-us_image_0000002795565510.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCA64E0A55D389B123D60569B3DA22BD35DB2DBB78B220A2763CF3CB245884A2)

The default soft keyboard avoidance mode ensures that the text box is not blocked, but components below the text box may be blocked by the soft keyboard. To address this issue, it is necessary to understand the soft keyboard's avoidance modes.

#### Soft Keyboard Avoidance Modes

When a user inputs information, the system provides the avoidance modes to ensure that the text box is not blocked by the keyboard. You can use [setKeyboardAvoidMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area#setkeyboardavoidmode11) to control the avoidance mode of the page when the virtual keyboard appears. The default avoidance mode is **OFFSET**, which lifts the entire page content. The following lists several common avoidance modes.

- Offset mode (KeyboardAvoidMode.OFFSET): The page content is lifted to avoid the soft keyboard. The sample code is as follows:
  ```
  import { KeyboardAvoidMode, window } from '@kit.ArkUI';
  import { UIAbility } from '@kit.AbilityKit';
  
  export default class EntryAbility extends UIAbility {
    onWindowStageCreate(windowStage: window.WindowStage): void {
      windowStage.loadContent('pages/GetSafeAreaHeightDemo', (err) => {
        // Lift up mode
        windowStage.getMainWindowSync().getUIContext().setKeyboardAvoidMode(KeyboardAvoidMode.OFFSET);
      });
    }
  }
  ```
  The effect is as follows, where the entire page is lifted to avoid the soft keyboard.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/odjNmCK7QlKqjwEvnkm-0A/en-us_image_0000002795405562.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F90924BE33EEDAD309DE96CCCAF54CA8D9786802AF7218DD9A058C05F09DB05)
- Resize mode (KeyboardAvoidMode.RESIZE): The page size is changed with the soft keyboard height. Regarding components on the page, those whose width and height are set in percentage are resized with the page, and those whose width and height are set to specific values are laid out according to their settings. When KeyboardAvoidMode.RESIZE is used, expandSafeArea([SafeAreaType.KEYBOARD],[SafeAreaEdge.BOTTOM]) does not take effect.
  ```
  export default class EntryAbility extends UIAbility {
    onWindowStageCreate(windowStage: window.WindowStage): void {
      windowStage.loadContent('pages/GetSafeAreaHeightDemo', (err) => {
        // Compression mode
        windowStage.getMainWindowSync().getUIContext().setKeyboardAvoidMode(KeyboardAvoidMode.RESIZE);
      });
    }
  }
  ```
  The effect is as follows, where the content area is compressed to avoid the soft keyboard.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/MwLTdYPnRwur-iAj2BXXTA/en-us_image_0000002823965555.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=03D425516407797B76820EDC77EC688BC148BC914048BFA2E4013DB1B173600A)
- None mode (KeyboardAvoidMode.NONE): The soft keyboard directly overlaps the page UI without triggering UI layout adjustment. For example, in full-screen immersive scenarios (such as playing games and watching videos), this mode ensures the integrity of user experience.
  ```
  aboutToAppear(): void {
    this.getUIContext().setKeyboardAvoidMode(KeyboardAvoidMode.NONE);
  }
  ```

**Caret avoidance**

There are two modes for caret avoidance: **KeyboardAvoidMode.OFFSET_WITH_CARET** and **KeyboardAvoidMode.RESIZE_WITH_CARET**. When the caret position in the text box changes, the system automatically triggers the corresponding UI avoidance actions to ensure the caret remains visible at all times. For details, see [Cursor Avoidance](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-text-input#cursor-avoidance).

**Dialog avoidance**

Dialog components (**Dialog**, **Popup**, **Menu**, and **BindSheet**) have two avoidance modes: **KeyboardAvoidMode.DEFAULT** and **KeyboardAvoidMode.NONE**. You can set the **keyboardAvoidMode** property in [BaseDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#basedialogoptions11) to flexibly control whether to avoid the soft keyboard.

If the avoidance mode is not specified, the dialog box follows the avoidance mode of the page. For example, if you set the avoidance mode to **KeyboardAvoidMode.NONE**, the dialog box will not avoid the soft keyboard.

```
this.getUIContext().getPromptAction().openCustomDialog({
  builder: () => {
    this.customDialogBuilder();
  },
  alignment: DialogAlignment.Bottom,
  width: '100%',
  // Set not avoid keyboard
  keyboardAvoidMode: KeyboardAvoidMode.NONE,
});
```

#### Fixing the Component Position

In the avoidance modes described above, components are moved to avoid the soft keyboard. However, there are cases where you might want components to not avoid the soft keyboard—for example, keeping the top title bar stationary in **OFFSET** mode. To meet this requirement, you need to learn about the [safe area](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area) and the [expandSafeArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area#expandsafearea) property.

The [expandSafeArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area#expandsafearea) property is used to extend the drawing area of the component beyond the safe area without changing the layout. When **type** of the **expandSafeArea** property is set to **SafeAreaType.KEYBOARD**, that is, **expandSafeArea ([SafeAreaType.KEYBOARD])**, the system regards the soft keyboard area as a safe area and components do not avoid it. The custom title bar is fixed when the page is lifted due to the pop-up of the soft keyboard. For details, see the example in [Layout Misplacement](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-keyboard-layout-adapt#section20196428133211).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/_EzuFwMGQ6qdndkIE6KXKg/en-us_image_0000002795565508.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCDC7C153387B37527587DB77B9E59D92CDE5E3055F3E01DE374E665390F70E0)

#### FAQs

The following lists some common soft keyboard adaptation issues and solutions for reference.

#### Important Information Being Blocked

In the following example, the email page consists of a title bar, a content area, and an operation bar at the bottom. When a user taps the text box, the soft keyboard blocks the bottom operation bar, undermining user experience, as shown in the figure below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/hXjidy3MQ3uKYSvnKMKgPw/en-us_image_0000002824005547.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F3BB3CD5D3D278FC107959F72ED449E88C6243ED5B04851C6F118313D6DBFC6)

The height of the title bar and operation bar is fixed to 56, and the height of the content area is **layoutWeight(1)**, which is an adaptive height. The sample code is as follows:

```
@Component
export struct MailPage {
  // ...

  build() {
    Column() {
      this.NavigationTitle()
      this.EmailContent()
      this.BottomToolbar()
    }
    // ...
  }

  @Builder
  NavigationTitle() {
    Row() {
      // ...
    }
    .width('100%')
    .height("56vp")
    // ...
  }

  @Builder
  BottomToolbar() {
    Row({ space: 12 }) {
      // ...
    }
    .width('100%')
    .height("56vp")
    // ...
  }

  @Builder
  EmailContent() {
    Column() {
      // ...
    }
    .width('100%')
    .layoutWeight(1)
    // ...
  }
}
```

You can set the avoidance mode of the soft keyboard to **KeyboardAvoidMode.RESIZE** to prevent the operation bar from being blocked. After this property is set, the avoidance of the soft keyboard is implemented by resizing the height of the content area. The sample code is as follows:

```
aboutToAppear(): void {
  this.getUIContext().setKeyboardAvoidMode(KeyboardAvoidMode.RESIZE);
}

aboutToDisappear(): void {
  this.getUIContext().setKeyboardAvoidMode(KeyboardAvoidMode.OFFSET);
}
```

Note that the height of the content area must be set in percentage. The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/DSh8-4wHQ1m7peXSW_zKdA/en-us_image_0000002795405556.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BCCDCAF244AF7B93F7B00BC52B7E0B40A2FD457B2792FB33B240E38A010A5CF)

**Listening for soft keyboard pop-up events to implement avoidance**

In the preceding example, you can also use the [getWindowAvoidArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#getwindowavoidarea9) method of the **window** module to listen for the soft keyboard pop-up events and obtain the height of the safe area to dynamically set the page height. The sample code is as follows:

```
import { CommonConstants as Const } from '../common/constants/CommonConstants';
import { window } from '@kit.ArkUI';
import { BusinessError } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

@Entry
@Component
struct MailHomePage2 {
  @State message: string = 'Hello World';
  @State screenHeight: number = 0;
  @State isKeyBoardHidden: boolean = false;

  aboutToAppear(): void {
    try {
      window.getLastWindow(this.getUIContext().getHostContext()).then(currentWindow => {
        let property = currentWindow.getWindowProperties();
        let avoidArea = currentWindow.getWindowAvoidArea(window.AvoidAreaType.TYPE_SYSTEM);
        // Initialize the display area height
        this.screenHeight = this.getUIContext().px2vp(property.windowRect.height - avoidArea.topRect.height - avoidArea.bottomRect.height);
        // Monitor the ejection and retraction of the soft keyboard
        currentWindow.on('avoidAreaChange', async data => {
          if (data.type !== window.AvoidAreaType.TYPE_KEYBOARD) {
            return;
          }
          if (data.area.bottomRect.height <= 0) {
            this.isKeyBoardHidden = true;
          } else {
            this.isKeyBoardHidden = false;
          }
          this.screenHeight = this.getUIContext().px2vp(property.windowRect.height - avoidArea.topRect.height - data.area.bottomRect.height);
        })
      })
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'MailHomePage2', `getLastWindow failed, error code=${err.code}, message=${err.message}`);
    }
  }

  build() {
    Column() {
      this.NavigationTitle()
      this.EmailContent()
      this.BottomToolbar()
    }
    .width('100%')
    .height(this.screenHeight) // Dynamically sets the viewport height
    .expandSafeArea([SafeAreaType.KEYBOARD])
    .backgroundColor('#F1F3F5')
  }
  // ...
}
```

If the system's avoidance mechanism cannot meet your requirements, you can listen for the soft keyboard pop-up events and adjust the layout size and position based on the obtained height of the safe area or soft keyboard to implement avoidance.

#### Layout Misplacement

**Content scrolling up with a fixed top**

Take the chat page as an example. On the top is a custom title bar, middle is a scrollable message area, and the bottom is a text box. The sample code is as follows:

```
@Entry
@Component
export struct ContactPage {
  // ...

  build() {
    Row() {
      Column() {
        Row() {
          // ...
        }
        // ...
        .height('12%')
        // ...
        .expandSafeArea([SafeAreaType.KEYBOARD])
        .zIndex(1)
        // ...

        List() {
          // ...
        }
        .height('76%')
        // ...

        Column() {
          // ...
        }
        .height('12%')
        // ...
      }
      .width('100%')
      // ...
    }
    .height('100%')
  }
}
```

As the offset mode is used by default, the entire page, including the title bar, is lifted, as shown in the figure below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/6fKD2Mj7STWXqYhMmS5SGA/en-us_image_0000002795565498.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=6087FA7CAEC01F0F56F37F8EE50D7BAFD7866290C2AF50154BDD97ED99FA2A82)

However, the requirement is that when the text box is tapped and the soft keyboard pops up, only the content area is lifted with the title fixed. The expected effect is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/4IZJfMZaQ0eeOEAYLYZAvw/en-us_image_0000002823965553.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=8409B8F16F643911B918B1587C847935C68D4C5F888645E0677978873F46E9A3)

To fix the position of the title, set the **.expandSafeArea([SafeAreaType.KEYBOARD])** property for the title component so that it does not avoid the soft keyboard. The sample code is as follows:

```
@Entry
@Component
export struct ContactPage {
  // ...

  build() {
    Row() {
      Column() {
        Row() {
          // ...
        }
        // ...
        .height('12%')
        // ...
        .expandSafeArea([SafeAreaType.KEYBOARD])
        .zIndex(1)
        // ...

        List() {
          // ...
        }
        .height('76%')
        // ...

        Column() {
          // ...
        }
        .height('12%')
        // ...
      }
      .width('100%')
      // ...
    }
    .height('100%')
  }
}
```

For details, see the sample code [Keyboard](https://gitcode.com/harmonyos_samples/keyboard).

#### Over-Lifted Dialog Box

**Lifted custom dialog box affecting user experience**

As described in the avoidance mechanism, the dialog box is lifted to avoid the soft keyboard, which may affect user experience. In the following example, the dialog box of the comment list is implemented using @CustomDialog. The sample code is as follows:

```
@CustomDialog
struct CommentDialog {
  listData: string[] = ['comments1', 'comments2', 'comments3', 'comments4', 'comments5', 'comments6', 'comments7', 'comments8'];
  controller?: CustomDialogController;

  build() {
    Column() {
      Text('comments')
        .fontSize(20)
        .fontWeight(FontWeight.Medium)

      List() {
        ForEach(this.listData, (item: string) => {
          ListItem() {
            Text(item)
              .height(80)
              .fontSize(20)
          }
        }, (item: string) => item)
      }
      .scrollBar(BarState.Off)
      .width('100%')
      .layoutWeight(1)

      TextInput({ placeholder: 'Please input content' })
        .height(40)
        .width('100%')
    }
    .padding(12)
  }
}

@Entry
@Component
struct CustomDialogDemo {
  dialogController: CustomDialogController | null = new CustomDialogController({
    builder: CommentDialog(),
    alignment: DialogAlignment.Bottom,
    cornerRadius: 0,
    width: '100%',
    height: '80%'
  })

  build() {
    Column() {
      Button('click me')
        .onClick(() => {
          if (this.dialogController !== null) {
            this.dialogController.open();
          }
        })
    }
    .height('100%')
    .width('100%')
    .justifyContent(FlexAlign.Center)
  }
}
```

When a user taps the text box at the bottom of the dialog box, the dialog box is lifted as a whole, and the text box is over lifted.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/sIRaASmkQpiRfRZ6OaeeVg/en-us_image_0000002795405564.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC6524D34B24119CE5BC2767077921C5B18A33F15DE4750026FD6AAF4BB58A80)

To address this issue, set **mode** of **NavDestination** to **NavDestinationMode.DIALOG**. In this case, the entire **NavDestination** is displayed transparently by default. The sample code is as follows:

```
@Entry
@Component
struct NavDestinationModeDemo {
  @Provide('NavPathStack') pageStack: NavPathStack = new NavPathStack()

  @Builder
  PagesMap(name: string) {
    if (name === 'DialogPage') {
      DialogPage()
    }
  }

  build() {
    Navigation(this.pageStack) {
      Column() {
        Button('click me')
          .onClick(() => {
            this.pageStack.pushPathByName('DialogPage', '');
          })
      }
      .height('100%')
      .width('100%')
      .justifyContent(FlexAlign.Center)
    }
    .mode(NavigationMode.Stack)
    .navDestination(this.PagesMap)
  }
}

@Component
export struct DialogPage {
  @Consume('NavPathStack') pageStack: NavPathStack;
  listData: string[] = ['Comment 1', 'Comment 2', 'Comment 3', 'Comment 4', 'Comment 5', 'Comment 6', 'Comment 7', 'Comment 8'];

  build() {
    NavDestination() {
      Stack({ alignContent: Alignment.Bottom }) {
        Column() {
          Text('Comments')
            .fontSize(20)
            .fontWeight(FontWeight.Medium)

          List() {
            ForEach(this.listData, (item: string) => {
              ListItem() {
                Text(item)
                  .height(80)
                  .fontSize(20)
              }
            }, (item: string) => item)
          }
          .scrollBar(BarState.Off)
          .width('100%')
          .layoutWeight(1)

          TextInput({ placeholder: 'Please input content' })
            .height(40)
            .width('100%')
        }
        .backgroundColor(Color.White)
        .height('75%')
        .width('100%')
        .padding(12)
      }
      .height('100%')
      .width('100%')
    }
    .backgroundColor('rgba(0,0,0,0.2)')
    .hideTitleBar(true)
    .mode(NavDestinationMode.DIALOG)
  }
}
```

In addition, set the soft keyboard avoidance mode to **RESIZE**. The sample code is as follows:

```
import { UIAbility } from "@kit.AbilityKit";
import { window, KeyboardAvoidMode } from "@kit.ArkUI";

export default class EntryAbility extends UIAbility {
  onWindowStageCreate(windowStage: window.WindowStage): void {
    windowStage.loadContent('pages/GetSafeAreaHeightDemo', (err) => {
      // Compression mode
      windowStage.getMainWindowSync().getUIContext().setKeyboardAvoidMode(KeyboardAvoidMode.RESIZE);
    });
  }
}
```

After a user taps the text box, the content area is resized, and the dialog box is not lifted. The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/kbTMrjYYRua4LzJpW5DAlw/en-us_image_0000002823965551.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=82A9C0667799BC2D09B0E3179AB0B656CE16FAC9C2740608BF27151402DA635A)

For details about how to implement the effect in comment scenarios, see [Comment Dialog Box](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-comment-reply-pop-up-window).

#### Setting the Distance Between the Soft Keyboard and Dialog Box

In the default avoidance mode, there is a 16vp gap between the soft keyboard and dialog box. You can adjust this distance by setting **keyboardAvoidDistance** in [BaseDialogOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#basedialogoptions11). Note that the value of **keyboardAvoidMode** should be set to **KeyboardAvoidMode.DEFAULT**.

```
this.getUIContext().getPromptAction().openCustomDialog({
  builder: () => {
    this.customDialogBuilder();
  },
  alignment: DialogAlignment.Bottom,
  width: '100%',
  // Set the distance between the soft keyboard and custom dialog to 0
  keyboardAvoidDistance:LengthMetrics.vp(0)
});
```

#### Text Boxes in Web Components

For details about how to trigger and avoid the soft keyboard by using the text boxes within **Web** components, see [Docking to the Soft Keyboard](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-docking-softkeyboard).

#### Sample Code

- Displaying a Soft Keyboard
