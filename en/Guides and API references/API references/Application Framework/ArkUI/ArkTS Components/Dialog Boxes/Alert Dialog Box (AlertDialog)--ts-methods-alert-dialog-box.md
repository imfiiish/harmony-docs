---
title: "Alert Dialog Box (AlertDialog)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-alert-dialog-box
fileName: ts-methods-alert-dialog-box
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Dialog Boxes"
updated: "2026-12-02 11:56:14"
---
# Alert Dialog Box (AlertDialog)

You can set the text content and response callback for an alert dialog box.

The initial APIs of this module are supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

The functionality of this module depends on UI context. This means that the APIs of this module cannot be used where [the UI context is ambiguous](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context). For details, see [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).

#### AlertDialogParam

Enumerates the alert dialog box styles.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| title | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Dialog title. Default value: no title is displayed when it is not set. Before API version 20, the dialog title is left-aligned. Since API version 20, the dialog title is center-aligned. **Atomic service API:** This API can be used in atomic services since API version 11. |
| subtitle10+ | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Dialog subtitle. Default value: no subtitle is displayed when it is not set. Before API version 20, the dialog subtitle is left-aligned. Since API version 20, the dialog subtitle is center-aligned. **Atomic service API:** This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only in the stage model. |
| message | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | No | Content of the dialog box. Prior to API version 20: The content of the dialog box is left-aligned. API version 20 and later: The content of the dialog box is center-aligned. **Atomic service API**: This API can be used in atomic services since API version 11. |
| autoCancel | boolean | No | Yes | Whether to close the dialog box when the mask is tapped. The value **true** means to close the dialog box, and **false** means not to close it. Default value: **true** **Atomic service API:** This API can be used in atomic services since API version 11. |
| cancel | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | No | Yes | Callback invoked when the dialog box is closed by tapping the mask. **Atomic service API:** This API can be used in atomic services since API version 11. |
| alignment | [DialogAlignment](#dialogalignment) | No | Yes | Alignment mode of the dialog box in the vertical direction. Default value: **DialogAlignment.Default** **Atomic service API**: This API can be used in atomic services since API version 11. **NOTE** If **showInSubWindow** is set to **true** in **UIExtension**, the dialog box is aligned with the host window based on **UIExtension**. |
| offset | [Offset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#offset) | No | Yes | Offset of the dialog box relative to the alignment position. dx indicates the horizontal offset, where a positive value means offset to the right and a negative value means offset to the left; dy indicates the vertical offset, where a positive value means offset downward and a negative value means offset upward. Default value: **{ dx: 0 , dy: 0 }** Unit: vp **Atomic service API:** This API can be used in atomic services since API version 11. |
| gridCount | number | No | Yes | Number of grid columns occupied by the dialog box container width. The grid count is a relative unit of the dialog box width. A larger value means a wider dialog box. Default value: **4** Value range: an integer greater than or equal to 0. **Atomic service API:** This API can be used in atomic services since API version 11. |
| maskRect10+ | [Rectangle](#rectangle8) | No | Yes | Dialog mask area. Events within the mask area are not passed through, and events outside the mask area are passed through. Default value: **{ x: 0, y: 0, width: '100%', height: '100%' }** **NOTE** When **showInSubWindow** is **true**, **maskRect** does not take effect. **Atomic service API:** This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only in the stage model. |
| showInSubWindow11+ | boolean | No | Yes | Whether to display the dialog box in a subwindow when it needs to be displayed outside the main window. The value **true** means to display the dialog box in a subwindow. Default value: **false**, the dialog box is displayed within the app instead of in an independent subwindow. **Note:** A dialog box with **showInSubWindow** set to **true** cannot trigger the display of another dialog box with **showInSubWindow** set to **true**. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| isModal11+ | boolean | No | Yes | Whether the dialog box is a modal window. A modal window has a mask, while a non-modal window does not. When the value is **true**, the dialog box is a modal window with a mask. When the value is **false**, the dialog box is a non-modal window without a mask. Default value: **true**, in which case the dialog box has a mask. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| backgroundColor11+ | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Dialog backdrop color. Default value: **Color.Transparent** **NOTE** **backgroundColor** is superimposed with the blur attribute **backgroundBlurStyle** to produce an effect. If the result does not meet expectations, set **backgroundBlurStyle** to **BlurStyle.NONE** to cancel the blur. When the system material **systemMaterial** is set, **backgroundColor** does not take effect. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| backgroundBlurStyle11+ | [BlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#blurstyle9) | No | Yes | Dialog backdrop blur material. Default value: **BlurStyle.NONE** since API version 26.0.0, and **BlurStyle.COMPONENT_ULTRA_THICK** before API version 26.0.0. **NOTE** Set this attribute to **BlurStyle.NONE** to disable background blur. When **backgroundBlurStyle** is set to a value other than **NONE**, do not set **backgroundColor**; otherwise, the color display will not meet expectations. When the system material **systemMaterial** is set, **backgroundBlurStyle** does not take effect. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| backgroundBlurStyleOptions19+ | [BackgroundBlurStyleOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyleoptions10) | No | Yes | Dialog backdrop blur effect. For the default value, see the **BackgroundBlurStyleOptions** type description. **Atomic service API:** This API can be used in atomic services since API version 19. **Model restriction:** This API can be used only in the stage model. |
| backgroundEffect19+ | [BackgroundEffectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundeffectoptions11) | No | Yes | Dialog backdrop effect parameter. When the system material **systemMaterial** is set, **backgroundEffect** does not take effect. For the default value, see the **BackgroundEffectOptions** type description. **Atomic service API:** This API can be used in atomic services since API version 19. **Model restriction:** This API can be used only in the stage model. |
| onWillDismiss12+ | Callback<[DismissDialogAction](#dismissdialogaction12)> | No | Yes | Interactive close callback. When the user performs interactive close operations such as tapping the mask, swiping (left/right), pressing the three-key back button, or pressing the keyboard ESC key, if this callback is registered, the dialog box is not closed immediately. **NOTE** 1. In the callback, the operation type that blocks the dialog box from closing can be obtained through reason, so that whether the dialog box can be closed can be determined based on the reason. A typical scenario is that when there is unsaved form data in the dialog box, the closure is intercepted and the user is prompted to save. The reason returned by the current component does not support the **CLOSE_BUTTON** enum value. 2. In the **onWillDismiss** callback, **onWillDismiss** interception cannot be performed again. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| cornerRadius12+ | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) \| [BorderRadiuses](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#borderradiuses9) \| [LocalizedBorderRadiuses](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizedborderradiuses12) | No | Yes | Corner radius of the backdrop. The radius of the four corners can be set separately. Default value: **{ topLeft: '32vp', topRight: '32vp', bottomLeft: '32vp', bottomRight: '32vp' }** The corner radius is limited by the component size. The maximum value is half of the component width or height. If the value is negative, the default value is used. Percentage parameter: the corner radius of the dialog box is set as a percentage of the width and height of the parent dialog box. **NOTE** When the **cornerRadius** attribute type is **LocalizedBorderRadiuses**, the layout order can be changed according to the language habit. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| transition12+ | [TransitionEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-transition-animation-component#transitioneffect10) | No | Yes | Transition effect for the display and exit of the dialog box. **NOTE** 1. If this attribute is not set, the default display/exit animation is used. 2. If the back key is pressed during the display animation, the display animation is interrupted and the exit animation is executed. The animation effect is the result of superimposing the curves of the display animation and the exit animation. 3. If the back key is pressed during the exit animation, the exit animation is not interrupted and continues to execute. Pressing the back key again exits the app. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| width12+ | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Width of the dialog box backdrop. **NOTE** - Default maximum dialog width: **400vp**. - Percentage parameter: the reference width of the dialog box is the width of the window where it is located, and the width is adjusted smaller or larger based on this. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| height12+ | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Height of the dialog box backdrop. **NOTE** - Default maximum dialog height: 0.9 × (window height - safe area). - Percentage parameter: the reference height of the dialog box is (window height - safe area), and the height is adjusted smaller or larger based on this. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| borderWidth12+ | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) \| [EdgeWidths](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edgewidths9) \| [LocalizedEdgeWidths](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizededgewidths12) | No | Yes | Width of the four borders separately. When the system material **systemMaterial** is set, **borderWidth** does not take effect. Default value: **0** Percentage parameter: the border width of the dialog box is set as a percentage of the width of the dialog box backdrop itself. When the left and right borders of the dialog box are greater than the dialog box width, and the top and bottom borders are greater than the dialog box height, the display may not meet expectations. **NOTE** When the **borderWidth** attribute type is **LocalizedEdgeWidths**, the layout order can be changed according to the language habit. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| borderColor12+ | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) \| [EdgeColors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edgecolors9) \| [LocalizedEdgeColors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizededgecolors12) | No | Yes | Border color of the dialog box backdrop. When the system material **systemMaterial** is set, **borderColor** does not take effect. Default value: **Color.Black** If the **borderColor** attribute is used, it must be used together with the **borderWidth** attribute. **NOTE** When the **borderColor** attribute type is **LocalizedEdgeColors**, the layout order can be changed according to the language habit. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| borderStyle12+ | [BorderStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#borderstyle) \| [EdgeStyles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edgestyles9) | No | Yes | Border style of the dialog box backdrop. Default value: **BorderStyle.Solid** If the **borderStyle** attribute is used, it must be used together with the **borderWidth** attribute. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| shadow12+ | [ShadowOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadowoptions) \| [ShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadowstyle10) | No | Yes | Shadow of the dialog box backdrop. When the device is a 2-in-1 device, in the default scenario, the focused shadow value is **ShadowStyle.OUTER_FLOATING_MD**, and the unfocused shadow value is **ShadowStyle.OUTER_FLOATING_SM**. Other devices have no shadow by default. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| textStyle12+ | [TextStyle](#textstyle12) | No | Yes | Text style of the dialog box message content. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| enableHoverMode14+ | boolean | No | Yes | Whether to respond to the hover state. When the value is **true**, the hover state is responded to; when the value is **false**, the hover state is not responded to. Default value: **false**, no response by default. **NOTE** On PCs/2-in-1 devices, the dialog box is displayed in the upper half of the screen by default. When **enableHoverMode** is set to **true**, it can be displayed in the lower half of the screen by setting the **hoverModeArea** parameter. On other devices, when **enableHoverMode** is set to **true**, the dialog box is displayed in the lower half of the screen by default, and it can be displayed in the upper half of the screen by setting the **hoverModeArea** parameter. **Atomic service API:** This API can be used in atomic services since API version 14. **Model restriction:** This API can be used only in the stage model. |
| hoverModeArea14+ | [HoverModeAreaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#hovermodeareatype14) | No | Yes | Default display area of the dialog box in the hover state. Default value: **HoverModeAreaType.BOTTOM_SCREEN**. **Note:** This parameter takes effect only when **enableHoverMode** is set to **true**. **Atomic service API:** This API can be used in atomic services since API version 14. **Model restriction:** This API can be used only in the stage model. |
| onWillAppear19+ | Callback<void> | No | Yes | Event callback before the dialog box display animation. **NOTE** 1. The normal timing is: **onWillAppear** >> **onDidAppear** >> **onWillDisappear** >> **onDidDisappear**. 2. A callback event that changes the display effect of the dialog box set in **onWillAppear** takes effect on the second display. **Atomic service API:** This API can be used in atomic services since API version 19. **Model restriction:** This API can be used only in the stage model. |
| onDidAppear19+ | Callback<void> | No | Yes | Event callback after the dialog box is displayed. **NOTE** 1. The normal timing is: **onWillAppear** >> **onDidAppear** >> **onWillDisappear** >> **onDidDisappear**. 2. A callback event that changes the display effect of the dialog box set in **onDidAppear** takes effect on the second display. 3. When the dialog box is closed by quickly tapping to display it, **onWillDisappear** takes effect before **onDidAppear**. 4. If the dialog box is completely closed before the entrance animation is completed, the animation is interrupted and **onDidAppear** is not triggered. **Atomic service API:** This API can be used in atomic services since API version 19. **Model restriction:** This API can be used only in the stage model. |
| onWillDisappear19+ | Callback<void> | No | Yes | Event callback before the dialog box exit animation. **NOTE** The normal timing is: **onWillAppear** >> **onDidAppear** >> **onWillDisappear** >> **onDidDisappear**. **Atomic service API:** This API can be used in atomic services since API version 19. **Model restriction:** This API can be used only in the stage model. |
| **onDidDisappear**19+ | Callback<void> | No | Yes | Event callback after the dialog box disappears. **NOTE** The normal timing is: **onWillAppear** >> **onDidAppear** >> **onWillDisappear** >> **onDidDisappear**. **Atomic service API:** This API can be used in atomic services since API version 19. **Model restriction:** This API can be used only in the stage model. |
| levelMode15+ | [LevelMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#levelmode15) | No | Yes | Display level of the dialog box. **NOTE** - Default value: **LevelMode.OVERLAY**. - Takes effect only when the **showInSubWindow** attribute is set to false. **Atomic service API:** This API can be used in atomic services since API version 15. **Model restriction:** This API can be used only in the stage model. |
| levelUniqueId15+ | number | No | Yes | [getUniqueId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#getuniqueid12) of the level where the page-level dialog box needs to be displayed. Takes effect only when the **levelMode** attribute is set to **LevelMode.EMBEDDED**. Value range: a number greater than or equal to 0. **Atomic service API:** This API can be used in atomic services since API version 15. **Model restriction:** This API can be used only in the stage model. |
| immersiveMode15+ | [ImmersiveMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#immersivemode15) | No | Yes | Mask effect of the in-page dialog box. **NOTE** - Default value: **ImmersiveMode.DEFAULT** - Takes effect only when the **levelMode** attribute is set to **LevelMode.EMBEDDED**. **Atomic service API:** This API can be used in atomic services since API version 15. **Model restriction:** This API can be used only in the stage model. |
| levelOrder18+ | [LevelOrder](#levelorder18) | No | Yes | Display order of the dialog box. **NOTE** - Default value: **LevelOrder.clamp(0)** - Dynamic refresh of the order is not supported. **Atomic service API:** This API can be used in atomic services since API version 18. **Model restriction:** This API can be used only in the stage model. |
| systemMaterial | [SystemUiMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemuimaterial) | No | Yes | System material of the dialog box. **NOTE** - Default value: the [ImmersiveMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersivematerial) object whose [ImmersiveOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersiveoptions) style is **ImmersiveStyle.ULTRA_THICK**. When set to **undefined**, it is consistent with the default value. - Different materials have different effects. This API affects the background color [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor), background blur [backgroundBlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyle9), background effect [backgroundEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundeffect11), border color [borderColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#bordercolor), border width [borderWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderwidth), and shadow [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow). When the system material is set, the preceding APIs do not take effect. **Since:** 26.0.0 **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 26.0.0. |

#### LevelOrder18+

type LevelOrder = import('../api/@ohos.promptAction').LevelOrder

Defines the display order of the dialog box.

**Atomic service API**: This API can be used in atomic services since API version 18.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Type | Description |
| --- | --- |
| import('../api/@ohos.promptAction').[LevelOrder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#levelorder18) | Display order of the dialog box. |

#### AlertDialogParamWithConfirm

Inherited from [AlertDialogParam](#alertdialogparam).

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| confirm | [AlertDialogButtonBaseOptions](#alertdialogbuttonbaseoptions18) | No | Yes | Enabled state, default focus, button style, text content, text color, button background color, and click callback of the confirm button. When the dialog box has focus and no Tab key focus traversal has been performed, this button responds to the Enter key by default. In the case of multiple dialog boxes, it can automatically obtain focus and respond continuously. The default **Enter** key response capability does not take effect when **defaultFocus** is **true**. |

Priorities of the **confirm** parameters: **fontColor** and **backgroundColor** > **style** > **defaultFocus**

| backgroundColor | fontColor | style | defaultFocus | Effect |
| --- | --- | --- | --- | --- |
| Green | Red | - | - | Red text on green background |
| Green | - | DialogButtonStyle.HIGHLIGHT | - | White text on green background |
| Green | - | DialogButtonStyle.DEFAULT | - | Blue text on green background |
| Green | - | - | TRUE | White text on green background |
| Green | - | - | FALSE/- | Blue text on green background |
| - | Red | DialogButtonStyle.HIGHLIGHT | - | Red text on blue background |
| - | Red | DialogButtonStyle.DEFAULT | - | Red text on white background |
| - | Red | - | TRUE | Red text on blue background |
| - | Red | - | FALSE/- | Red text on white background |
| - | - | DialogButtonStyle.HIGHLIGHT | - | White text on blue background |
| - | - | DialogButtonStyle.DEFAULT | - | Blue text on white background |
| - | - | - | TRUE | White text on blue background |
| - | - | - | FALSE/- | Blue text on white background |

#### AlertDialogParamWithButtons

Inherited from [AlertDialogParam](#alertdialogparam).

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| primaryButton | [AlertDialogButtonBaseOptions](#alertdialogbuttonbaseoptions18) | No | No | Enabled state, default focus, button style, text content, text color, button background color, and click callback of the primary button. When the dialog box gains focus and no Tab key navigation is performed, this button responds to the Enter key by default, and multiple dialog boxes can automatically gain focus and respond continuously. The default **Enter** key response capability does not take effect when **defaultFocus** is true. For details about how to use it, see [Example 7](#example-7-customizing-the-background-blur-effect). |
| secondaryButton | [AlertDialogButtonBaseOptions](#alertdialogbuttonbaseoptions18) | No | No | Enabled state, default focus, button style, text content, text color, button background color, and click callback of the secondary button. |

#### AlertDialogParamWithOptions10+

Inherited from [AlertDialogParam](#alertdialogparam).

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| buttons | Array<[AlertDialogButtonOptions](#alertdialogbuttonoptions10)> | No | No | Buttons in the dialog box. |
| buttonDirection | [DialogButtonDirection](#dialogbuttondirection10) | No | Yes | Button layout direction, which defaults to **DialogButtonDirection.AUTO**. It is recommended to use the Auto mode when there are more than three buttons. In Auto mode, when there are more than two buttons, the layout switches to vertical, which usually displays more buttons. In non-Auto mode, more than three buttons may not be fully displayed, and buttons beyond the display range are truncated. |

#### AlertDialogButtonOptions10+

Inherits from [AlertDialogButtonBaseOptions](#alertdialogbuttonbaseoptions18).

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| primary12+ | boolean | No | Yes | Whether the button responds to the **Enter** key by default when the dialog box has focus and no focus traversal is performed using the Tab key. When there are multiple buttons, only one button can have this field set to **true**; otherwise, none of the buttons respond. Multiple dialog boxes can automatically obtain focus and respond consecutively. This field does not take effect when **defaultFocus** is **true**. The value **true** indicates that the button responds to the Enter key by default, and **false** indicates that the button does not respond to the **Enter** key by default. Default value: **false** **Atomic service API:** This API can be used in atomic services since API version 12. |

#### AlertDialogButtonBaseOptions18+

Defines the button style of the alert dialog box.

To standardize anonymous object definitions, the element definitions here have been revised in API version 18. While historical version information is preserved for anonymous objects, there may be cases where the outer element's @since version number is higher than inner elements'. This does not affect interface usability.

**Atomic service API**: This API can be used in atomic services since API version 18.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| enabled10+ | boolean | No | Yes | Whether the button responds to a tap. The default value is **true**. The value **true** means the button can respond, and **false** means the button cannot respond. **Atomic service API:** This API can be used in atomic services since API version 11. |
| defaultFocus10+ | boolean | No | Yes | Whether the button is the default focus. The default value is **false**. The value **true** means the button is the default focus, and **false** means the button is not the default focus. **Atomic service API:** This API can be used in atomic services since API version 11. |
| style10+ | [DialogButtonStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#dialogbuttonstyle10) | No | Yes | Button style. The default value is **DialogButtonStyle.DEFAULT**. **Atomic service API:** This API can be used in atomic services since API version 11. |
| value10+ | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | No | Text content of the button. If the value is null, the button is not displayed. **Atomic service API:** This API can be used in atomic services since API version 11. |
| fontColor10+ | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Text color of the button. **Atomic service API:** This API can be used in atomic services since API version 11. |
| backgroundColor10+ | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Button background color. **Atomic service API:** This API can be used in atomic services since API version 11. |
| action10+ | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | No | No | Callback invoked when the button is selected. **Atomic service API:** This API can be used in atomic services since API version 11. |

#### DialogButtonDirection10+

Defines the layout direction of the buttons in the alert dialog box.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| AUTO | 0 | Buttons are laid out horizontally when there are two or fewer buttons and vertically otherwise. |
| HORIZONTAL | 1 | Buttons are laid out horizontally. |
| VERTICAL | 2 | Buttons are laid out vertically. |

#### DialogAlignment

Enumerates the alignment modes of the alert dialog boxes.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Top | 0 | Vertical top alignment. |
| Center | 1 | Vertical center alignment. |
| Bottom | 2 | Vertical bottom alignment. |
| Default | 3 | Default alignment. |
| TopStart8+ | 4 | Top left alignment. |
| TopEnd8+ | 5 | Top right alignment. |
| CenterStart8+ | 6 | Center left alignment. |
| CenterEnd8+ | 7 | Center right alignment. |
| BottomStart8+ | 8 | Bottom left alignment. |
| BottomEnd8+ | 9 | Bottom right alignment. |

#### Rectangle8+

The **Rectangle** type is used to represent a mask area of a dialog box.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| x | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | Yes | x-axis coordinate of the dialog mask area relative to the upper left corner of the window. Default value: **0vp** |
| y | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | Yes | y-axis coordinate of the dialog mask area relative to the upper left corner of the window. Default value: **0vp** |
| width | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | Yes | Width of the dialog mask area. Default value: **'100%'** |
| height | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | Yes | Height of the dialog mask area. Default value: **'100%'** |

x and y can be set to positive or negative percentage values. When x is set to '100%', the mask area is offset to the right by the width of the window itself. When x is set to '-100%', the mask area is offset to the left by the width of the window itself. When y is set to '100%', the mask area is offset downward by the height of the window itself. When y is set to '-100%', the mask area is offset upward by the height of the window itself.

width and height can only be set to positive values and support percentages. If a negative value is set, the value is reset to the default value.

The percentage is calculated relative to the width and height of the window itself.

#### DismissDialogAction12+

Provides information about the action to dismiss the dialog box.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| dismiss | Callback<void> | No | No | Callback invoked when the dialog box is closed. Calling this method allows the dialog box to be closed; not calling this method prevents the dialog box from being closed. The developer can determine based on the reason and call **dismiss()** to close the dialog box if needed, or not call it to intercept the closure. |
| reason | [DismissReason](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup#dismissreason12) | No | No | Type of the operation that triggers the interception of the dialog box closure. The developer can determine whether to call **dismiss()** to allow the dialog box to be closed based on the value of reason. |

#### TextStyle12+

Text style of the message in the dialog box, including the text truncation mode.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| wordBreak | [WordBreak](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#wordbreak11) | No | Yes | Word break rule. Default value: **WordBreak.BREAK_ALL** |

#### AlertDialog

#### show(deprecated)

static show(value: AlertDialogParamWithConfirm | AlertDialogParamWithButtons | AlertDialogParamWithOptions)

Shows an alert dialog box.

This API is supported since API version 7 and deprecated since API version 18. You are advised to use [showAlertDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showalertdialog) instead. **showAlertDialog** can be called only after a [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) instance is obtained.

Since API version 10, you can use the [showAlertDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showalertdialog) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext), which ensures that the alert dialog box is shown in the intended UI instance.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [AlertDialogParamWithConfirm](#alertdialogparamwithconfirm) \| [AlertDialogParamWithButtons](#alertdialogparamwithbuttons) \| [AlertDialogParamWithOptions](#alertdialogparamwithoptions10)10+ | Yes | Defines and displays the **AlertDialog** component. **AlertDialogParamWithConfirm** is used for a dialog box with only one confirm button; **AlertDialogParamWithButtons** is used for a dialog box with two buttons (a primary button and a secondary button); **AlertDialogParamWithOptions** is used for a dialog box with multiple custom buttons. |

#### Example

Directly using **AlertDialog** can lead to the issue of [ambiguous UI context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context). To avoid this, obtain the [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) object using the **getUIContext()** API and then call **AlertDialog.show()** bound to the instance using the [showAlertDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showalertdialog) API.

#### Example 1: Displaying Dialog Boxes with Different Numbers of Buttons

This example uses [AlertDialogParamWithConfirm](#alertdialogparamwithconfirm), [AlertDialogParamWithButtons](#alertdialogparamwithbuttons), and [AlertDialogParamWithOptions](#alertdialogparamwithoptions10) to display dialog boxes with one, two, and three buttons, respectively.

```
// xxx.ets
@Entry
@Component
struct AlertDialogExample {
  build() {
    Column({ space: 5 }) {
      Button('one button dialog')
        .onClick(() => {
          this.getUIContext().showAlertDialog(
            {
              title: 'title',
              message: 'text',
              autoCancel: true,
              alignment: DialogAlignment.Bottom,
              offset: { dx: 0, dy: -20 },
              gridCount: 3,
              confirm: {
                value: 'button',
                action: () => {
                  console.info('Button-clicking callback');
                }
              },
              cancel: () => {
                console.info('Closed callbacks');
              },
              onWillDismiss: (dismissDialogAction: DismissDialogAction) => {
                console.info(`reason= ${dismissDialogAction.reason}`);
                console.info('AlertDialog onWillDismiss');
                if (dismissDialogAction.reason === DismissReason.PRESS_BACK) {
                  dismissDialogAction.dismiss();
                }
                if (dismissDialogAction.reason === DismissReason.TOUCH_OUTSIDE) {
                  dismissDialogAction.dismiss();
                }
              }
            }
          )
        })
        .backgroundColor(0x317aff)
      Button('two button dialog')
        .onClick(() => {
          this.getUIContext().showAlertDialog(
            {
              title: 'title',
              subtitle: 'subtitle',
              message: 'text',
              autoCancel: true,
              alignment: DialogAlignment.Bottom,
              gridCount: 4,
              offset: { dx: 0, dy: -20 },
              primaryButton: {
                value: 'cancel',
                action: () => {
                  console.info('Callback when the first button is clicked');
                }
              },
              secondaryButton: {
                enabled: true,
                defaultFocus: true,
                style: DialogButtonStyle.HIGHLIGHT,
                value: 'ok',
                action: () => {
                  console.info('Callback when the second button is clicked');
                }
              },
              cancel: () => {
                console.info('Closed callbacks');
              },
              onWillDismiss: (dismissDialogAction: DismissDialogAction) => {
                console.info(`reason= ${dismissDialogAction.reason}`);
                console.info('AlertDialog onWillDismiss');
                if (dismissDialogAction.reason === DismissReason.PRESS_BACK) {
                  dismissDialogAction.dismiss();
                }
                if (dismissDialogAction.reason === DismissReason.TOUCH_OUTSIDE) {
                  dismissDialogAction.dismiss();
                }
              }
            }
          )
        }).backgroundColor(0x317aff)
      Button('three button dialog')
        .onClick(() => {
          this.getUIContext().showAlertDialog(
            {
              title: 'title',
              subtitle: 'subtitle',
              message: 'text',
              autoCancel: true,
              alignment: DialogAlignment.Bottom,
              gridCount: 4,
              offset: { dx: 0, dy: -20 },
              buttonDirection: DialogButtonDirection.HORIZONTAL,
              buttons: [
                {
                  value: 'Button',
                  action: () => {
                    console.info('Callback when button1 is clicked');
                  }
                },
                {
                  value: 'Button',
                  action: () => {
                    console.info('Callback when button2 is clicked');
                  }
                },
                {
                  value: 'Button',
                  enabled: true,
                  defaultFocus: true,
                  style: DialogButtonStyle.HIGHLIGHT,
                  action: () => {
                    console.info('Callback when button3 is clicked');
                  }
                },
              ],
              cancel: () => {
                console.info('Closed callbacks');
              },
              onWillDismiss: (dismissDialogAction: DismissDialogAction) => {
                console.info(`reason= ${dismissDialogAction.reason}`);
                console.info('AlertDialog onWillDismiss');
                if (dismissDialogAction.reason === DismissReason.PRESS_BACK) {
                  dismissDialogAction.dismiss();
                }
                if (dismissDialogAction.reason === DismissReason.TOUCH_OUTSIDE) {
                  dismissDialogAction.dismiss();
                }
              }
            }
          )
        }).backgroundColor(0x317aff)
    }.width('100%').margin({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/B4e5eUz2SYm959dTPFvc1A/en-us_image_0000002828671323.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CA9DA5D00332369973B6C447EE0FE7DBAE77CCAA0201045996C1461C2056124)

#### Example 2: Opening a Dialog Box Outside the Main Window

This example demonstrates how to configure a dialog box to display outside the main window on a 2-in-1 device by setting **showInSubWindow** in [AlertDialogParam](#alertdialogparam) to **true**.

```
// xxx.ets
@Entry
@Component
struct AlertDialogExample {
  build() {
    Column({ space: 5 }) {
      Button('one button dialog')
        .onClick(() => {
          this.getUIContext().showAlertDialog(
            {
              title: 'title',
              subtitle: 'subtitle',
              message: 'text',
              autoCancel: true,
              alignment: DialogAlignment.Center,
              gridCount: 4,
              showInSubWindow: true,
              isModal: true,
              offset: { dx: 0, dy: -20 },
              buttonDirection: DialogButtonDirection.HORIZONTAL,
              buttons: [
                {
                  value: 'Button',
                  action: () => {
                    console.info('Callback when button1 is clicked');
                  }
                },
                {
                  value: 'Button',
                  action: () => {
                    console.info('Callback when button2 is clicked');
                  }
                },
                {
                  value: 'Button',
                  enabled: true,
                  defaultFocus: true,
                  style: DialogButtonStyle.HIGHLIGHT,
                  action: () => {
                    console.info('Callback when button3 is clicked');
                  }
                },
              ],
              cancel: () => {
                console.info('Closed callbacks');
              },
              onWillDismiss: (dismissDialogAction: DismissDialogAction) => {
                console.info(`reason= ${dismissDialogAction.reason}`);
                console.info('AlertDialog onWillDismiss');
                if (dismissDialogAction.reason === DismissReason.PRESS_BACK) {
                  dismissDialogAction.dismiss();
                }
                if (dismissDialogAction.reason === DismissReason.TOUCH_OUTSIDE) {
                  dismissDialogAction.dismiss();
                }
              }
            })
        })
    }.width('100%').margin({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/o8VYi0QlQpSfSMSQVrX0-g/en-us_image_0000002800271434.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=59B0C674A16BEFE0EE16F0DA92DE2EA2012B47B54A22346E55949AB8A64EE94A)

#### Example 3: Setting the Dialog Box Animation

This example demonstrates how to use the **transition** attribute in [AlertDialogParam](#alertdialogparam) to create animation effects for the dialog box's appearance and disappearance.

```
// xxx.ets
@Entry
@Component
struct AlertDialogExample {
  build() {
    Column({ space: 5 }) {
      Button('AlertDialog Set Duration')
        .onClick(() => {
          this.getUIContext().showAlertDialog(
            {
              title: 'AlertDialog 1',
              message: 'Set Animation Duration open 3 second, close 100ms',
              autoCancel: true,
              alignment: DialogAlignment.Top,
              offset: { dx: 0, dy: -20 },
              gridCount: 3,
              transition: TransitionEffect.asymmetric(TransitionEffect.OPACITY
                .animation({ duration: 3000, curve: Curve.Sharp })
                .combine(TransitionEffect.scale({ x: 1.5, y: 1.5 }).animation({ duration: 3000, curve: Curve.Sharp })),
                TransitionEffect.OPACITY.animation({ duration: 100, curve: Curve.Smooth })
                  .combine(TransitionEffect.scale({ x: 0.5, y: 0.5 })
                    .animation({ duration: 100, curve: Curve.Smooth }))),
              confirm: {
                value: 'button',
                action: () => {
                  console.info('Button-clicking callback');
                }
              },
              cancel: () => {
                console.info('Closed callbacks');
              }
            }
          )
        })
        .backgroundColor(0x317aff).height('88px')
    }.width('100%').margin({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/3CaueTq7ROO9EIolNY2X1A/en-us_image_0000002800111500.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=55CFCF9427EA053B17E2507D728A460E097983B3F4415795C2E099B58763BC3E)

#### Example 4: Setting the Dialog Box Style

This example demonstrates how to set styles of an alert dialog box, including the width, height, background color, and shadow.

```
// xxx.ets
@Entry
@Component
struct AlertDialogExample {
  build() {
    Column({ space: 5 }) {
      Button('one button dialog')
        .onClick(() => {
          this.getUIContext().showAlertDialog(
            {
              title: 'title',
              message: 'text',
              autoCancel: true,
              alignment: DialogAlignment.Center,
              offset: { dx: 0, dy: -20 },
              gridCount: 3,
              width: 300,
              height: 200,
              cornerRadius: 20,
              borderWidth: 1,
              borderStyle: BorderStyle.Dashed, // borderStyle must be used with borderWidth in pairs.
              borderColor: Color.Blue, // borderColor must be used with borderWidth in pairs.
              backgroundColor: Color.White,
              shadow: ({
                radius: 20,
                color: Color.Grey,
                offsetX: 50,
                offsetY: 0
              }),
              textStyle: { wordBreak: WordBreak.BREAK_ALL },
              confirm: {
                value: 'button',
                action: () => {
                  console.info('Button-clicking callback');
                }
              },
              cancel: () => {
                console.info('Closed callbacks');
              },
              onWillDismiss: (dismissDialogAction: DismissDialogAction) => {
                console.info(`reason= ${dismissDialogAction.reason}`);
                console.info('AlertDialog onWillDismiss');
                if (dismissDialogAction.reason === DismissReason.PRESS_BACK) {
                  dismissDialogAction.dismiss();
                }
                if (dismissDialogAction.reason === DismissReason.TOUCH_OUTSIDE) {
                  dismissDialogAction.dismiss();
                }
              }
            }
          )
        })
        .backgroundColor(0x317aff)
    }.width('100%').margin({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/NciWHo7ZSP2ElK_paLp-Yw/en-us_image_0000002828551389.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=749EEA913CC253D25F4A902A04403628985C68FF3578B641502C34D2FBE64F60)

#### Example 5: Configuring a Dialog Box in the Hover State

This example demonstrates how to set the layout area of a dialog box in hover mode on a foldable device.

```
// xxx.ets
@Entry
@Component
struct AlertDialogExample {
  build() {
    Column({ space: 5 }) {
      Button('one button dialog')
        .onClick(() => {
          this.getUIContext().showAlertDialog(
            {
              title: 'title',
              message: 'text',
              autoCancel: true,
              alignment: DialogAlignment.Bottom,
              gridCount: 3,
              confirm: {
                value: 'button',
                action: () => {
                  console.info('Button-clicking callback');
                }
              },
              cancel: () => {
                console.info('Closed callbacks');
              },
              onWillDismiss: (dismissDialogAction: DismissDialogAction) => {
                console.info(`reason= ${dismissDialogAction.reason}`);
                console.info('AlertDialog onWillDismiss');
                if (dismissDialogAction.reason === DismissReason.PRESS_BACK) {
                  dismissDialogAction.dismiss();
                }
                if (dismissDialogAction.reason === DismissReason.TOUCH_OUTSIDE) {
                  dismissDialogAction.dismiss();
                }
              },
              enableHoverMode: true,
              hoverModeArea: HoverModeAreaType.TOP_SCREEN
            }
          )
        })
        .backgroundColor(0x317aff)
    }.width('100%').margin({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/zBGHe3-MTRuK5JGe1j1W3w/en-us_image_0000002828671325.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=C75DBEE4B09229BD212F1C8A6539DE05747C7DF9771329A9D4ECD17C7AD115ED)

#### Example 6: Using Dialog Box Lifecycle Callbacks

This example demonstrates the usage of dialog box lifecycle callbacks.

```
// xxx.ets
@Entry
@Component
struct AlertDialogLifecycleExample {
  @State log: string = 'Log information:';

  build() {
    Column({ space: 5 }) {
      Button('AlertDialog')
        .onClick(() => {
          this.getUIContext().showAlertDialog({
            title: 'AlertDialog',
            message: 'message',
            autoCancel: true,
            alignment: DialogAlignment.Bottom,
            offset: { dx: 0, dy: -20 },
            confirm: {
              value: 'button',
              action: () => {
                console.info('AlertDialog Button-clicking callback');
              }
            },
            cancel: () => {
              console.info('Closed callbacks');
            },
            onDidAppear: () => {
              this.log += '# onDidAppear';
              console.info('AlertDialog,is onDidAppear!');
            },
            onDidDisappear: () => {
              this.log += '# onDidDisappear';
              console.info('AlertDialog,is onDidDisappear!');
            },
            onWillAppear: () => {
              this.log = 'Log information:onWillAppear';
              console.info('AlertDialog,is onWillAppear!');
            },
            onWillDisappear: () => {
              this.log += '# onWillDisappear';
              console.info('AlertDialog,is onWillDisappear!');
            }
          })
        })
      Text(this.log).fontSize(30).margin({ top: 200 })
    }.width('100%').margin({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/peappiD2SB6iEEsSC2TRdQ/en-us_image_0000002800271436.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=8798530B250549E74D1BFAC9043F3D67686F66D660EA1F956D714534AC0D8557)

#### Example 7: Customizing the Background Blur Effect

This example demonstrates how to customize the background blur effect by setting **backgroundBlurStyleOptions** in [AlertDialogParam](#alertdialogparam).

The **backgroundBlurStyleOptions** attribute is added to **AlertDialogParam** since API version 19.

```
@Entry
@Component
struct AlertDialogExample {
  build() {
    Stack({ alignContent: Alignment.Top }) {
      // Replace $r('app.media.bg') with the image resource file you use.
      Image($r('app.media.bg'))
      Column() {
        Button("AlertDialog")
          .margin(20)
          .onClick(() => {
            this.getUIContext().showAlertDialog({
              title: 'AlertDialog Title',
              message: 'AlertDialog Text',
              primaryButton: {
                value: 'OK',
                action: () => {
                  console.info('primaryButton');
                }
              },
              secondaryButton: {
                value: 'Cancel',
                action: () => {
                  console.info('secondaryButton');
                }
              },
              backgroundColor: undefined,
              backgroundBlurStyle: BlurStyle.Thin,
              backgroundBlurStyleOptions: {
                colorMode: ThemeColorMode.LIGHT,
                adaptiveColor: AdaptiveColor.AVERAGE,
                scale: 1,
                blurOptions: { grayscale: [20, 20] },
              },
            });
          })
      }.width('100%')
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/jrwLew-iSFOJy0LyAi5P_w/en-us_image_0000002800111504.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7EA3000233253C613BA11966D43817916A9080EBA8E4B55560B1FD341E803A6)

#### Example 8: Customizing the Background Effect

This example demonstrates how to customize the background effect by setting **backgroundEffect** in [AlertDialogParam](#alertdialogparam).

The **backgroundEffect** attribute is added to **AlertDialogParam** since API version 19.

```
@Entry
@Component
struct AlertDialogExample {
  build() {
    Stack({ alignContent: Alignment.Top }) {
      // Replace $r('app.media.bg') with the image resource file you use.
      Image($r('app.media.bg'))
      Column() {
        Button("AlertDialog")
          .margin(20)
          .onClick(() => {
            this.getUIContext().showAlertDialog({
              title: 'AlertDialog Title',
              message: 'AlertDialog Text',
              primaryButton: {
                value: 'OK',
                action: () => {
                  console.info('primaryButton');
                }
              },
              secondaryButton: {
                value: 'Cancel',
                action: () => {
                  console.info('secondaryButton');
                }
              },
              backgroundColor: undefined,
              backgroundBlurStyle: BlurStyle.Thin,
              backgroundEffect: {
                radius: 60,
                saturation: 0,
                brightness: 1,
                color: Color.White,
                blurOptions: { grayscale: [20, 20] }
              },
            });
          })
      }.width('100%')
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/vwIlG9c4Q0WY9J-lasMa4Q/en-us_image_0000002828551391.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADEEE5B782625A877B383F40FDBECE0B6789D72083E82954B3F56032AF4E2C90)

#### Example 9: Setting the Immersive Light Effect of the Dialog Box

This example sets the system material of the component through the **systemMaterial** attribute in [AlertDialogParam](#alertdialogparam) to implement the immersive light effect. After the system material is set, nonlinear deformation and edge light flow occur during the pop-up of the **AlertDialog**.

The illustration for this example shows the strong effect on a high-computing-power device. The immersive light effect of the component is adaptively adjusted based on the device computing power and the immersive light effect set by the user in the system, so you do not need to perform additional adaptation.

Since API version 26.0.0, the **systemMaterial** attribute is added to **AlertDialogParam**.

```
import { uiMaterial } from '@kit.ArkUI';

@Entry
@Component
struct AlertDialogExample {
  build() {
    Stack({ alignContent: Alignment.Top }) {
      Column() {
        Button("AlertDialog")
          .margin(20)
          .onClick(() => {
            this.getUIContext().showAlertDialog({
              title: 'AlertDialog Title',
              message: 'AlertDialog Text',
              primaryButton: {
                value: 'OK',
                action: () => {
                  console.info('primaryButton');
                }
              },
              secondaryButton: {
                value: 'Cancel',
                action: () => {
                  console.info('secondaryButton');
                }
              },
              systemMaterial: new uiMaterial.ImmersiveMaterial({ style: uiMaterial.ImmersiveStyle.ULTRA_THICK })
            });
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
