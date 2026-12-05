---
title: "Action Sheet (ActionSheet)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-action-sheet
fileName: ts-methods-action-sheet
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Dialog Boxes"
updated: "2026-12-02 11:56:30"
---
# Action Sheet (ActionSheet)

A dialog box component used to display list selection items.

The initial APIs of this module are supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.

The functionality of this module depends on UI context. This means that the APIs of this module cannot be used where [the UI context is ambiguous](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context). For details, see [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).

#### ActionSheetOptions

Provides **ActionSheet** configuration options.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| title | string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | No | Title of the dialog box. When the text is too long to display, an ellipsis is used to replace the parts that cannot be displayed. **Atomic service API:** This API can be used in atomic services since API version 11. |
| subtitle10+ | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Subtitle of the dialog box. When the text is too long to display, an ellipsis is used to replace the parts that cannot be displayed. **Atomic service API:** This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only in the stage model. |
| message | string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | No | Content of the dialog box. A scrollbar is triggered when the text is too long. **Atomic service API:** This API can be used in atomic services since API version 11. |
| autoCancel | boolean | No | Yes | Whether to close the dialog box when the mask is clicked. Default value: **true** If the value is **true**, the dialog box is closed when the mask is clicked. If the value is **false**, the dialog box is not closed when the mask is clicked. **Atomic service API:** This API can be used in atomic services since API version 11. |
| confirm | [ActionSheetButtonOptions](#actionsheetbuttonoptions18) | No | Yes | Enable status, default focus, button style, text content, and click callback of the confirm button. **Atomic service API:** This API can be used in atomic services since API version 11. |
| cancel | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | No | Yes | Callback invoked when the dialog box is closed by clicking the mask. **Atomic service API:** This API can be used in atomic services since API version 11. |
| alignment | [DialogAlignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-alert-dialog-box#dialogalignment) | No | Yes | Alignment of the dialog box in the vertical direction. Default value: **DialogAlignment.Bottom** **Atomic service API:** This API can be used in atomic services since API version 11. **NOTE** If **showInSubWindow** is set to **true** in **UIExtension**, the dialog box is aligned based on the host window of the UIExtension. |
| offset | [ActionSheetOffset](#actionsheetoffset18) | No | Yes | Offset of the dialog box relative to the position of **alignment**. Default value: 1. When **alignment** is set to **Top**, **TopStart**, or **TopEnd**, the default value is {dx: 0,dy: "40vp"} 2. When **alignment** is set to **Center**, **CenterStart**, **CenterEnd**, **Bottom**, **BottomStart**, **BottomEnd**, or **Default**, the default value is {dx: 0,dy: "-40vp"} **Atomic service API:** This API can be used in atomic services since API version 11. |
| sheets | Array<[SheetInfo](#sheetinfo)> | No | No | Option content. Each option supports setting an image, text, and selected callback. **Atomic service API:** This API can be used in atomic services since API version 11. |
| maskRect10+ | [Rectangle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-alert-dialog-box#rectangle8) | No | Yes | Mask area of the dialog box. Events within the mask area are not passed through, while events outside the mask area are passed through. Default value: { x: 0, y: 0, width: '100%', height: '100%' } **NOTE** When **showInSubWindow** is set to **true**, **maskRect** does not take effect. **Atomic service API:** This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only in the stage model. |
| showInSubWindow11+ | boolean | No | Yes | Whether to display the dialog box in a subwindow when it needs to be displayed outside the main window. The value **true** means that the dialog box is displayed in a subwindow. Default value: **false**, the dialog box is displayed within the application instead of in an independent subwindow. **NOTE** A dialog box with **showInSubWindow** set to **true** cannot trigger the display of another dialog box with **showInSubWindow** set to **true**. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| isModal11+ | boolean | No | Yes | Whether the dialog box is a modal window. A modal window has a mask, while a non-modal window does not. When the value is **false**, the dialog box is a non-modal window without a mask. Default value: **true**, in which case the dialog box has a mask. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| backgroundColor11+ | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Background color of the dialog box board. Default value: **Color.Transparent** **NOTE** **backgroundColor** is overlaid with the blur attribute **backgroundBlurStyle** to produce an effect. If the result does not meet expectations, set **backgroundBlurStyle** to **BlurStyle.NONE** to cancel the blur. When **backgroundBlurStyle** is set to a non-NONE value, do not set **backgroundColor**; otherwise, the color display will not meet the expected effect. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| backgroundBlurStyle11+ | [BlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#blurstyle9) | No | Yes | Blur material of the dialog box board. Default value: **BlurStyle.COMPONENT_ULTRA_THICK**. **NOTE** Set this attribute to **BlurStyle.NONE** to disable background blur. When **backgroundBlurStyle** is set to a non-NONE value, do not set **backgroundColor**; otherwise, the color display will not meet the expected effect. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| backgroundBlurStyleOptions19+ | [BackgroundBlurStyleOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyleoptions10) | No | Yes | Background blur effect. For details about the default value, see **BackgroundBlurStyleOptions** type description. **Atomic service API:** This API can be used in atomic services since API version 19. **Model restriction:** This API can be used only in the stage model. |
| backgroundEffect19+ | [BackgroundEffectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundeffectoptions11) | No | Yes | Background effect parameters. For details about the default value, see **BackgroundEffectOptions** type description. **Atomic service API:** This API can be used in atomic services since API version 19. **Model restriction:** This API can be used only in the stage model. |
| onWillDismiss12+ | Callback<[DismissDialogAction](#dismissdialogaction12)> | No | Yes | Interactive close callback. **NOTE** 1. When the user performs interactive close operations such as clicking the mask, swiping (left/right), pressing the back key of three-key navigation, or pressing the keyboard ESC key, if this callback is registered, the dialog box is not closed immediately. In the callback, you can obtain the operation type that blocks closing the dialog box through reason, so as to decide whether to close the dialog box based on the reason. To close the dialog box, call the **dismiss** method of [DismissDialogAction](#dismissdialogaction12) in the callback. The reason returned by the current component does not support the **CLOSE_BUTTON** enum value. 2. In the **onWillDismiss** callback, **onWillDismiss** interception cannot be performed again. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| cornerRadius12+ | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) \| [BorderRadiuses](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#borderradiuses9) \| [LocalizedBorderRadiuses](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizedborderradiuses12) | No | Yes | Corner radius of the board. The radius of the four corners can be set separately. Default value: { topLeft: '32vp', topRight: '32vp', bottomLeft: '32vp', bottomRight: '32vp' } The corner radius is limited by the component size. The maximum value is half of the component width or height. If the value is negative, the default value is used. Percentage parameter mode: The corner radius of the dialog box is set as a percentage of the width and height of the parent dialog box. **NOTE** When the **cornerRadius** attribute type is **LocalizedBorderRadiuses**, the layout order can be changed according to the language habits. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| borderWidth12+ | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) \| [EdgeWidths](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edgewidths9) \| [LocalizedEdgeWidths](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizededgewidths12) | No | Yes | Border width of the dialog box board. The width of the four borders can be set separately. Default value: **0** Percentage parameter mode: The border width of the dialog box is set as a percentage of the width of the parent dialog box. When the left and right borders of the dialog box are greater than the dialog box width, and the top and bottom borders are greater than the dialog box height, the display may not meet expectations. **NOTE** When the **borderWidth** attribute type is **LocalizedEdgeWidths**, the layout order can be changed according to the language habits. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| borderColor12+ | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) \| [EdgeColors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edgecolors9) \| [LocalizedEdgeColors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizededgecolors12) | No | Yes | Border color of the dialog box board. Default value: **Color.Black** If the **borderColor** attribute is used, it must be used together with the **borderWidth** attribute. **NOTE** When the **borderColor** attribute type is **LocalizedEdgeColors**, the layout order can be changed according to the language habits. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| borderStyle12+ | [BorderStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#borderstyle) \| [EdgeStyles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edgestyles9) | No | Yes | Border style of the dialog box board. Default value: **BorderStyle.Solid**. If the **borderStyle** attribute is used, it must be used together with the **borderWidth** attribute. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| width12+ | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Width of the dialog box board. **NOTE** - Default maximum width of the dialog box: **400vp**. - Percentage parameter mode: The reference width of the dialog box is the width of the window in which it is located, and can be adjusted larger or smaller based on this. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| height12+ | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Height of the dialog box board. **NOTE** - Default maximum height of the dialog box: 0.9 × (window height - safe area). - Percentage parameter mode: The reference height of the dialog box is (window height - safe area), and can be adjusted larger or smaller based on this. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| shadow12+ | [ShadowOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadowoptions) \| [ShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadowstyle10) | No | Yes | Shadow of the dialog box board. When the device is a 2-in-1 device, in the default scenario, the shadow of the dialog box when it gains focus is **ShadowStyle.OUTER_FLOATING_MD**, and the shadow when it loses focus is **ShadowStyle.OUTER_FLOATING_SM**. Other devices have no shadow by default. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| transition12+ | [TransitionEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-transition-animation-component#transitioneffect10) | No | Yes | Transition effect for showing and dismissing the dialog box. **NOTE** 1. If this attribute is not set, the default show/dismiss animation is used. 2. Pressing the back key during the show animation interrupts the show animation and executes the dismiss animation. The animation effect is the result of superimposing the curves of the show animation and the dismiss animation. 3. Pressing the back key during the dismiss animation does not interrupt the dismiss animation, which continues to execute. Press the back key again to exit the application. **Atomic service API:** This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| enableHoverMode14+ | boolean | No | Yes | Whether to respond to the hover state. The value **true** means that the hover state is responded to. Default value: **false**, no response by default. **NOTE** On PCs/2-in-1 devices, the dialog box is displayed in the upper half of the screen by default. When **enableHoverMode** is set to **true**, it can be displayed in the lower half of the screen by setting the **hoverModeArea** parameter. On other devices, when **enableHoverMode** is set to **true**, the dialog box is displayed in the lower half of the screen by default, and can be displayed in the upper half of the screen by setting the **hoverModeArea** parameter. **Atomic service API:** This API can be used in atomic services since API version 14. **Model restriction:** This API can be used only in the stage model. |
| hoverModeArea14+ | [HoverModeAreaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#hovermodeareatype14) | No | Yes | Default display area of the dialog box in the hover state. **NOTE** This attribute must be used together with the **enableHoverMode** attribute. Default value: **HoverModeAreaType.BOTTOM_SCREEN**. **Atomic service API:** This API can be used in atomic services since API version 14. **Model restriction:** This API can be used only in the stage model. |
| onWillAppear19+ | Callback<void> | No | Yes | Event callback before the dialog box show animation. **NOTE** 1. The normal sequence is: **onWillAppear** >> **onDidAppear** >> **onWillDisappear** >> **onDidDisappear**. 2. Callback events that change the dialog box display effect set within **onWillAppear** take effect on the second display. **Atomic service API:** This API can be used in atomic services since API version 19. **Model restriction:** This API can be used only in the stage model. |
| onDidAppear19+ | Callback<void> | No | Yes | Event callback after the dialog box is displayed. **NOTE** 1. The normal sequence is: **onWillAppear** >> **onDidAppear** >> **onWillDisappear** >> **onDidDisappear**. 2. Callback events that change the dialog box display effect set within **onDidAppear** take effect on the second display. 3. When the dialog box is quickly clicked to display and then closed, **onWillDisappear** takes effect before **onDidAppear**. 4. If the dialog box is completely closed before the entry animation is complete, the animation is interrupted and **onDidAppear** is not triggered. **Atomic service API:** This API can be used in atomic services since API version 19. **Model restriction:** This API can be used only in the stage model. |
| onWillDisappear19+ | Callback<void> | No | Yes | Event callback before the dialog box exit animation. **NOTE** 1. The normal sequence is: **onWillAppear** >> **onDidAppear** >> **onWillDisappear** >> **onDidDisappear**. 2. When the dialog box is quickly clicked to display and close, **onWillDisappear** may take effect before **onDidAppear**. **Atomic service API:** This API can be used in atomic services since API version 19. **Model restriction:** This API can be used only in the stage model. |
| onDidDisappear19+ | Callback<void> | No | Yes | Event callback after the dialog box disappears. **NOTE** The normal sequence is: **onWillAppear** >> **onDidAppear** >> **onWillDisappear** >> **onDidDisappear**. **Atomic service API:** This API can be used in atomic services since API version 19. **Model restriction:** This API can be used only in the stage model. |
| levelMode15+ | [LevelMode](#levelmode15) | No | Yes | Display level of the dialog box. **NOTE** - Default value: **LevelMode.OVERLAY** - This attribute takes effect only when the **showInSubWindow** attribute is set to **false**. - When set to **LevelMode.EMBEDDED**, the level of the page-level dialog box can be set through **levelUniqueId**, and the mask effect of the in-page dialog box can be set through **immersiveMode**. **Atomic service API:** This API can be used in atomic services since API version 15. **Model restriction:** This API can be used only in the stage model. |
| levelUniqueId15+ | number | No | Yes | Used to set the [getUniqueId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#getuniqueid12) under the level at which the page-level dialog box needs to be displayed. Value range: a number greater than or equal to 0. **NOTE** - This attribute takes effect only when the **levelMode** attribute is set to **LevelMode.EMBEDDED**. **Atomic service API:** This API can be used in atomic services since API version 15. **Model restriction:** This API can be used only in the stage model. |
| immersiveMode15+ | [ImmersiveMode](#immersivemode15) | No | Yes | Mask effect of the in-page dialog box. **NOTE** - Default value: **ImmersiveMode.DEFAULT** - This attribute takes effect only when the **levelMode** attribute is set to **LevelMode.EMBEDDED**. **Atomic service API:** This API can be used in atomic services since API version 15. **Model restriction:** This API can be used only in the stage model. |
| levelOrder18+ | [LevelOrder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#levelorder18) | No | Yes | Display order of the dialog box. **NOTE** - Default value: **LevelOrder.clamp(0)** - Dynamic refresh of the order is not supported. **Atomic service API:** This API can be used in atomic services since API version 18. **Model restriction:** This API can be used only in the stage model. |
| systemMaterial | [SystemUiMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemuimaterial) | No | Yes | System material of the dialog box. **NOTE** - Default value: the [ImmersiveMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersiveoptions) object whose style in [ImmersiveOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersivematerial) is **ImmersiveStyle.ULTRA_THICK**. When set to **undefined**, the default value is used. - Different materials have different effects. This attribute affects the background color [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor), background blur [backgroundBlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyle9), background effect [backgroundEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundeffect11), border color [borderColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#bordercolor), border width [borderWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderwidth), and shadow [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow). When the system material is set, the above attributes do not take effect. **Initial version:** 26.0.0 **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 26.0.0. |

#### SheetInfo

Defines the option content in the dialog box. You can configure the text, icon, and callback for each option.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| title | string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | No | Sheet text. If the text is too long to display, a scrollbar is displayed. |
| icon | string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | Yes | Sheet icon. By default, no icon is displayed. The string type can be used to load local images and, more frequently, online images. The value can be a relative path to a local image, for example, **Image("common/test.jpg")**. |
| action | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | No | No | Callback when the sheet is selected. |

#### LevelMode15+

type LevelMode = import('../api/@ohos.promptAction').LevelMode

Defines the display level mode for the dialog box.

**Atomic service API**: This API can be used in atomic services since API version 15.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Type | Description |
| --- | --- |
| import('../api/@ohos.promptAction').[LevelMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#levelmode15) | Display level of the dialog box. |

#### ImmersiveMode15+

type ImmersiveMode = import('../api/@ohos.promptAction').ImmersiveMode

Defines the overlay effect for the dialog box.

**Atomic service API**: This API can be used in atomic services since API version 15.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Type | Description |
| --- | --- |
| import('../api/@ohos.promptAction').[ImmersiveMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#immersivemode15) | Mask effect of the dialog box in the settings page. |

#### DismissDialogAction12+

Defines the information about the dialog box dismissal.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### Properties

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| dismiss | Callback<void> | No | No | Callback for the dialog box dismiss event. The developer calls it when the dialog box needs to be closed. If the dialog box does not need to be closed, it is not called, and the dialog box remains open. |
| reason | [DismissReason](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup#dismissreason12) | No | No | Type of the operation that triggers closing of the dialog box. The developer can determine the user's closing operation based on **reason** and decide whether to call **dismiss** to close the dialog box. |

#### ActionSheetButtonOptions18+

Provides button style configuration for the dialog box.

To standardize anonymous object definitions, the element definitions here have been revised in API version 18. While historical version information is preserved for anonymous objects, there may be cases where the outer element's @since version number is higher than inner elements'. This does not affect interface usability.

**Atomic service API**: This API can be used in atomic services since API version 18.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| enabled10+ | boolean | No | Yes | Whether to respond when the button is clicked. The value **true** means to respond when the button is clicked, and **false** means the opposite. Default value: **true** **Atomic service API**: This API can be used in atomic services since API version 11. |
| defaultFocus10+ | boolean | No | Yes | Whether the button is the default focus. The value **true** indicates that the button is the default focus, and **false** indicates the opposite. When the dialog box gains focus and no focus traversal is performed using the Tab key, this button responds to the Enter key by default. In the case of multiple dialog boxes, the button can automatically gain focus and respond continuously. The default Enter key response capability does not take effect when defaultFocus is true. Default value: false **Atomic service API:** This API can be used in atomic services since API version 11. |
| style10+ | [DialogButtonStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#dialogbuttonstyle10) | No | Yes | Button style. Default value: **DialogButtonStyle.DEFAULT** **Atomic service API**: This API can be used in atomic services since API version 11. |
| value8+ | string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | No | Button text. If the text is too long to display, it is truncated with an ellipsis (...). **Atomic service API**: This API can be used in atomic services since API version 11. |
| action8+ | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | No | No | Callback invoked when the button is selected. **Atomic service API**: This API can be used in atomic services since API version 11. |

#### ActionSheetOffset18+

Defines the offset of the dialog box relative to the position of **alignment**.

**Atomic service API**: This API can be used in atomic services since API version 18.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| dx | number \| string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | No | Offset of the dialog box relative to the alignment position on the x-axis. A pixel unit can be specified, for example, '10px', or a percentage string can be set, for example, '100%'. **NOTE** When no pixel unit is specified, the default unit is vp. For example, '10' is equivalent to '10vp'. |
| dy | number \| string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | No | Offset of the dialog box relative to the alignment position on the y-axis. A pixel unit can be specified, for example, '10px', or a percentage string can be set, for example, '100%'. **NOTE** When no pixel unit is specified, the default unit is vp. For example, '10' is equivalent to '10vp'. |

#### ActionSheet

#### show(deprecated)

static show(value: ActionSheetOptions)

Shows an action sheet in the given settings.

This API is supported since API version 8 and deprecated since API version 18. You are advised to use [showActionSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showactionsheet) instead. **showActionSheet** can be called only after a [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) instance is obtained.

Since API version 10, you can use [showActionSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showactionsheet) in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to specify the UI execution context.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [ActionSheetOptions](#actionsheetoptions) | Yes | Parameters of the action sheet. |

#### Examples

Directly using **ActionSheet** can lead to instance ambiguity. To avoid this, obtain the [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) object using the **getUIContext()** API and then use [showActionSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showactionsheet) to invoke the **ActionSheet.show()** method of the bound instance.

#### Example 1: Displaying an Action Sheet

This example demonstrates how to display an action sheet when a button is touched.

```
// xxx.ets
@Entry
@Component
struct ActionSheetExample {
  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Button('Click to Show ActionSheet')
        .onClick(() => {
          this.getUIContext().showActionSheet({
            title: 'ActionSheet title',
            subtitle: 'ActionSheet subtitle',
            message: 'message',
            autoCancel: true,
            confirm: {
              defaultFocus: true,
              value: 'Confirm button',
              action: () => {
                console.info('Get ActionSheet handled');
              }
            },
            cancel: () => {
              console.info('ActionSheet canceled');
            },
            onWillDismiss: (dismissDialogAction: DismissDialogAction) => {
              console.info(`reason= ${dismissDialogAction.reason}`);
              console.info('ActionSheet onWillDismiss');
              if (dismissDialogAction.reason === DismissReason.PRESS_BACK) {
                dismissDialogAction.dismiss();
              }
              if (dismissDialogAction.reason === DismissReason.TOUCH_OUTSIDE) {
                dismissDialogAction.dismiss();
              }
            },
            alignment: DialogAlignment.Bottom,
            offset: { dx: 0, dy: -10 },
            sheets: [
              {
                title: 'apples',
                action: () => {
                  console.info('apples');
                }
              },
              {
                title: 'bananas',
                action: () => {
                  console.info('bananas');
                }
              },
              {
                title: 'pears',
                action: () => {
                  console.info('pears');
                }
              }
            ]
          })
        })
    }.width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/Ae7O-1-DQIqcjiQ0gG7POA/en-us_image_0000002828671327.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3018FDAB83D4E96F6A8DC31E793182EE4C4F64C984642AAE9A4C86BC4BCD3A4)

#### Example 2: Opening a Dialog Box Outside the Main Window

This example demonstrates how to configure a dialog box to display outside the main window on a 2-in-1 device by setting [showInSubWindow](#actionsheetoptions) to **true**.

```
// xxx.ets
@Entry
@Component
struct ActionSheetExample {
  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Button('Click to Show ActionSheet')
        .onClick(() => {
          this.getUIContext().showActionSheet({
            title: 'ActionSheet title',
            subtitle: 'ActionSheet subtitle',
            message: 'message',
            autoCancel: true,
            showInSubWindow: true,
            isModal: true,
            confirm: {
              defaultFocus: true,
              value: 'Confirm button',
              action: () => {
                console.info('Get ActionSheet handled');
              }
            },
            cancel: () => {
              console.info('ActionSheet canceled');
            },
            onWillDismiss: (dismissDialogAction: DismissDialogAction) => {
              console.info(`reason= ${dismissDialogAction.reason}`);
              console.info('ActionSheet onWillDismiss');
              if (dismissDialogAction.reason === DismissReason.PRESS_BACK) {
                dismissDialogAction.dismiss();
              }
              if (dismissDialogAction.reason === DismissReason.TOUCH_OUTSIDE) {
                dismissDialogAction.dismiss();
              }
            },
            alignment: DialogAlignment.Center,
            offset: { dx: 0, dy: -10 },
            sheets: [
              {
                title: 'apples',
                action: () => {
                  console.info('apples');
                }
              },
              {
                title: 'bananas',
                action: () => {
                  console.info('bananas');
                }
              },
              {
                title: 'pears',
                action: () => {
                  console.info('pears');
                }
              }
            ]
          })
        })
    }.width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/vdJWFYLCTlmG4B8Hi4s-NQ/en-us_image_0000002800271438.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=814F5B8B6E3E04BCF1A6AFE510B6794C648009E7AEFDACA7502788131E56DB99)

#### Example 3: Setting the Dialog Box Animation

This example illustrates how to use the [transition](#actionsheetoptions) API to create custom animation effects for the dialog box's appearance and disappearance.

```
// xxx.ets
@Entry
@Component
struct ActionSheetExample {
  build() {
    Column({ space: 5 }) {
      Button('ActionSheet Set Duration')
        .onClick(() => {
          this.getUIContext().showActionSheet({
            title: 'ActionSheet 1',
            message: 'Set Animation Duration open 3 second, close 100 ms',
            autoCancel: true,
            alignment: DialogAlignment.Top,
            transition: TransitionEffect.asymmetric(TransitionEffect.OPACITY
              .animation({ duration: 3000, curve: Curve.Sharp })
              .combine(TransitionEffect.scale({ x: 1.5, y: 1.5 }).animation({ duration: 3000, curve: Curve.Sharp })),
              TransitionEffect.OPACITY.animation({ duration: 100, curve: Curve.Smooth })
                .combine(TransitionEffect.scale({ x: 0.5, y: 0.5 }).animation({ duration: 100, curve: Curve.Smooth }))),
            offset: { dx: 0, dy: -20 },
            confirm: {
              value: 'button',
              action: () => {
                console.info('Button-clicking callback');
              }
            },
            cancel: () => {
              console.info('Closed callbacks');
            },
            sheets: [
              {
                title: 'apples',
                action: () => {
                  console.info('apples');
                }
              },
              {
                title: 'bananas',
                action: () => {
                  console.info('bananas');
                }
              },
              {
                title: 'pears',
                action: () => {
                  console.info('pears');
                }
              }
            ]
          })
        }).backgroundColor(0x317aff).height('88px')
    }.width('100%').margin({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/tNpisgstSJaOstVVL5WkSQ/en-us_image_0000002800111506.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=645CAADA7CDC411BE8E222127A3105ABFF376ACAE4C148ED9C3888556399A537)

#### Example 4: Setting the Dialog Box Style

This example demonstrates how to set styles of a dialog box, including the width, height, background color, and shadow.

```
// xxx.ets
@Entry
@Component
struct ActionSheetExample {
  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center }) {
      Button('Click to Show ActionSheet')
        .onClick(() => {
          this.getUIContext().showActionSheet({
            title: 'ActionSheet title',
            subtitle: 'ActionSheet subtitle',
            message: 'message',
            autoCancel: true,
            width: 300,
            height: 350,
            cornerRadius: 20,
            borderWidth: 1,
            borderStyle: BorderStyle.Solid, // Set border style.
            borderColor: Color.Blue, // Set border color.
            backgroundColor: Color.White,
            shadow: ({
              radius: 20,
              color: Color.Grey,
              offsetX: 50,
              offsetY: 0
            }),
            confirm: {
              defaultFocus: true,
              value: 'Confirm button',
              action: () => {
                console.info('Get ActionSheet handled');
              }
            },
            cancel: () => {
              console.info('ActionSheet canceled');
            },
            onWillDismiss: (dismissDialogAction: DismissDialogAction) => {
              console.info(`reason= ${dismissDialogAction.reason}`);
              console.info('ActionSheet onWillDismiss');
              if (dismissDialogAction.reason === DismissReason.PRESS_BACK) {
                dismissDialogAction.dismiss();
              }
              if (dismissDialogAction.reason === DismissReason.TOUCH_OUTSIDE) {
                dismissDialogAction.dismiss();
              }
            },
            alignment: DialogAlignment.Bottom,
            offset: { dx: 0, dy: -10 },
            sheets: [
              {
                title: 'apples',
                action: () => {
                  console.info('apples');
                }
              },
              {
                title: 'bananas',
                action: () => {
                  console.info('bananas');
                }
              },
              {
                title: 'pears',
                action: () => {
                  console.info('pears');
                }
              }
            ]
          })
        })
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/iExqrauDT3mqaHJxxA965Q/en-us_image_0000002828551393.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D812DCBFFA2625F017FE93F13E63394267B86B4A51AEBC64722462399890720)

#### Example 5: Configuring a Dialog Box in the Hover State

This example demonstrates how to set the layout area of a dialog box in hover mode on a foldable device.

```
// xxx.ets
@Entry
@Component
struct ActionSheetExample {
  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Button('Click to Show ActionSheet')
        .onClick(() => {
          this.getUIContext().showActionSheet({
            title: 'ActionSheet title',
            subtitle: 'ActionSheet subtitle',
            message: 'message',
            autoCancel: true,
            confirm: {
              defaultFocus: true,
              value: 'Confirm button',
              action: () => {
                console.info('Get ActionSheet handled');
              }
            },
            cancel: () => {
              console.info('ActionSheet canceled');
            },
            onWillDismiss: (dismissDialogAction: DismissDialogAction) => {
              console.info(`reason= ${dismissDialogAction.reason}`);
              console.info('ActionSheet onWillDismiss');
              if (dismissDialogAction.reason === DismissReason.PRESS_BACK) {
                dismissDialogAction.dismiss();
              }
              if (dismissDialogAction.reason === DismissReason.TOUCH_OUTSIDE) {
                dismissDialogAction.dismiss();
              }
            },
            alignment: DialogAlignment.Bottom,
            offset: { dx: 0, dy: -10 },
            enableHoverMode: true,
            hoverModeArea: HoverModeAreaType.TOP_SCREEN,
            sheets: [
              {
                title: 'apples',
                action: () => {
                  console.info('apples');
                }
              },
              {
                title: 'bananas',
                action: () => {
                  console.info('bananas');
                }
              },
              {
                title: 'pears',
                action: () => {
                  console.info('pears');
                }
              }
            ]
          })
        })
    }.width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/qG7mofInQZGcDZOeiBcwuA/en-us_image_0000002828671325.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=73426A44D4077D0E2EA4AC972857B48F50C23CD3F7D012021506995A569F1268)

#### Example 6: Using Dialog Box Lifecycle Callbacks

This example demonstrates how to configure the lifecycle callbacks for the dialog box.

The **onDidAppear**, **onDidDisappear**, **onWillAppear**, and **onWillDisappear** properties are supported in [ActionSheetOptions](#actionsheetoptions) since API version 19.

```
// xxx.ets
@Entry
@Component
struct Example1 {
  @State log: string = 'Log information:';

  build() {
    Column({ space: 5 }) {
      Button('ActionSheet')
        .onClick(() => {
          this.getUIContext().showActionSheet({
            title: 'ActionSheet',
            message: 'message',
            autoCancel: true,
            alignment: DialogAlignment.Bottom,
            offset: { dx: 0, dy: -20 },
            confirm: {
              value: 'button',
              action: () => {
                console.info('ActionSheet Button-clicking callback');
              }
            },
            cancel: () => {
              console.info('ActionSheet Closed callbacks');
            },
            sheets: [
              {
                title: 'apples',
                action: () => {
                  console.info('ActionSheet apples')
                }
              },
              {
                title: 'bananas',
                action: () => {
                  console.info('ActionSheet bananas')
                }
              },
              {
                title: 'pears',
                action: () => {
                  console.info('ActionSheet pears')
                }
              }
            ],
            onDidAppear: () => {
              this.log += '# onDidAppear';
              console.info('ActionSheet,is onDidAppear!');
            },
            onDidDisappear: () => {
              this.log += '# onDidDisappear';
              console.info('ActionSheet,is onDidDisappear!');
            },
            onWillAppear: () => {
              this.log = 'Log information:onWillAppear';
              console.info('ActionSheet,is onWillAppear!');
            },
            onWillDisappear: () => {
              this.log += '# onWillDisappear';
              console.info('ActionSheet,is onWillDisappear!');
            }
          })
        })
      Text(this.log).fontSize(30).margin({ top: 200 })
    }.width('100%').margin({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/dWiKw20lQlCiAB-YKwPVOA/en-us_image_0000002828671329.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=64A9A496856FF75E138407CABE40154BA9DB7B47358323D04FBFBE453DE3C733)

#### Example 7: Customizing the Background Blur Effect

This example demonstrates how to customize the background blur effect by configuring [backgroundBlurStyleOptions](#actionsheetoptions).

The **backgroundBlurStyleOptions** property is supported in [ActionSheetOptions](#actionsheetoptions) since API version 19.

```
@Entry
@Component
struct ActionSheetExample {
  build() {
    Stack({ alignContent: Alignment.Top }) {
      Image($r('app.media.bg'))
      Column() {
        Button("ActionSheet")
          .margin(20)
          .onClick(() => {
            this.getUIContext().showActionSheet({
              title: 'ActionSheet Title',
              subtitle: 'ActionSheet Subtitle',
              message: 'ActionSheet Text',
              sheets: [
                {
                  title: 'Apples',
                  action: () => {
                    console.info('apples');
                  }
                },
                {
                  title: 'Bananas',
                  action: () => {
                    console.info('bananas');
                  }
                },
                {
                  title: 'Pears',
                  action: () => {
                    console.info('pears');
                  }
                }
              ],
              alignment: DialogAlignment.Center,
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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/9Z8JDhU6RHC1vJoUvkY7pg/en-us_image_0000002800271440.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB29B8ED9E08B0F79138DA5100E1441AFA891E701810F650E9200B7E39C5AD97)

#### Example 8: Customizing the Background Effect

This example demonstrates how to customize the background effect by configuring [backgroundEffect](#actionsheetoptions).

The **backgroundEffect** property is supported in [ActionSheetOptions](#actionsheetoptions) since API version 19.

```
@Entry
@Component
struct ActionSheetExample {
  build() {
    Stack({ alignContent: Alignment.Top }) {
      Image($r('app.media.bg'))
      Column() {
        Button("ActionSheet")
          .margin(20)
          .onClick(() => {
            this.getUIContext().showActionSheet({
              title: 'ActionSheet Title',
              subtitle: 'ActionSheet Subtitle',
              message: 'ActionSheet Text',
              sheets: [
                {
                  title: 'Apples',
                  action: () => {
                    console.info('apples');
                  }
                },
                {
                  title: 'Bananas',
                  action: () => {
                    console.info('bananas');
                  }
                },
                {
                  title: 'Pears',
                  action: () => {
                    console.info('pears');
                  }
                }
              ],
              alignment: DialogAlignment.Center,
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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/oKEVuOWKSsavhsBydBNc4g/en-us_image_0000002800111508.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3922870F9B0AF1FBCEB03C6B22336F90CC9365A0B2F77D3FE38CD94EB57A641)

#### Example 9: Setting the Immersive Light Effect of the Dialog Box

This example sets the system material of the component through the **systemMaterial** attribute in [ActionSheetOptions](#actionsheetoptions) to implement the immersive light effect. After the system material is set, nonlinear deformation and edge light flow occur during the popup process of the **ActionSheet**.

The illustration for this example shows the strong effect on a high-computing-power device. The immersive light effect of the component is adaptively adjusted based on the device computing power and the immersive light effect set by the user in the system, so you do not need to perform additional adaptation.

Since API version 26.0.0, the **systemMaterial** attribute has been added to [ActionSheetOptions](#actionsheetoptions).

```
import { uiMaterial } from '@kit.ArkUI';

@Entry
@Component
struct ActionSheetExample {
  build() {
    Stack({ alignContent: Alignment.Top }) {
      Column() {
        Button("ActionSheet")
          .margin(20)
          .onClick(() => {
            this.getUIContext().showActionSheet({
              title: 'ActionSheet Title',
              subtitle: 'ActionSheet Subtitle',
              message: 'ActionSheet Text',
              sheets: [
                {
                  title: 'Apples',
                  action: () => {
                    console.info('apples');
                  }
                },
                {
                  title: 'Bananas',
                  action: () => {
                    console.info('bananas');
                  }
                },
                {
                  title: 'Pears',
                  action: () => {
                    console.info('pears');
                  }
                }
              ],
              alignment: DialogAlignment.Center,
              systemMaterial: new uiMaterial.ImmersiveMaterial({ style: uiMaterial.ImmersiveStyle.ULTRA_THICK })
            });
          })
      }
      .height('100%')
      .width('100%')
      // Replace this with the actual resource file.
      .backgroundImage($r("app.media.img"))
      .backgroundImageSize({ width: '100%', height: '100%' })
    }
  }
}
```

Menu without system material

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/bcwS-HC8RDuwHj0tJv5vgA/en-us_image_0000002828551395.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBA75C76FEC73F927DA95222B249FFAC1BCE81E1B61F264BC2E4A2AB78831AD6)

Menu with system material

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/mVLTmR2yQzujW4i3Qw06Fw/en-us_image_0000002828671331.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F3F5D5E135F8498B216B5570CAC22BE6F25353A68574668E8146E931F3A3379)
