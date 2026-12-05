---
title: "Custom Keyboard"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-customize-keyboard
fileName: arkts-customize-keyboard
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Text"
updated: "2026-12-02 11:51:20"
---
# Custom Keyboard

#### Overview

The custom keyboard is a simple keyboard that is an alternative for the system default keyboard. It allows users to adjust the keyboard layout and position and add additional function keys based on actual service scenarios and habits, making user input more convenient and comfortable and improving user experience. In addition, the custom keyboard can enhance the security of user input and prevent sensitive information from being intercepted or disclosed.

This section describes how to implement and use the custom keyboard from the following aspects:

- Implementation of the Custom Keyboard
- Switching Between the Custom Keyboard and System Keyboard
- Layout Avoidance of the Custom Keyboard
- Anti-Screenshot of the Custom Keyboard

#### Implementation of the Custom Keyboard

The following steps are included:

- Custom Keyboard Layout Implementation
- Binding Input Components to the Custom Keyboard Layout
- Input Control of the Custom Keyboard
- Cursor Control of the Custom Keyboard
- Pop-up and Dismissal of the Custom Keyboard

#### Custom Keyboard Layout Implementation

The layout of the custom keyboard is displayed as a custom component, and is implemented by developers based on specific service scenarios. The height of the custom keyboard is specified by [height](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#height) settings of the root node of the custom component. The width cannot be set and is the screen width by default.

```
@Component
export struct CustomKeyboard {
  // ...
  build() {
    Column() {
      // ...
    }
    // ...
    .height(this.getKeyboardHeightVp())
    // ...
  }
}
```

The following is an example of implementing the numeric keyboard layout using the **Grid** component.

**Figure 1**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/8tlX0tekQhG4rT0_hZcnIg/en-us_image_0000002800269112.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=61FB87E61D63C5440594C16490FA5D0B157E9A0B4BE9BFF58585E59DEF1A421F)

```
@Component
export struct NumberKeyboard {
  @Consume inputText: string;
  @Consume keyboardController: KeyboardController;
  layoutOptions: GridLayoutOptions = {
    regularSize: [1, 1],
    irregularIndexes: [14, 16],
    onGetIrregularSizeByIndex: (index: number) => {
      if (index === 14) {
        return [2, 1];
      }
      return [1, 2];
    }
  };

  build() {
    Grid(undefined, this.layoutOptions) {
      ForEach(numberKeyboardData, (item: Menu) => {
        GridItem() {
          Button(item.text, { type: ButtonType.Normal })
            .fontColor(Color.Black)
            .backgroundColor(item.backgroundColor)
            .borderRadius(Constants.KEYBOARD_BUTTON_RADIUS)
            .fontSize(Constants.KEYBOARD_BUTTON_FONTSIZE_18)
            .padding(0)
            .width(item.width)
            .height(item.height)
            .onClick(() => {
              this.inputText = this.keyboardController.onInput(item.text);
            })
        }
      }, (item: Menu) => JSON.stringify(item))
    }
    .columnsTemplate('1fr 1fr 1fr 1fr 1fr')
    .rowsGap($r('app.float.number_keyboard_grid_gap'))
    .columnsGap($r('app.float.number_keyboard_grid_gap'))
  }
}
```

#### Binding Input Components to the Custom Keyboard Layout

Input components (**TextArea**, **TextInput**, **RichEditor**, and **Search**) can be bound to a custom keyboard layout using [customKeyboard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#customkeyboard10). After binding, the system keyboard is not started when an input component obtains the focus. Instead, the specified custom keyboard is loaded. The following implements the effect using the **TextInput** component.

**Figure 2**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/XdtPIP1LRDmboPvu7uG-gw/en-us_image_0000002800109174.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF213F0BFE1DD1F209F3AFE3F0990EA9D7B89D6758ACC5F1C44EF89498E50794)

The sample code is as follows:

```
  build() {
    Column() {
      TextInput({
        placeholder: 'Bind Custom Keyboard',
        text: this.inputText,
        controller: this.textInputController
      })
        // ...
        .customKeyboard(this.isCustomKeyboardAttach ? this.customKeyboard() : null)
          // ...
    }
  }
  @Builder
  customKeyboard() {
    CustomKeyboard()
  }
}
```

#### Listening for Keyboard Pop-up and Dismissal

In the input component, use @Link and @Watch('onChangeKeyboard') to decorate **isKeyboardShown**.

When the keyboard status changes, the **onChangeKeyboard** function is called. In this case, if you want to collapse the keyboard, the [stopEditing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#stopediting12) function of the text input controller bound to the keyboard is called.

```
@Component
export struct TextInputComponent {
  // ...
  @Link @Watch('onChangeKeyboard') isKeyboardShown: boolean;
  // ...
  onChangeKeyboard() {
    if (this.isKeyboardShown === false) {
      this.textInputController.stopEditing();
    }
  }

  // ...
}
```

Two events are available for the input component.

[onFocus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-focus-event#onfocus) indicates that the input component gains focus. When a user taps the input component, the input component gains focus and triggers the keyboard to pop up. In this case, if **isKeyboardShown** is set to **true**, the keyboard is shown.

[onBlur](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-focus-event#onblur) represents losing focus. In this case, if **isKeyboardShown** is set to **false**, the keyboard is dismissed.

```
.onBlur(() => {
  this.isKeyboardShown = false;
  // ...
})
.onFocus(() => {
  this.isKeyboardShown = true;
  // ...
})
```

Bind **isKeyboardShown** with **TextInputComponent** bidirectionally to listen for the **isKeyboardShown** change and respond to keyboard pop-up and dismissal.

```
@Entry
@Component
struct MainPage {
  // ...
  @State isKeyboardShown: boolean = false;
  // ...
  build() {
    Navigation() {
      Column() {
        // ...
      }
      // ...
    }
    .onClick(() => {
      if (this.isKeyboardShown) {
        this.isKeyboardShown = false;
      }
    })
    .mode(NavigationMode.Stack)
    .titleMode(NavigationTitleMode.Full)
    .title($r('app.string.main_page_title'))
  }
}
```

#### Setting the Keyboard Height During Orientation Switching

Listen for screen orientation changes and calculate the keyboard height in real time in the **CustomKeyboard.ets** component file.

Import [@ohos.display](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display) and add **@State isLandscape** to store the current orientation.

Register the listener **display.on('change')** in **aboutToAppear**, and unregister the listener in **aboutToDisappear**. When the orientation changes, **updateOrientation()** is called to detect the landscape mode by verifying if **width > height** via [display.getDefaultDisplaySync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetdefaultdisplaysync9)().

```
@Component
export struct CustomKeyboard {
  // ...

  aboutToAppear(): void {
    this.updateOrientation();
    try {
      display.on('change', this.onDisplayChange);
    } catch (e) {
    }
  }

  aboutToDisappear(): void {
    try {
      display.off('change', this.onDisplayChange);
    } catch (e) {
    }
  }

  private updateOrientation() {
    try {
      const d = display.getDefaultDisplaySync();
      this.isLandscape = d.width > d.height;
    } catch (e) {
      this.isLandscape = false;
    }
  }
  // ...
}
```

Override **getKeyboardHeightVp()** to set the keyboard height ratio. The keyboard takes up 33% of the screen height in landscape mode and 22% in portrait mode on tablets, while it is fixed at 36% of the screen height on smartphones.

```
@Component
export struct CustomKeyboard {
  // ...

  private getKeyboardHeightVp(): number | Resource {
    try {
      const d = display.getDefaultDisplaySync();
      const ui = this.getUIContext();
      const screenHeightVp = ui.px2vp(d.height);
      const shortSideVp = ui.px2vp(Math.min(d.width, d.height));
      const isLargeScreen = shortSideVp >= 600;
      const ratio = isLargeScreen
          ? (this.isLandscape ? 0.33 : 0.22)
          :  0.36;
  
      return Math.floor(screenHeightVp * ratio);
    } catch (e) {
      return $r('app.float.keyboard_total_height');
    }
  }
  // ...
}
```

Modify the component height. Replace **.height(...)** with **.height(this.getKeyboardHeightVp())** to calculate the keyboard height in real time.

```
@Component
export struct CustomKeyboard {
  // ...
  build() {
    // ...
    // ...
    .padding({ left: $r('app.float.keyboard_padding'), right: $r('app.float.keyboard_padding') })
    .height(this.getKeyboardHeightVp())
    .width('100%')
    .backgroundColor($r('app.color.keyboard_background_color'))
  }
}
```

#### Input Control of the Custom Keyboard

The custom keyboard can intercept gesture events and implement text input by modifying the state variable.

**Figure 3**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/EsVzt3oLRg2TWfaKgNiWxQ/en-us_image_0000002828549069.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=D96B214DF5DEC601730CFB58DCA22261BC68591E05C3B47C55794374F0C1498E)

The following uses the English keyboard as an example to describe how to listen for the **onClick** event of **EnglishButton** and modify the state variable.

```
@Component
struct EnglishButton {
  @Consume inputText: string;
  // ...

  build() {
    Button({ type: ButtonType.Normal })
    // ...
    .onClick(() => {
      this.inputText = this.keyboardController.onInput(this.getEnglishText(this.item));
    })
  }
}
```

You can modify the state variable **inputText** to implement text input.

```
@Component
export struct TextInputComponent {
  @Provide inputText: string = '';
  // ...
  build() {
    Column() {
      TextInput({
        placeholder: 'Bind Custom Keyboard',
        text: this.inputText,
        controller: this.textInputController
      })
        // ...
    }
  }
  // ...
}
```

#### Cursor Control of the Custom Keyboard

By listening to the [onTextSelectionChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#ontextselectionchange10) lifecycle callback of the **TextInput** component, the initial cursor position is obtained. After text is input, the [caretPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#caretposition8) method of **TextInputController** is called to set the final cursor position.

**Figure 4**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/LFTu-qCiSpS237scyrtHkw/en-us_image_0000002828668997.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A53F9FCBEDAE0E43D3CC462114771042B1CB2E9571F46C215C42AEEEEA59EDB)

Obtain the cursor position:

```
TextInput({
  placeholder: 'Bind Custom Keyboard',
  text: this.inputText,
  controller: this.textInputController
})
  // ...
  .onTextSelectionChange((start: number, end: number) => {
    this.keyboardController.setCaretPosition(start, end);
  })
    // ...
```

Set the cursor position:

```
onChange(value: string) {
  this.text = value;
  if (this.keyboardType !== 'System') {
    this.textInputController?.caretPosition(this.targetCaretPos);
  }
}
```

#### Pop-up and Dismissal of the Custom Keyboard

By controlling the focus, the keyboard can be popped up and dismissed. For details, see [Soft Keyboard Pop-up, Dismissal, and Listening Mechanisms](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-keyboard-layout-adapt#section117216355229).

You can also use the [stopEditing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#stopediting10) method of **TextInputController** to dismiss the keyboard. In the following custom keyboard example, the custom keyboard is dismissed when the confirm button is tapped.

**Figure 5**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/w9xdK-9oTTmnmOr9AZL5tg/en-us_image_0000002800269114.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=74774B9EB8D16F27975A2802ACFD12B6F32C55A612356AAB6B2B564D3A39C337)

```
onInput(value: string | Resource): string {
  // ...

  switch (value.id) {
    // ...
    case $r('app.string.keyboardButton_finish').id:
      this.textInputController?.stopEditing();
      break;
  // ...
  }
  return this.text;
}
```

#### Switching Between the Custom Keyboard and System Keyboard

To switch between the custom keyboard and the system keyboard in the same text box, do the following:

Tap the **123** and **ABC** buttons on the tab bar, set **this.isCustomKeyboardAttach** to **true**, and bind **TextInput** to the custom keyboard. Tap the **System** button, set **this.isCustomKeyboardAttach** to **false**, and switch to the system keyboard.

**Figure 6**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/DVqKDPoGTVmVlZPNbDHahg/en-us_image_0000002800109176.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=431A02F897E06A959712811C9EB469293580305D106F37C8E67D8F02995AAC1B)

```
TextInput({
  placeholder: 'Bind Custom Keyboard',
  text: this.inputText,
  controller: this.textInputController
})
  // ...
  .customKeyboard(this.isCustomKeyboardAttach ? this.customKeyboard() : null)
```

#### Layout Avoidance of the Custom Keyboard

#### Using the Custom Keyboard Avoidance Function Provided by the System

To ensure that the text box is not blocked by the custom keyboard, the system provides a capability for the text box to avoid the custom keyboard by default. Setting [supportAvoidance](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#keyboardoptions12) to **true** in the [customKeyboard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search#customkeyboard10) attribute of the **TextInput** component enables this system-provided custom keyboard avoidance feature. For details about the keyboard avoidance mechanism and solutions to common problems, see [Soft Keyboard Avoidance Mechanism](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-keyboard-layout-adapt#section08221814182316).

**Figure 7**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/cW7trxC4QG24hb6AQP3Ymg/en-us_image_0000002828549071.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=103458F8F90F9C61EDBAEB4AF3AD7D4BABAEA1C795B012EF9B817C8E6088C707)

```
TextInput({
  placeholder: 'Bind Custom Keyboard',
  text: this.inputText,
  controller: this.textInputController
})
  .customKeyboard(this.customKeyboard(), { supportAvoidance: true })
    // ...
```

The default custom keyboard avoidance function can only ensure that the text box is not blocked. However, the components below the text box may be blocked by the custom keyboard. As shown in the preceding figure, the tab bar below the text box is blocked by the custom keyboard. To solve this problem, you need to customize the keyboard avoidance function.

#### Implementing Custom Keyboard Avoidance

You need to listen for the **onAreaChange** lifecycle of the root node of the custom keyboard to obtain the height of the custom keyboard, and set the layout avoidance based on the actual scenario.

**Figure 8**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/-gre60RlQOi4ByeZxXmzbg/en-us_image_0000002828668999.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=213ADB088E7EEB7F1AEDD6E382DFAEE9FC4BCAA74ACBFE9B8C7676348564E0C5)

Listen to the [onAreaChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-component-area-change-event#onareachange) lifecycle of the custom keyboard layout, obtain its height when it pops up via **newValue.height**, and calculate the layout avoidance height (**avoidHeight**) based on the actual service scenario.

```
@Component
export struct CustomKeyboard {
  // ...
  build() {
    Column() {
      // ...
    }
    .onAreaChange((oldValue: Area, newValue: Area) => {
      this.customKeyboardHeight = Number(newValue.height);
      let avoidHeight: number = (this.isCustomKeyboardAttach ? this.customKeyboardHeight : this.systemKeyboardHeight)
        - this.bottomRectHeight;
      this.keyboardController.changeAvoidHeight(avoidHeight);
    })
    // ...
  }
}
```

Send a notification of the custom keyboard height change via [emitter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-emitter).

```
changeAvoidHeight(value: number) {
  let event: emitter.InnerEvent = {
    eventId: Constants.AVOID_EVENT_ID
  };
  let eventData: emitter.EventData = {
    data: {
      'avoidHeight': value
    }
  };
  emitter.emit(event, eventData);
}
```

After receiving the height change notification, set the page avoidance height based on the actual service scenario.

```
@Entry
@Component
struct MainPage {
  @State bottomPadding: number = 210;
  @State isKeyboardShown: boolean = false;
  aboutToAppear(): void {
    let event: emitter.InnerEvent = {
      eventId: 1
    }
    emitter.on(event, (eventData: emitter.EventData) => {
      if (eventData.data) {
        let avoidHeight: number = eventData.data['avoidHeight'];
        if (avoidHeight === 0) {
          this.bottomPadding = 210;
        } else {
          this.bottomPadding = avoidHeight;
        }
      }
    })
  }
  build() {
    Navigation() {
      Column() {
        // ...
      }
      .padding({ bottom: this.bottomPadding })
      // ...
    }
    .onClick(() => {
      if (this.isKeyboardShown) {
        this.isKeyboardShown = false;
      }
    })
    .mode(NavigationMode.Stack)
    .titleMode(NavigationTitleMode.Full)
    .title($r('app.string.main_page_title'))
  }
}
```

#### Anti-Screenshot of the Custom Keyboard

When a user enters sensitive information through the custom keyboard, screenshot can be disabled to prevent illegal access, thereby protecting user privacy.

#### Sample Code

- Implementing the Custom Keyboard Function
