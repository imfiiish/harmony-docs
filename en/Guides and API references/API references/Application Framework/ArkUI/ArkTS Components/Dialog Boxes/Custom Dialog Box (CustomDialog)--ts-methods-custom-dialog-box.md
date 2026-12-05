---
title: "Custom Dialog Box (CustomDialog)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-custom-dialog-box
fileName: ts-methods-custom-dialog-box
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Dialog Boxes"
updated: "2026-12-02 11:56:49"
---
# Custom Dialog Box (CustomDialog)

A custom dialog box is implemented using the **CustomDialogController** class APIs. When using a dialog box component, prioritize custom dialog boxes for easier style and content customization.

The initial APIs of this module are supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

#### CustomDialogController

Defines the controller of the custom dialog box.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### Objects to Import

```
dialogController : CustomDialogController | null = new CustomDialogController(CustomDialogControllerOptions)
```

- **CustomDialogController** takes effect only when it is used as a member variable of a **@CustomDialog** and **@Component struct** and is assigned a value when defined inside the **@Component struct**. For details, see the following examples.
- If you attempt to pass multiple other controllers to a **CustomDialog** to open another or several other **CustomDialog**s within the **CustomDialog**, place the controller that points to itself after all other controllers. For details, see [Example 1: Opening Nested Dialog Boxes](#example-1-opening-nested-dialog-boxes).

#### constructor

constructor(value: CustomDialogControllerOptions)

Constructor for a custom dialog box.

All parameters of the custom dialog box do not support dynamic refresh. However, you can set **customStyle** to **true** and set attributes such as the background color [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor), background blur [backgroundBlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyle9), and [size settings](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size) on the custom component, and use the state variables bound to these attributes to implement dynamic refresh.

In scenarios where **CustomDialogController** is used as a global variable to implement a global custom dialog box, if the controller is reassigned, the previously opened dialog box cannot be closed through it. It is recommended to close the dialog box before reassignment.

When starting another custom dialog box in the custom dialog box, it is not recommended to directly close the dialog box that starts it.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [CustomDialogControllerOptions](#customdialogcontrolleroptions) | Yes | Parameters of the custom dialog box. |

#### open

open()

Displays the content of the custom dialog box. This API can be called multiple times. However, if the dialog box is in subwindow mode (**showInSubWindow** is set to **true**), it is not allowed to open another dialog box in subwindow mode.

A **CustomDialog** in subwindow mode (**showInSubWindow** set to **true**) is not supported in input method windows. For details, see the constraints and limitations of the input method framework in [createPanel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethodengine#createpanel10-1).

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### close

close()

Closes the displayed custom dialog box. If the dialog box is already closed, this API does not take effect.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### getState20+

getState(): PromptActionCommonState

Obtains the state of the custom dialog box.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| [PromptActionCommonState](#promptactioncommonstate20) | State of the custom dialog box. |

#### PromptActionCommonState20+

type PromptActionCommonState = import('../api/@ohos.promptAction').promptAction.CommonState

Defines the state of the custom dialog box.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Type | Description |
| --- | --- |
| import('../api/@ohos.promptAction').[promptAction.CommonState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#commonstate20) | State of the custom dialog box. |

#### CustomDialogControllerOptions

Defines the style of the custom dialog box.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| builder | [CustomDialog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-custom-dialog) | No | No | Builder for the custom dialog content. **Note:** If the **builder** uses a callback function as an input parameter, pay attention to the **this** binding issue, for example, **builder: CustomBuilder({ callback: ()=> {...}})**. To listen for data changes in the **builder**, use **@Link** or **@Consume**. Other approaches such as **@Prop** and **@ObjectLink** are not applicable to this scenario. **Atomic service API:** This API is supported in atomic services since API version 11. |
| cancel | () => void | No | Yes | Callback invoked when the dialog is canceled by the Back key, the ESC key, or tapping the mask. No operation is performed if this parameter is not set. **Atomic service API:** This API is supported in atomic services since API version 11. |
| autoCancel | boolean | No | Yes | Whether to allow canceling the dialog by tapping the mask. The value **true** means to close the dialog, and **false** means the opposite. Default value: true **Atomic service API:** This API is supported in atomic services since API version 11. |
| alignment | [DialogAlignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-alert-dialog-box#dialogalignment) | No | Yes | Alignment mode of the dialog box in the vertical direction. Default value: **DialogAlignment.Default** **Atomic service API**: This API can be used in atomic services since API version 11. |
| offset | [Offset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#offset) | No | Yes | Offset of the dialog box relative to the alignment position. Default value: **{dx: 0, dy: 0}** **Atomic service API**: This API can be used in atomic services since API version 11. |
| customStyle | boolean | No | Yes | Whether the dialog container style is customized. The value **true** means the dialog container style can be customized, and **false** means the opposite. Default value: **false** When set to **false**: 1. The default corner radius is 32 vp. 2. When the dialog width and height are not set: the width of the dialog container adapts based on the grid system, and the height adapts to the custom content node. 3. When the dialog width and height are set: the width of the dialog container does not exceed the maximum width under the default style (the custom node is set to 100% width), and the height of the dialog container does not exceed the maximum height under the default style (the custom node is set to 100% height). 4. The dialog display area excludes the safe area. For example, on PCs/2-in-1 devices, the screen edges and the window title bar are avoided. When set to **true**: 1. The corner radius is **0**, the dialog background color is transparent, and the immersive light effect of the dialog does not take effect. 2. Setting the dialog width, height, border width, border style, border color, and shadow width is not supported. 3. The dialog display area is the screen. **Atomic service API:** This API is supported in atomic services since API version 11. |
| gridCount8+ | number | No | Yes | Number of [grid columns](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-grid-layout) occupied by the dialog box. The default value is subject to the window size, and the maximum value is the maximum number of columns supported by the system. If this parameter is set to an invalid value, the default value is used. Value range: an integer no less than 0 **Atomic service API**: This API can be used in atomic services since API version 11. |
| maskColor10+ | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Custom mask color. Default value: **0x33000000** **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 11. |
| maskRect10+ | [Rectangle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-alert-dialog-box#rectangle8) | No | Yes | Area of the dialog mask. Events within the mask area are not passed through, while events outside the mask area are passed through. Default value: **{ x: 0, y: 0, width: '100%', height: '100%' }** **Note:** When **showInSubWindow** is **true**, **maskRect** does not take effect. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 11. |
| openAnimation10+ | [AnimateParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-explicit-animation#animateparam) | No | Yes | Parameters for customizing the animation effect when the dialog is displayed. If not set, the system default display animation is used. **Note:** The default value of **tempo** is **1**. When a value less than or equal to 0 is set, the default value is used. The default value of **iterations** is **1**, which means the animation plays once by default. When set to other values, the default value is used. **playMode** controls the animation playback mode. The default value is **PlayMode.Normal**. When set to other values, the default value is used. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 11. |
| closeAnimation10+ | [AnimateParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-explicit-animation#animateparam) | No | Yes | Parameters for customizing the animation effect when the dialog is closed. **Note:** The default value of **tempo** is **1**. When a value less than or equal to 0 is set, the default value is used. The default value of **iterations** is **1**, which means the animation plays once by default. When set to other values, the default value is used. **playMode** controls the animation playback mode. The default value is **PlayMode.Normal**. When set to other values, the default value is used. During page transition, it is recommended to use the default closing animation. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 11. |
| showInSubWindow10+ | boolean | No | Yes | Whether to display the dialog in a subwindow when it needs to be displayed outside the main window. The value **true** means to display the dialog in a subwindow. Default value: **false**, which means the dialog is displayed within the application rather than in an independent subwindow. **Note:** A dialog with **showInSubWindow** set to **true** cannot trigger the display of another dialog with **showInSubWindow** set to **true**. It is not recommended to use **CalendarPicker**, **CalendarPickerDialog**, **DatePickerDialog**, **TextPickerDialog**, **TimePickerDialog**, or **Toast** components in a dialog with **showInSubWindow** set to **true**, because the dialog affects the behavior of these components. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 11. |
| displayModeInSubWindow | [DialogDisplayMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#dialogdisplaymode) | No | Yes | Display mode of the dialog in the subwindow. For details about the value range and display effects, see [DialogDisplayMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#dialogdisplaymode). For example, **SCREEN_BASED** means the dialog is displayed centered on the screen, and **WINDOW_BASED** means the dialog is displayed centered in the application window. Default value: **DialogDisplayMode.SCREEN_BASED** **Note:** This takes effect only when **showInSubWindow** is set to **true**. **Since:** 26.0.0 **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 26.0.0. |
| backgroundColor10+ | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Color of the dialog background. Default value: **Color.Transparent** **Note:** If the background color of the content builder is also set, **backgroundColor** is overridden by the background color of the content builder. **backgroundColor** is superimposed with the blur attribute **backgroundBlurStyle** to produce an effect. If the result does not meet expectations, set **backgroundBlurStyle** to **BlurStyle.NONE** to cancel the blur. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 11. |
| cornerRadius10+ | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) \| [BorderRadiuses](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#borderradiuses9) | No | Yes | Corner radius of the board. The radius of the four corners can be set separately. Default value: { topLeft: '32vp', topRight: '32vp', bottomLeft: '32vp', bottomRight: '32vp' } **Note**: The default board corner radius of the custom dialog box is 32 vp. To use the **cornerRadius** attribute, use it together with the [borderRadius](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderradius) attribute. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 11. |
| isModal11+ | boolean | No | Yes | Whether the dialog is a modal window. The value **true** means the dialog is a modal window with a mask, and interaction with other components around the dialog is not allowed, that is, events cannot be passed through the mask area. The value **false** means the dialog is a non-modal window without a mask, and interaction with other components around the dialog is allowed. Default value: **true** **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 12. |
| onWillDismiss12+ | Callback<[DismissDialogAction](#dismissdialogaction12)> | No | Yes | Callback for interactive dismissal. **Note:** 1. When the user performs interactive dismissal operations such as tapping the mask, swiping (left/right), tapping the Back button, or pressing the keyboard ESC key, if this callback is registered, the dialog is not dismissed immediately. In the callback, the reason can be used to obtain the operation type that blocks the dialog dismissal, so as to determine whether the dialog can be dismissed based on the reason. The reason returned by the current component does not support the **CLOSE_BUTTON** enum value. 2. In the **onWillDismiss** callback, **onWillDismiss** interception cannot be performed again. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 12. |
| borderWidth12+ | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) \| [EdgeWidths](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edgewidths9) | No | Yes | Border width of the dialog box board. The width of the four borders can be set separately. Default value: **0**. Percentage parameter mode: the border width of the dialog box is set as a percentage of the width of the parent element dialog box. When the left and right borders of the dialog box are greater than the dialog box width, and the top and bottom borders are greater than the dialog box height, the display may not meet expectations. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 12. |
| borderColor12+ | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) \| [EdgeColors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edgecolors9) | No | Yes | Border color of the dialog box board. Default value: **Color.Black** To use the **borderColor** attribute, use it together with the **borderWidth** attribute. When **borderWidth** is **0**, **borderColor** does not take effect. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 12. |
| borderStyle12+ | [BorderStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#borderstyle) \| [EdgeStyles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edgestyles9) | No | Yes | Border style of the dialog box board. Default value: **BorderStyle.Solid** To use the **borderStyle** attribute, use it together with the **borderWidth** attribute. When **borderWidth** is **0**, **borderStyle** does not take effect. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 12. |
| width12+ | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Width of the dialog background. **Note:** - Default maximum dialog width: 400 vp. - Percentage parameter method: The width of the dialog is adjusted smaller or larger based on the width of the window where it is located. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 12. |
| height12+ | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Height of the dialog background. **Note:** - Default maximum dialog height: 0.9 × (window height - safe area). - Percentage parameter method: the height of the dialog is adjusted smaller or larger based on (window height - safe area). **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 12. |
| shadow12+ | [ShadowOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadowoptions) \| [ShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadowstyle10) | No | Yes | Shadow of the dialog box board. On 2-in-1 devices, in the default scenario, the focused shadow value is **ShadowStyle.OUTER_FLOATING_MD**, and the unfocused shadow value is **ShadowStyle.OUTER_FLOATING_SM**. Other devices have no shadow by default. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 12. |
| backgroundBlurStyle12+ | [BlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#blurstyle9) | No | Yes | Blur material of the dialog background. Default value: **BlurStyle.NONE** since API version 26.0.0, and **BlurStyle.COMPONENT_ULTRA_THICK** before API version 26.0.0. **Note:** Set this to **BlurStyle.NONE** to disable background blur. When **backgroundBlurStyle** is set to a value other than **NONE**, do not set **backgroundColor**; otherwise, the color display will not meet expectations. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 12. |
| backgroundBlurStyleOptions19+ | [BackgroundBlurStyleOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyleoptions10) | No | Yes | Background blur effect. For the default value, see the **BackgroundBlurStyleOptions** description. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 19. |
| backgroundEffect19+ | [BackgroundEffectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundeffectoptions11) | No | Yes | Background effect parameters. For the default value, see the **BackgroundEffectOptions** description. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 19. |
| keyboardAvoidMode12+ | [KeyboardAvoidMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup#keyboardavoidmode12) | No | Yes | Whether the dialog automatically avoids the soft keyboard when it is pulled up. Default value: **KeyboardAvoidMode.DEFAULT** **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 12. |
| enableHoverMode14+ | boolean | No | Yes | Whether to respond to the hover state. The value **true** means to respond to the hover state, and **false** means not to respond to the hover state. Default value: **false**, which means no response by default. **Note:** On PCs/2-in-1 devices, the dialog is displayed in the upper half of the screen by default. When **enableHoverMode** is set to **true**, the dialog can be displayed in the lower half of the screen by setting the **hoverModeArea** parameter. On other devices, when **enableHoverMode** is set to **true**, the dialog is displayed in the lower half of the screen by default, and can be displayed in the upper half of the screen by setting the **hoverModeArea** parameter. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 14. |
| hoverModeArea14+ | [HoverModeAreaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#hovermodeareatype14) | No | Yes | Default display area of the dialog in the hover state. Default value: **HoverModeAreaType.BOTTOM_SCREEN**. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 14. |
| onWillAppear19+ | Callback<void> | No | Yes | Event callback before the dialog display animation. **Note:** 1. The normal sequence is: **onWillAppear**>>**onDidAppear**>>**onWillDisappear**>>**onDidDisappear**. 2. A callback event that changes the dialog display effect set in **onWillAppear** takes effect on the second display. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 19. |
| onDidAppear19+ | Callback<void> | No | Yes | Event callback after the dialog is displayed. **Note:** 1. The normal sequence is: **onWillAppear**>>**onDidAppear**>>**onWillDisappear**>>**onDidDisappear**. 2. A callback event that changes the dialog display effect set in **onDidAppear** takes effect on the second display. 3. When the dialog is quickly tapped to display and then closed, **onWillDisappear** takes effect before **onDidAppear**. 4. If the dialog is completely closed before the entry animation is completed, the animation is interrupted and **onDidAppear** is not triggered. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 19. |
| onWillDisappear19+ | Callback<void> | No | Yes | Event callback before the dialog exit animation. **Note:** 1. The normal sequence is: **onWillAppear**>>**onDidAppear**>>**onWillDisappear**>>**onDidDisappear**. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 19. |
| onDidDisappear19+ | Callback<void> | No | Yes | Event callback after the dialog disappears. **Note:** 1. The normal sequence is: **onWillAppear**>>**onDidAppear**>>**onWillDisappear**>>**onDidDisappear**. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 19. |
| keyboardAvoidDistance15+ | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Distance between the dialog and the keyboard after the dialog avoids the keyboard. **Note:** - Default value: **16vp**. - Default unit: vp. - This takes effect if and only if the **keyboardAvoidMode** attribute is set to **DEFAULT**. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 15. |
| levelMode15+ | [LevelMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#levelmode15) | No | Yes | Display level of the dialog. **Note:** - Default value: **LevelMode.OVERLAY**. - This takes effect if and only if the **showInSubWindow** attribute is set to **false**. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 15. |
| levelUniqueId15+ | number | No | Yes | Unique ID of the node under the level where the page-level dialog needs to be displayed. The Unique ID can be obtained through [getUniqueId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#getuniqueid12). Value range: a number greater than or equal to 0. **Note:** - This takes effect if and only if the **levelMode** attribute is set to **LevelMode.EMBEDDED**. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 15. |
| immersiveMode15+ | [ImmersiveMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#immersivemode15) | No | Yes | Mask effect of the in-page dialog. **Note:** - Default value: **ImmersiveMode.DEFAULT** - This takes effect if and only if the **levelMode** attribute is set to **LevelMode.EMBEDDED**. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 15. |
| levelOrder18+ | [LevelOrder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#levelorder18) | No | Yes | Display order of the dialog. **Note:** - Default value: **LevelOrder.clamp(0)** - Dynamic refresh of the order is not supported. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 18. |
| focusable19+ | boolean | No | Yes | Whether the dialog obtains focus. The value **true** means to obtain focus, and **false** means not to obtain focus. Default value: **true** **Note:** Only a dialog displayed over the current window can obtain focus. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API is supported in atomic services since API version 19. |
| systemMaterial | [SystemUiMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemuimaterial) | No | Yes | System material of the dialog box. **NOTE** - Default value: the [ImmersiveMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersiveoptions) object whose style in [ImmersiveOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersivematerial) is **ImmersiveStyle.ULTRA_THICK**. When set to **undefined**, the default value is used. - Different materials have different effects. This attribute affects the background color [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor), background blur [backgroundBlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyle9), background effect [backgroundEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundeffect11), border color [borderColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#bordercolor), border width [borderWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderwidth), and shadow [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow). When the system material is set, the above attributes do not take effect. **Since:** 26.0.0 **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 26.0.0. |

- Pressing the Back or ESC key closes the dialog box.
- If the dialog box reaches its maximum allowable height on the screen when avoiding the soft keyboard, it reduces its height to fit.
  It should be noted that this height adjustment is applied to the outermost container. If a child component within this container has been assigned a larger fixed height, since the container does not clip its content by default, parts of the dialog box may still be displayed off-screen.
- Use the custom dialog box to contain simple alert messages only. Do not use it as a page. When the dialog box avoids the soft keyboard, there is a 16 vp safe spacing between the two.
- For optimal visual experience, dialog box display and closing include default animations, though the animation duration may vary by device.
  Note: During animation playback, the page does not respond to touch, swipe, or click interactions. To disable default dialog box animations, set **duration** of both **openAnimation** and **closeAnimation** to **0**.
- In ArkUI, dialog boxes do not close automatically when you switch pages unless you manually call close. To enable a dialog box to be dismissed during page navigation, consider using the navigation subpage displayed in dialog mode or page-level dialog box.

#### DismissDialogAction12+

Defines the information about the dialog box dismissal.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### Properties

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| dismiss | Callback<void> | No | No | Callback invoked when the dialog is dismissed. You need to call it for exiting a dialog box. |
| reason | [DismissReason](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup#dismissreason12) | No | No | Reason why the dialog cannot be dismissed. Determine whether the dialog needs to be dismissed for different operations as required. |

#### Example

#### Example 1: Opening Nested Dialog Boxes

This example demonstrates how to open one or more custom dialog boxes within another custom dialog box.

```
// xxx.ets
@CustomDialog
struct CustomDialogExampleTwo {
  controllerTwo?: CustomDialogController;
  build() {
    Column() {
      Text('I'm the second dialog box')
        .fontSize(30)
        .height(100)
      Button('Close Second Dialog Box')
        .onClick(() => {
          if (this.controllerTwo != undefined) {
            this.controllerTwo.close();
          }
        })
        .margin(20)
    }
  }
}
@CustomDialog
@Component
struct CustomDialogExample {
  @Link textValue: string;
  @Link inputValue: string;
  dialogControllerTwo: CustomDialogController | null = new CustomDialogController({
    builder: CustomDialogExampleTwo(),
    alignment: DialogAlignment.Bottom,
    onWillDismiss:(dismissDialogAction: DismissDialogAction)=> {
      console.info(`reason= ${dismissDialogAction.reason}`);
      console.info('dialog onWillDismiss');
      if (dismissDialogAction.reason == DismissReason.PRESS_BACK) {
        dismissDialogAction.dismiss();
      }
      if (dismissDialogAction.reason == DismissReason.TOUCH_OUTSIDE) {
        dismissDialogAction.dismiss();
      }
    },
    offset: { dx: 0, dy: -25 } })
  controller?: CustomDialogController;
  // You can pass in multiple other controllers in the CustomDialog to open one or more other CustomDialogs in the CustomDialog. In this case, you must place the controller pointing to the self behind all controllers.
  cancel: () => void = () => {
  }
  confirm: () => void = () => {
  }

  build() {
    Column() {
      Text('Change text').fontSize(20).margin({ top: 10, bottom: 10 })
      TextInput({ placeholder: '', text: this.textValue }).height(60).width('90%')
        .onChange((value: string) => {
          this.textValue = value;
        })
      Text('Are you sure you want to change the text?').fontSize(16).margin({ bottom: 10 })
      Flex({ justifyContent: FlexAlign.SpaceAround }) {
        Button('No')
          .onClick(() => {
            if (this.controller != undefined) {
              this.controller.close();
              this.cancel();
            }
          }).backgroundColor(0xffffff).fontColor(Color.Black)
        Button('OK')
          .onClick(() => {
            if (this.controller != undefined) {
              this.inputValue = this.textValue;
              this.controller.close();
              this.confirm();
            }
          }).backgroundColor(0xffffff).fontColor(Color.Red)
      }.margin({ bottom: 10 })

      Button('Open Second Dialog Box')
        .onClick(() => {
          if (this.dialogControllerTwo != null) {
            this.dialogControllerTwo.open();
          }
        })
        .margin(20)
    }.borderRadius(10)
    // When using the border or cornerRadius attribute, use it together with the borderRadius attribute.
  }
}
@Entry
@Component
struct CustomDialogUser {
  @State textValue: string = ''
  @State inputValue: string = 'click me'
  dialogController: CustomDialogController | null = new CustomDialogController({
    builder: CustomDialogExample({
      cancel: ()=> { this.onCancel(); },
      confirm: ()=> { this.onAccept(); },
      textValue: this.textValue,
      inputValue: this.inputValue
    }),
    cancel: this.exitApp,
    autoCancel: true,
    onWillDismiss:(dismissDialogAction: DismissDialogAction)=> {
      console.info(`reason= ${dismissDialogAction.reason}`);
      console.info('dialog onWillDismiss');
      if (dismissDialogAction.reason == DismissReason.PRESS_BACK) {
        dismissDialogAction.dismiss();
      }
      if (dismissDialogAction.reason == DismissReason.TOUCH_OUTSIDE) {
        dismissDialogAction.dismiss();
      }
    },
    alignment: DialogAlignment.Bottom,
    offset: { dx: 0, dy: -20 },
    gridCount: 4,
    customStyle: false,
    cornerRadius: 10,
  })

  // Set dialogController to null when the custom component is about to be destroyed.
  aboutToDisappear() {
    this.dialogController = null; // Set dialogController to null.
  }

  onCancel() {
    console.info('Callback when the first button is clicked');
  }

  onAccept() {
    console.info('Callback when the second button is clicked');
  }

  exitApp() {
    console.info('Click the callback in the blank area');
  }
  build() {
    Column() {
      Button(this.inputValue)
        .onClick(() => {
          if (this.dialogController != null) {
            this.dialogController.open();
          }
        }).backgroundColor(0x317aff)
    }.width('100%').margin({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/8pK276dEQ6-SveCgVG_sKQ/en-us_image_0000002800271442.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BA3E74E53CAF112214C0CDE9F472107DA440085D8196F31C57A5E4D5FD89470)

#### Example 2: Opening a Dialog Box Outside the Main Window

This example demonstrates how to configure a dialog box to display outside the main window on a 2-in-1 device by setting [showInSubWindow](#customdialogcontrolleroptions) to **true**.

Since API version 26.0.0, the **displayModeInSubWindow** attribute is added to [CustomDialogControllerOptions](#customdialogcontrolleroptions).

```
// xxx.ets
@CustomDialog
struct CustomDialogExample {
  controller?: CustomDialogController;
  cancel: () => void = () => {
  }
  confirm: () => void = () => {
  }
  build() {
    Column() {
      Text('Dialog box outside the main window')
        .fontSize(30)
        .height(100)
      Button('Close')
        .onClick(() => {
          if (this.controller != undefined) {
            this.controller.close();
          }
        })
        .margin(20)
    }
  }
}
@Entry
@Component
struct CustomDialogUser {
  dialogController: CustomDialogController | null = new CustomDialogController({
    builder: CustomDialogExample({
      cancel: ()=> { this.onCancel(); },
      confirm: ()=> { this.onAccept(); }
    }),
    cancel: this.exitApp,
    autoCancel: true,
    onWillDismiss:(dismissDialogAction: DismissDialogAction)=> {
      console.info(`reason= ${dismissDialogAction.reason}`);
      console.info('dialog onWillDismiss');
      if (dismissDialogAction.reason == DismissReason.PRESS_BACK) {
        dismissDialogAction.dismiss();
      }
      if (dismissDialogAction.reason == DismissReason.TOUCH_OUTSIDE) {
        dismissDialogAction.dismiss();
      }
    },
    alignment: DialogAlignment.Center,
    offset: { dx: 0, dy: -20 },
    gridCount: 4,
    showInSubWindow: true,
    // Starting from API version 26.0.0, adds the displayModeInSubWindow attribute.
    displayModeInSubWindow: DialogDisplayMode.SCREEN_BASED,
    isModal: true,
    customStyle: false,
    cornerRadius: 10,
    focusable: true
  })
  // Set dialogController to null when the custom component is about to be destroyed.
  aboutToDisappear() {
    this.dialogController = null; // Set dialogController to null.
  }

  onCancel() {
    console.info('Callback when the first button is clicked');
  }

  onAccept() {
    console.info('Callback when the second button is clicked');
  }

  exitApp() {
    console.info('Click the callback in the blank area');
  }

  build() {
    Column() {
      Button('Click Me')
        .onClick(() => {
          if (this.dialogController != null) {
            this.dialogController.open();
          }
        }).backgroundColor(0x317aff)
    }.width('100%').margin({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/WEh03Ur0Tfmaky64pk5-3Q/en-us_image_0000002800111510.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=20EC053EB6F449443C1646929DCE9C3ABB339A6D91CAAEC005A1477199296554)

#### Example 3: Setting the Dialog Box Style

This example demonstrates the style of **CustomDialog**, including the width, height, background color, and shadow.

```
// xxx.ets
@CustomDialog
struct CustomDialogExample {
  controller?: CustomDialogController;
  cancel: () => void = () => {
  }
  confirm: () => void = () => {
  }
  build() {
    Column() {
      Text('This is a custom dialog box')
        .fontSize(30)
        .height(100)
      Button('Close')
        .onClick(() => {
          if (this.controller != undefined) {
            this.controller.close();
          }
        })
        .margin(20)
    }
  }
}
@Entry
@Component
struct CustomDialogUser {
  dialogController: CustomDialogController | null = new CustomDialogController({
    builder: CustomDialogExample({
      cancel: ()=> { this.onCancel(); },
      confirm: ()=> { this.onAccept(); }
    }),
    cancel: this.exitApp,
    autoCancel: true,
    onWillDismiss:(dismissDialogAction: DismissDialogAction)=> {
      console.info(`reason= ${dismissDialogAction.reason}`);
      console.info('dialog onWillDismiss');
      if (dismissDialogAction.reason == DismissReason.PRESS_BACK) {
        dismissDialogAction.dismiss();
      }
      if (dismissDialogAction.reason == DismissReason.TOUCH_OUTSIDE) {
        dismissDialogAction.dismiss();
      }
    },
    alignment: DialogAlignment.Center,
    offset: { dx: 0, dy: -20 },
    customStyle: false,
    cornerRadius: 20,
    width: 300,
    height: 200,
    borderWidth: 1,
    borderStyle: BorderStyle.Dashed,// borderStyle must be used with borderWidth in pairs.
    borderColor: Color.Blue,// borderColor must be used with borderWidth in pairs.
    backgroundColor: Color.White,
    shadow: ({ radius: 20, color: Color.Grey, offsetX: 50, offsetY: 0}),
  })
  // Set dialogController to null when the custom component is about to be destroyed.
  aboutToDisappear() {
    this.dialogController = null; // Set dialogController to null.
  }

  onCancel() {
    console.info('Callback when the first button is clicked');
  }

  onAccept() {
    console.info('Callback when the second button is clicked');
  }

  exitApp() {
    console.info('Click the callback in the blank area');
  }

  build() {
    Column() {
      Button('Click Me')
        .onClick(() => {
          if (this.dialogController != null) {
            this.dialogController.open();
          }
        }).backgroundColor(0x317aff)
    }.width('100%').margin({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/bhGc5f3fTJyapjEbDi272w/en-us_image_0000002828551397.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=249D7992BFDB51CEBBD42D84EA3D31ABD45BE1FF64D771DFA0805BDFA57C7ADA)

#### Example 4: Configuring a Dialog Box in the Hover State

This example demonstrates how to set the layout area of a dialog box in hover mode on a foldable device.

```
@CustomDialog
@Component
struct CustomDialogExample {
  @Link textValue: string;
  @Link inputValue: string;
  controller?: CustomDialogController;

  build() {
    Column() {
      Text('Change text').fontSize(20).margin({ top: 10, bottom: 10 })
      TextInput({ placeholder: '', text: this.textValue }).height(60).width('90%')
        .onChange((value: string) => {
          this.textValue = value;
        })
      Text('Are you sure you want to change the text?').fontSize(16).margin({ bottom: 10 })
      Flex({ justifyContent: FlexAlign.SpaceAround }) {
        Button('No')
          .onClick(() => {
            if (this.controller != undefined) {
              this.controller.close();
            }
          }).backgroundColor(0xffffff).fontColor(Color.Black)
        Button('OK')
          .onClick(() => {
            if (this.controller != undefined) {
              this.inputValue = this.textValue;
              this.controller.close();
            }
          }).backgroundColor(0xffffff).fontColor(Color.Red)
      }.margin({ bottom: 10 })
    }.borderRadius(10)
    // When using the border or cornerRadius attribute, use it together with the borderRadius attribute.
  }
}
@Entry
@Component
struct CustomDialogUser {
  @State textValue: string = '';
  @State inputValue: string = 'click me';
  dialogController: CustomDialogController | null = new CustomDialogController({
    builder: CustomDialogExample({
      textValue: this.textValue,
      inputValue: this.inputValue
    }),
    cancel: this.exitApp,
    autoCancel: true,
    onWillDismiss: (dismissDialogAction: DismissDialogAction)=> {
      console.info(`reason= ${dismissDialogAction.reason}`);
      console.info('dialog onWillDismiss');
      if (dismissDialogAction.reason == DismissReason.PRESS_BACK) {
        dismissDialogAction.dismiss();
      }
      if (dismissDialogAction.reason == DismissReason.TOUCH_OUTSIDE) {
        dismissDialogAction.dismiss();
      }
    },
    alignment: DialogAlignment.Bottom,
    offset: { dx: 0, dy: -20 },
    gridCount: 4,
    customStyle: false,
    cornerRadius: 10,
    enableHoverMode: true,
    hoverModeArea: HoverModeAreaType.TOP_SCREEN
  })

  // Set dialogController to null when the custom component is about to be destroyed.
  aboutToDisappear() {
    this.dialogController = null; // Set dialogController to null.
  }

  exitApp() {
    console.info('Click the callback in the blank area');
  }

  build() {
    Column() {
      Button(this.inputValue)
        .onClick(() => {
          if (this.dialogController != null) {
            this.dialogController.open();
          }
        }).backgroundColor(0x317aff)
    }.width('100%').margin({ top: 5 })
  }
}
```

#### Example 5: Obtaining the Dialog Box State

This example demonstrates how to call [getState](#getstate20) in [CustomDialogController](#customdialogcontroller) to obtain the current status of the dialog box.

The **getState** API is added to **CustomDialogController** since API version 20.

```
// xxx.ets
@CustomDialog
struct CustomDialogExample {
  controller?: CustomDialogController

  build() {
    Column() {
      Button("Check Status: Custom Component Controller")
        .onClick(() => {
          if (this.getDialogController() != undefined) {
            console.info('state:' + this.getDialogController().getState())
          } else {
            console.info('state: no exist')
          }
        }).margin(20)
      Button('Check Status: CustomDialogController')
        .onClick(() => {
          console.info('state:' + this.controller?.getState())
        }).margin(20)
      Button('Close')
        .onClick(() => {
          if (this.getDialogController() != undefined) {
            this.getDialogController().close()
          }
        }).margin(20)
      
    }
  }
}

@Entry
@Component
struct CustomDialogUser {
  @State bg: ResourceColor = Color.Green
  dialogController: CustomDialogController | null = new CustomDialogController({
    builder: CustomDialogExample({
    }),
    autoCancel: false
  })

  build() {
    Column() {
      Button('Click Me')
        .onClick(() => {
          if (this.dialogController != null) {
            this.dialogController.open()
          }
        }).backgroundColor(0x317aff)
    }.width('100%').margin({ top: 5 })
    .backgroundColor(this.bg)
  }
}
```

#### Example 6: Using @Link and @Consume to Listen for Data Changes

This example uses @[Link](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-link) and @[Consume](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-provide-and-consume) to implement two-way data binding between the page and the dialog box.

```
@CustomDialog
@Component
struct CustomDialogExample {
  @Link textValue: string;
  @Consume inputValue: string;
  controller?: CustomDialogController;

  cancel: () => void = () => {
  }
  confirm: () => void = () => {
  }

  build() {
    Column() {
      Text('Change text').fontSize(20).margin({ top: 10, bottom: 10 })
      TextInput({ placeholder: '', text: this.textValue }).height(60).width('90%')
        .onChange((value: string) => {
          this.textValue = value;
        })
      Text('Whether to change a text?').fontSize(16).margin({ bottom: 10 })
      Flex({ justifyContent: FlexAlign.SpaceAround }) {
        Button('cancel')
          .onClick(() => {
            if (this.controller != undefined) {
              this.controller.close();
              this.cancel();
            }
          }).backgroundColor(0xffffff).fontColor(Color.Black)
        Button('confirm')
          .onClick(() => {
            if (this.controller != undefined) {
              this.inputValue = this.textValue;
              this.controller.close();
              this.confirm();
            }
          }).backgroundColor(0xffffff).fontColor(Color.Red)
      }.margin({ bottom: 10 })
    }.borderRadius(10)
  }
}
@Entry
@Component
struct CustomDialogUser {
  @State textValue: string = ''
  @Provide inputValue: string = 'click me'
  dialogController: CustomDialogController | null = new CustomDialogController({
    builder: CustomDialogExample({
      cancel: ()=> { this.onCancel(); },
      confirm: ()=> { this.onAccept(); },
      textValue: this.textValue
    }),
    cancel: this.exitApp,
    autoCancel: true,
    onWillDismiss:(dismissDialogAction: DismissDialogAction)=> {
      if (dismissDialogAction.reason == DismissReason.PRESS_BACK) {
        dismissDialogAction.dismiss();
      }
      if (dismissDialogAction.reason == DismissReason.TOUCH_OUTSIDE) {
        dismissDialogAction.dismiss();
      }
    },
    alignment: DialogAlignment.Center,
    offset: { dx: 0, dy: -20 },
    gridCount: 4,
    customStyle: false,
    cornerRadius: 10,
  })

  // Set dialogController to null when the custom component is about to be destroyed.
  aboutToDisappear() {
    this.dialogController = null; // Set dialogController to null.
  }

  onCancel() {
    console.info('Callback when the first button is clicked');
  }

  onAccept() {
    console.info('Callback when the second button is clicked');
  }

  exitApp() {
    console.info('Click the callback in the blank area');
  }
  build() {
    Column() {
      Button(this.inputValue)
        .onClick(() => {
          if (this.dialogController != null) {
            this.dialogController.open();
          }
        }).backgroundColor(0x317aff)
    }.width('100%').margin({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/hWPZZ_GyR2K0KytZxU4-3w/en-us_image_0000002828671333.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=20FDC93634ED3FF72E43D9F9AD90DDB751CA7778D8A6629F603D1DBD32B2FBC4)

#### Example 7: Customizing a Loading Dialog Box

This example uses [maskColor](#customdialogcontrolleroptions), [maskRect](#customdialogcontrolleroptions), and [LoadingProgress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-loadingprogress) to implement a loading dialog box and display the transparent transmission effect of events that are not in the **maskRect** area.

```
import { window } from '@kit.ArkUI';

@CustomDialog
@Component
struct LoadingDialogExample {
  controller?: CustomDialogController;
  cancel: () => void = () => {
  }
  confirm: () => void = () => {
  }

  build() {
    Column() {
      LoadingProgress().color(Color.Blue).layoutWeight(1)
    }.borderRadius(10).width(100).height(100)
  }
}

@Entry
@Component
struct CustomDialogUser {
  @State number: number = 0;
  dialogController: CustomDialogController | null = null;

  // Set dialogController to null when the custom component is about to be destroyed.
  aboutToDisappear() {
    this.dialogController = null; // Set dialogController to null.
  }

  onCancel() {
    console.info('Callback when the first button is clicked');
  }

  onAccept() {
    console.info('Callback when the second button is clicked');
  }

  exitApp() {
    console.info('Click the callback in the blank area');
  }

  build() {
    Column() {
      Button("click " + this.number).onClick(() => {
        this.number++;
      })
      Button("show loading dialog").onClick(() => {
        // Obtain a window object.
        let windowClass = window.getLastWindow(this.getUIContext().getHostContext());
        windowClass.then(window => {
          // Obtain the window information and set maskRect.
          let properties = window.getWindowProperties();
          let maskRect = {
            x: this.getUIContext().px2vp(properties.windowRect.left + 150),
            y: this.getUIContext().px2vp(properties.windowRect.top + 350),
            width: this.getUIContext().px2vp(properties.windowRect.width - 300),
            height: this.getUIContext().px2vp(properties.windowRect.height - 700)
          } as Rectangle
          if (this.dialogController == null) {
            this.dialogController = new CustomDialogController({
              builder: LoadingDialogExample({
                cancel: () => {
                  this.onCancel();
                },
                confirm: () => {
                  this.onAccept();
                },
              }),
              cancel: this.exitApp,
              maskRect: maskRect,
              autoCancel: false,
              maskColor: "#33AA0000",
              showInSubWindow: false,
              backgroundBlurStyle: BlurStyle.NONE,
              onWillDismiss: (dismissDialogAction: DismissDialogAction) => {
                if (dismissDialogAction.reason == DismissReason.PRESS_BACK) {
                  dismissDialogAction.dismiss();
                }
                if (dismissDialogAction.reason == DismissReason.TOUCH_OUTSIDE) {
                  dismissDialogAction.dismiss();
                }
              },
              alignment: DialogAlignment.Center,
              customStyle: false,
              cornerRadius: 10,
              openAnimation: { duration: 0, tempo: 0 },
              closeAnimation: { duration: 0, tempo: 0 }
            })
          }
          this.dialogController.close();
          this.dialogController.open();
        })
      }).backgroundColor(0x317aff)
    }.width('100%').margin({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/pjkzx9TsRVKGcjdLoaT0PA/en-us_image_0000002800271444.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6A24706E7CDDA163167A695111A0356353D8CB3F15A3305E7FFE8C57F151670)

#### Example 8: Adjusting Spacing Between the Dialog Box and the Soft Keyboard Without keyboardAvoidDistance

This example listens for keyboard changes and adjusts the bottom attribute of the layout [margin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#margin) to achieve the same effect as using [keyboardAvoidDistance](#customdialogcontrolleroptions) to adjust the spacing between the dialog box and the soft keyboard.

Since API version 15, the **keyboardAvoidDistance** attribute is added to **CustomDialogControllerOptions**.

```
import { window } from '@kit.ArkUI';

@CustomDialog
@Component
struct CustomDialogExample {
  @Link textValue: string;
  @Link inputValue: string;
  @Link isKeyboardShow: boolean
  @Link navigationBarHeight: number
  controller?: CustomDialogController;
  cancel: () => void = () => {
  }
  confirm: () => void = () => {
  }

  build() {
    Column() {
      Text('Change text').fontSize(20).margin({ top: 10, bottom: 10 })
      TextInput({ placeholder: '', text: this.textValue }).height(60).width('90%')
        .onChange((value: string) => {
          this.textValue = value;
        })
      Text('Whether to change a text?').fontSize(16).margin({ bottom: 10 })
      Flex({ justifyContent: FlexAlign.SpaceAround }) {
        Button('cancel')
          .onClick(() => {
            if (this.controller != undefined) {
              this.controller.close();
              this.cancel();
            }
          }).backgroundColor(0xffffff).fontColor(Color.Black)
        Button('confirm')
          .onClick(() => {
            if (this.controller != undefined) {
              this.inputValue = this.textValue;
              this.controller.close();
              this.confirm();
            }
          }).backgroundColor(0xffffff).fontColor(Color.Red)
      }.margin({ bottom: 10 })
    }.borderRadius(10)
    .margin({
      // Adjust the spacing (spacing between the keyboard and the dialog box is 16 vp) by using the keyboard.
      bottom: this.isKeyboardShow ? -16 : this.navigationBarHeight
    }).backgroundColor(Color.White)
  }
}

@Entry
@Component
struct CustomDialogUser {
  @State textValue: string = ''
  @State inputValue: string = 'click me'
  @State isKeyboardShow: boolean = false
  @State navigationBarHeight: number = 0
  windowClass: window.Window | null = null
  dialogController: CustomDialogController | null = new CustomDialogController({
    builder: CustomDialogExample({
      cancel: () => {
        this.onCancel();
      },
      confirm: () => {
        this.onAccept();
      },
      textValue: this.textValue,
      inputValue: this.inputValue,
      isKeyboardShow: this.isKeyboardShow,
      navigationBarHeight: this.navigationBarHeight
    }),
    cancel: this.exitApp,
    autoCancel: true,
    onWillDismiss: (dismissDialogAction: DismissDialogAction) => {
      if (dismissDialogAction.reason == DismissReason.PRESS_BACK) {
        dismissDialogAction.dismiss();
      }
      if (dismissDialogAction.reason == DismissReason.TOUCH_OUTSIDE) {
        dismissDialogAction.dismiss();
      }
    },
    alignment: DialogAlignment.Bottom,
    customStyle: true,
    cornerRadius: 10,
  })

  aboutToAppear(): void {
    let windowClass = window.getLastWindow(this.getUIContext().getHostContext());
    windowClass.then(win => {
      this.windowClass = win;
      // Obtain the height of the bottom navigation bar.
      let navigationArea = this.windowClass?.getWindowAvoidArea(window.AvoidAreaType.TYPE_NAVIGATION_INDICATOR);
      this.navigationBarHeight = navigationArea.bottomRect.height;
      // Listen for window avoidance area changes (such as keyboard display/hide), and dynamically adjust the spacing between the dialog box and the keyboard.
      this.windowClass?.on('avoidAreaChange', (data) => {
        if (data.type == window.AvoidAreaType.TYPE_KEYBOARD) {
          this.isKeyboardShow = data.area.bottomRect.height > 0;
        }
      })
    });
  }

  // Set dialogController to null when the custom component is about to be destroyed.
  aboutToDisappear() {
    this.dialogController = null; // Set dialogController to null.
    // Unregister the listener for window avoidance area change events to avoid memory leaks.
    this.windowClass?.off('avoidAreaChange')
  }

  onCancel() {
    console.info('Callback when the first button is clicked');
  }

  onAccept() {
    console.info('Callback when the second button is clicked');
  }

  exitApp() {
    console.info('Click the callback in the blank area');
  }

  build() {
    Column() {
      Button(this.inputValue)
        .onClick(() => {
          if (this.dialogController != null) {
            this.dialogController.open();
          }
        }).backgroundColor(0x317aff)
    }.width('100%').margin({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/-8-C88TySuuo7_l28EpePQ/en-us_image_0000002800111512.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE9887AEFA52E016D0092E488DDF84399761F98FEE80FACEBBCB85267C25954C)

#### Example 9: Configuring the Lifecycle Callback for the Dialog Box

This example demonstrates how to configure the lifecycle callbacks for the dialog box.

Since API version 19, the **onDidAppear**, **onDidDisappear**, **onWillAppear**, and **onWillDisappear** attributes are added to [CustomDialogControllerOptions](#customdialogcontrolleroptions).

```
// xxx.ets
@CustomDialog
struct CustomDialogExample1 {
  controller?: CustomDialogController
  cancel: () => void = () => {
  }
  confirm: () => void = () => {
  }
  build() {
    Column() {
      Text('Allow access to camera?')
        .fontSize(30)
        .height(100)
      Button('Close')
        .onClick(() => {
          if (this.controller != undefined) {
            this.controller.close();
          }
        })
        .margin(20)
    }
  }
}

@Entry
@Component
struct Example3 {
  @State log: string = 'Log information:';
  dialogController: CustomDialogController | null = new CustomDialogController({
    builder: CustomDialogExample1({
      cancel: ()=> { this.onCancel(); },
      confirm: ()=> { this.onAccept(); }
    }),
    cancel: this.exitApp,
    autoCancel: true,
    alignment: DialogAlignment.Bottom,
    onWillDismiss:(dismissDialogAction: DismissDialogAction)=> {
      console.info(`reason= ${dismissDialogAction.reason}`);
      console.info('dialog onWillDismiss');
      if (dismissDialogAction.reason == DismissReason.PRESS_BACK) {
        dismissDialogAction.dismiss();
      }
      if (dismissDialogAction.reason == DismissReason.TOUCH_OUTSIDE) {
        dismissDialogAction.dismiss();
      }
    },
    onDidAppear: () => {
      this.log += '# onDidAppear';
      console.info('CustomDialog,is onDidAppear!');
    },
    onDidDisappear: () => {
      this.log += '# onDidDisappear';
      console.info('CustomDialog,is onDidDisappear!');
    },
    onWillAppear: () => {
      this.log = 'Log information:onWillAppear';
      console.info('CustomDialog,is onWillAppear!');
    },
    onWillDisappear: () => {
      this.log += '# onWillDisappear';
      console.info('CustomDialog,is onWillDisappear!');
    },
    offset: { dx: 0, dy: -20 },
    customStyle: false,
  })
  onCancel() {
    console.info('CustomDialog Callback when the first button is clicked');
  }

  onAccept() {
    console.info('CustomDialog Callback when the second button is clicked');
  }

  exitApp() {
    console.info('CustomDialog Click the callback in the blank area');
  }
  build() {
    Column({ space: 5 }) {
      Button('CustomDialog')
        .onClick(() => {
          this.dialogController?.open();
        })
      Text(this.log).fontSize(30).margin({ top: 200 })
    }.width('100%').margin({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/5iYiWqQJR4m4qbSIJVHsRQ/en-us_image_0000002828551399.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=C325040BFB2CCD6F8EC8D602ECADB124D04A28A403519F79D2709F78EC22B48B)

#### Example 10: Implementing Dialog Boxes with Different customStyle Values

This example shows the effect of the dialog box content and the safe area under different values of [customStyle](#customdialogcontrolleroptions) when the alignment is [DialogAlignment.Bottom](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-alert-dialog-box#dialogalignment).

```
@CustomDialog
@Component
struct CustomStyleDialogExample {
  controller?: CustomDialogController;
  cancel: () => void = () => {
  }
  confirm: () => void = () => {
  }

  build() {
    Column().borderRadius(10).width(110).height(110).backgroundColor("#2787d9")
  }
}

@Entry
@Component
struct CustomDialogUser {
  @State customStyle: boolean = false;
  dialogController: CustomDialogController | null = null;

  // Set dialogController to null when the custom component is about to be destroyed.
  aboutToDisappear() {
    this.dialogController = null; // Set dialogController to null.
  }

  onCancel() {
    console.info('Callback when the first button is clicked');
  }

  onAccept() {
    console.info('Callback when the second button is clicked');
  }

  exitApp() {
    console.info('Click the callback in the blank area');
  }

  build() {
    Column() {
      Button('change  customStyle:' + this.customStyle).onClick(() => {
        this.customStyle = !this.customStyle;
      })
      Button('show dialog').onClick(() => {
        if (this.dialogController != null) {
          this.dialogController.close();
        }
        this.dialogController = new CustomDialogController({
          builder: CustomStyleDialogExample({
            cancel: () => {
              this.onCancel();
            },
            confirm: () => {
              this.onAccept();
            },
          }),
          cancel: this.exitApp,
          autoCancel: true,
          showInSubWindow: false,
          onWillDismiss: (dismissDialogAction: DismissDialogAction) => {
            if (dismissDialogAction.reason == DismissReason.PRESS_BACK) {
              dismissDialogAction.dismiss();
            }
            if (dismissDialogAction.reason == DismissReason.TOUCH_OUTSIDE) {
              dismissDialogAction.dismiss();
            }
          },
          alignment: DialogAlignment.Bottom,
          customStyle: this.customStyle,
          cornerRadius: 10,
          openAnimation: { duration: 0, tempo: 0 },
          closeAnimation: { duration: 0, tempo: 0 }
        })
        this.dialogController.open();
      }).margin({ top: 5 })
    }.width('100%').margin({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/zaGYm3LCTV2Hno6ZOawiPQ/en-us_image_0000002828671335.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=2304ACEB51A8161B143A8464B1C26AC97C252AD3216048F9A98A8F6BDC95BC72)

#### Example 11: Customizing the Background Blur Effect

This example demonstrates how to customize the background blur effect by configuring [backgroundBlurStyleOptions](#customdialogcontrolleroptions).

Since API version 19, the **backgroundBlurStyleOptions** attribute is added to [CustomDialogControllerOptions](#customdialogcontrolleroptions).

```
@CustomDialog
struct CustomDialogExample {
  controller?: CustomDialogController;

  build() {
    Column() {
      Text('This is a custom dialog box')
        .fontSize(30)
        .height(100)
      Button('Close')
        .onClick(() => {
          if (this.controller != undefined) {
            this.controller.close();
          }
        })
        .margin(20)
    }
  }
}

@Entry
@Component
struct CustomDialogUser {
  dialogController: CustomDialogController | null = new CustomDialogController({
    builder: CustomDialogExample(),
    backgroundColor: undefined,
    backgroundBlurStyle: BlurStyle.Thin,
    backgroundBlurStyleOptions: {
      colorMode: ThemeColorMode.LIGHT,
      adaptiveColor: AdaptiveColor.AVERAGE,
      scale: 1,
      blurOptions: { grayscale: [20, 20] },
    },
  })

  build() {
    Stack({ alignContent: Alignment.Top }) {
      // Replace $r('app.media.bg') with the image resource file you use.
      Image($r('app.media.bg'))
      Column() {
        Button('CustomDialog')
          .margin(20)
          .onClick(() => {
            if (this.dialogController != null) {
              this.dialogController.open();
            }
          })
      }.width('100%')
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/-E0pIUmPTyy_LNvzVI331A/en-us_image_0000002800271446.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=692101BF9810620958304A607731A070198ED7127160DD010E643D34A9952FC5)

#### Example 12: Customizing the Background Effect

This example demonstrates how to customize the background effect by configuring [backgroundEffect](#customdialogcontrolleroptions).

Since API version 19, the **backgroundEffect** attribute is added to [CustomDialogControllerOptions](#customdialogcontrolleroptions).

```
@CustomDialog
struct CustomDialogExample {
  controller?: CustomDialogController;

  build() {
    Column() {
      Text('This is a custom dialog box')
        .fontSize(30)
        .height(100)
      Button('Close')
        .onClick(() => {
          if (this.controller != undefined) {
            this.controller.close();
          }
        })
        .margin(20)
    }
  }
}

@Entry
@Component
struct CustomDialogUser {
  dialogController: CustomDialogController | null = new CustomDialogController({
    builder: CustomDialogExample(),
    backgroundColor: undefined,
    backgroundBlurStyle: BlurStyle.Thin,
    backgroundEffect: {
      radius: 60,
      saturation: 0,
      brightness: 1,
      color: Color.White,
      blurOptions: { grayscale: [20, 20] }
    },
  })

  build() {
    Stack({ alignContent: Alignment.Top }) {
      // Replace $r('app.media.bg') with the image resource file you use.
      Image($r('app.media.bg'))
      Column() {
        Button('CustomDialog')
          .margin(20)
          .onClick(() => {
            if (this.dialogController != null) {
              this.dialogController.open();
            }
          })
      }.width('100%')
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/Oor_cycVQB29N-bRETmjlA/en-us_image_0000002800111514.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=25E651DFCA58A55D497189CF8F94EED1C8FDC9CFEDAD9133768EA9C1BFBB5716)

#### Example 13: Dynamically Updating the Custom Dialog Box Width

This example demonstrates how to dynamically update the custom dialog box width by synchronizing the custom component's width with a state variable.

```
@CustomDialog
struct CustomDialogExample {
  controller?: CustomDialogController;
  @Link currentWidth: number;

  build() {
    Column() {
      Text('This is a custom dialog box')
        .fontSize(30)
        .height(100)
      Button('Close')
        .onClick(() => {
          if (this.controller != undefined) {
            this.controller.close();
          }
        })
        .margin(20)
    }
    .borderRadius(32)
    .backgroundColor(Color.White)
    .shadow(ShadowStyle.OUTER_DEFAULT_SM)
    .width(this.currentWidth + "%")
  }
}

@Entry
@Component
struct CustomDialogUser {
  @State currentWidth: number = 0
  dialogController: CustomDialogController | null = new CustomDialogController({
    builder: CustomDialogExample({ currentWidth: this.currentWidth }),
    customStyle: true,
    isModal: false,
  })

  build() {
    Column() {

      Row() {
        Text("Width:")
          .height(50)
        Slider({ min: 60, max: 100, step: 5 })
          .showTips(true, this.currentWidth + '%')
          .onChange((value: number) => {
            this.currentWidth = value;
          }).width(200)
      }

      Button('CustomDialog')
        .margin(20)
        .onClick(() => {
          if (this.dialogController != null) {
            this.dialogController.open();
          }
        })
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/cFY5JM60RJyaQLITugytBA/en-us_image_0000002828551401.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F6026D709E200F65F4FEF353C9A34AC3786821A875EDDD44836D642F5356186)

#### Example 14: Setting the Immersive Light Effect of a Dialog

This example uses [systemMaterial](#customdialogcontrolleroptions) to set the system material of a component, implementing the immersive light effect. After the system material is applied, the **CustomDialog** exhibits nonlinear deformation and edge light flow during its display.

The illustration for this example shows the strong effect on a high-computing-power device. The immersive light effect of the component is adaptively adjusted based on the device computing power and the immersive light effect set by the user in the system, so you do not need to perform additional adaptation.

Since API version 26.0.0, the **systemMaterial** attribute is added in [CustomDialogControllerOptions](#customdialogcontrolleroptions).

```
import { uiMaterial } from '@kit.ArkUI';

@CustomDialog
struct CustomDialogExample {
  controller?: CustomDialogController;

  build() {
    Column() {
      Text('This is a custom dialog box')
        .fontSize(30)
        .height(100)
      Button('Click me to close the dialog box')
        .onClick(() => {
          if (this.controller != undefined) {
            this.controller.close();
          }
        })
        .margin(20)
    }
  }
}

@Entry
@Component
struct CustomDialogUser {
  dialogController: CustomDialogController | null = new CustomDialogController({
    builder: CustomDialogExample(),
    systemMaterial: new uiMaterial.ImmersiveMaterial({ style: uiMaterial.ImmersiveStyle.ULTRA_THICK })
  })

  build() {
    Stack({ alignContent: Alignment.Top }) {
      Column() {
        Button('CustomDialog')
          .margin(20)
          .onClick(() => {
            if (this.dialogController != null) {
              this.dialogController.open();
            }
          })
      }
      .height('100%')
      .width('100%')
      // Replace with the actual resource file.
      .backgroundImage($r("app.media.img"))
      .backgroundImageSize({width: '100%', height: '100%'})
    }
  }
}
```

Menu without system material

Menu with system material
