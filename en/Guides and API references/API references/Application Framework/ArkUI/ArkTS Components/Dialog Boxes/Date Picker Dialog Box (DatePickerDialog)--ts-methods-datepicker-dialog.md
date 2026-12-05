---
title: "Date Picker Dialog Box (DatePickerDialog)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-datepicker-dialog
fileName: ts-methods-datepicker-dialog
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Dialog Boxes"
updated: "2026-12-02 11:57:19"
---
# Date Picker Dialog Box (DatePickerDialog)

Creates a date picker based on the specified date range and displays it in a dialog box. This component is suitable for scenarios where users need to quickly select a date, such as schedule arrangement, activity arrangement, and birthday setting. Using this component simplifies the development process, provides a unified date selection user experience, and supports multiple customization options to meet different requirements.

- This component is supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.
- The functionality of this module depends on the UI execution context and cannot be used where the [UI context is not clear](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context). For details, see [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- This module does not support hot updates for the light/dark color mode. To switch between the light and dark color modes, reopen the dialog box.
- The maximum number of displayed rows differs between landscape and portrait modes. In portrait mode, the default is 5 rows. In landscape mode, it depends on the system configuration, and the default is 3 rows when no configuration is available. You can view the specific configuration value by referencing the following resource: **$r('sys.float.ohos_id_picker_show_count_landscape')**.

#### DatePickerDialog

#### show(deprecated)

static show(options?: DatePickerDialogOptions)

Shows a date picker dialog box.

This API is supported since API version 8 and deprecated since API version 18. You are advised to use [showDatePickerDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showdatepickerdialog) instead. **showDatePickerDialog** can be called only after a [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) instance is obtained.

Since API version 10, you can use the [showDatePickerDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showdatepickerdialog) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext), which ensures that the date picker dialog box is shown in the intended UI instance.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [DatePickerDialogOptions](#datepickerdialogoptions) | No | Parameters for configuring the date picker dialog box. If this parameter is not set, the dialog box is not displayed. |

#### DatePickerDialogOptions

Defines the configuration options of the date picker dialog box.

Inherited from [DatePickerOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datepicker#datepickeroptions).

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| lunar | boolean | No | Yes | Whether the date is displayed in the lunar calendar. - **true**: displayed in the lunar calendar. - **false**: not displayed in the lunar calendar. Default value: **false** **NOTE** This attribute takes effect only in the Simplified Chinese and Traditional Chinese language environments. In other language environments, setting this attribute has no effect. **Atomic service API:** This API can be used in atomic services since API version 11. |
| showTime10+ | boolean | No | Yes | Whether to display the time picker in the dialog box. - **true**: display the time picker. - **false**: do not display the time picker. Default value: **false** **NOTE** 1. When **showTime** is true, tapping the title date of the dialog box switches between the "date picker" and "date picker + time picker" pages. 2. When **showTime** is **true**, the mode parameter does not take effect, and the date-only page always displays the year, month, and day columns. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 11. |
| useMilitaryTime10+ | boolean | No | Yes | Whether the time picker displayed in the dialog box uses the 24-hour format. This parameter takes effect only when **showTime** is **true**. - true: display the 24-hour format. - false: display the 12-hour format. Default value: **false** **NOTE** When the displayed time picker uses the 12-hour format, the AM and PM indicators do not switch automatically based on the hour. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 11. |
| lunarSwitch10+ | boolean | No | Yes | Whether to display the switch for switching to the lunar calendar. - **true**: display the switch for switching to the lunar calendar. - **false**: do not display the switch for switching to the lunar calendar. Default value: **false** **NOTE** After the switch is turned on, it takes effect only in the Simplified Chinese and Traditional Chinese environments. In other language environments, the lunar calendar does not take effect. Therefore, it is recommended that the switch not be displayed in other language environments. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 11. |
| lunarSwitchStyle14+ | [LunarSwitchStyle](#lunarswitchstyle14) | No | Yes | Color style of the lunar calendar switch. This parameter takes effect only when **lunarSwitch** is **true**. Default value: **{** **selectedColor: $r('sys.color.ohos_id_color_text_primary_actived'),** **unselectedColor: $r('sys.color.ohos_id_color_switch_outline_off'),** **strokeColor: Color.White** **}** **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 14. |
| disappearTextStyle10+ | [PickerTextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-picker-common#pickertextstyle) | No | Yes | The text color, font size, and font weight of the edge items (the second item above or below the selected item). Default value: **{** **color: '#ff182431',** **font: {** **size: '14fp',** **weight: FontWeight.Regular** **}** **}** **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 11. |
| textStyle10+ | [PickerTextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-picker-common#pickertextstyle) | No | Yes | Text color, font size, and font weight of the candidate items (the first item above or below the selected item). Default value: **{** **color: '#ff182431',** **font: {** **size: '16fp',** **weight: FontWeight.Regular** **}** **}** **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 11. |
| selectedTextStyle10+ | [PickerTextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-picker-common#pickertextstyle) | No | Yes | Text color, font size, and font weight of the selected item. Default value: **{** **color: '#ff007dff',** **font: {** **size: '20fp',** **weight: FontWeight.Medium** **}** **}** **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 11. |
| acceptButtonStyle12+ | [PickerDialogButtonStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-picker-common#pickerdialogbuttonstyle12) | No | Yes | Display style, importance, role, background color, corner radius, text color, font size, font weight, font style, font list, and whether the button responds to the Enter key by default for the confirm button. Pass this parameter when you need to customize the appearance or behavior of the confirm button. If not passed, the system default button style is used. **NOTE** 1. At most one of **acceptButtonStyle** and **cancelButtonStyle** can have the **primary** field set to **true**. If both are set to **true**, the **primary** field does not take effect and remains at the default value **false**. 2. The button height is 40 vp by default and does not change in the care mode - large font scenario. Even if the button style is set to the rounded rectangle [ROUNDED_RECTANGLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttontype), the button is still displayed as a capsule button [Capsule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttontype). **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 12. |
| cancelButtonStyle12+ | [PickerDialogButtonStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-picker-common#pickerdialogbuttonstyle12) | No | Yes | Display style, importance, role, background color, corner radius, text color, font size, font weight, font style, font list, and whether the button responds to the Enter key by default for the cancel button. Pass this parameter when you need to customize the appearance or behavior of the cancel button. If not passed, the system default button style is used. **NOTE** 1. At most one of **acceptButtonStyle** and **cancelButtonStyle** can have the **primary** field set to **true**. If both are set to **true**, the **primary** field does not take effect and remains at the default value **false**. 2. The button height is 40 vp by default and does not change in the care mode - large font scenario. Even if the button style is set to the rounded rectangle [ROUNDED_RECTANGLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttontype), the button is still displayed as a capsule button [Capsule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttontype). **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 12. |
| alignment10+ | [DialogAlignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-alert-dialog-box#dialogalignment) | No | Yes | Alignment of the dialog box in the vertical direction. Default value: **DialogAlignment.Default** **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 11. |
| offset10+ | [Offset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#offset) | No | Yes | Offset of the dialog box relative to the position specified by alignment. Set this parameter when you need to fine-tune the position of the dialog box (for example, to achieve precise position control together with alignment). If not set, the dialog box is displayed at the position aligned by alignment. Default value: **{ dx: 0 , dy: 0 }** **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 11. |
| maskRect10+ | [Rectangle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-alert-dialog-box#rectangle8) | No | Yes | Mask area of the dialog box. Events within the mask area are not passed through, while events outside the mask area are passed through. Default value: **{ x: 0, y: 0, width: '100%', height: '100%' }** **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 11. |
| onAccept(deprecated) | (value: [DatePickerResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datepicker#datepickerresult)) => void | No | Yes | Triggered when the "OK" button in the dialog box is tapped. The callback parameter value is the currently selected date, including the year, month, and day. **NOTE** Supported since API version 8 and deprecated since API version 10. Use **onDateAccept** instead. |
| onCancel | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | No | Yes | Triggered when the "Cancel" button in the dialog box is tapped. Callback signature: () => void, with no parameters and no return value. **Atomic service API:** This API can be used in atomic services since API version 11. |
| onChange(deprecated) | (value: [DatePickerResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datepicker#datepickerresult)) => void | No | Yes | Triggered when the current selected item changes as the sliding picker in the dialog box is swiped. The callback parameter value is the currently selected date, including the year, month, and day. **NOTE** Supported since API version 8 and deprecated since API version 10. Use onDateChange instead. |
| onDateAccept10+ | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<Date> | No | Yes | Triggered when the "OK" button in the dialog box is tapped. Callback signature: **(value: Date) => void**, where **value** is the date selected by the user, including the year, month, and day. When **showTime** is true, it also includes the hour and minute. Developers can save the date selected by the user or execute subsequent business logic in this callback. **NOTE** When **showTime** is set to **true**, the hour and minute in **value** are those selected by the picker. Otherwise, the hour and minute in **value** are those of the system time. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 11. |
| onDateChange10+ | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<Date> | No | Yes | Triggered when the current selected item changes as the date in the dialog box is swiped. Callback signature: **(value: Date) => void**, where **value** is the currently selected date, including the year, month, and day. When **showTime** is **true**, it also includes the hour and minute. This callback is triggered in real time while the user swipes the picker, which differs from **onDateAccept**, which is triggered only after the OK button is tapped. **NOTE** When **showTime** is set to **true**, the hour and minute in value are those selected by the picker. Otherwise, the hour and minute in value are those of the system time. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 11. |
| backgroundColor11+ | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Background color of the dialog box. Default value: **Color.Transparent** **NOTE** When **backgroundColor** is set to a non-transparent color, **backgroundBlurStyle** must be set to **BlurStyle.NONE**. Otherwise, the displayed color will not meet the expected effect. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 12. |
| backgroundBlurStyle11+ | [BlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#blurstyle9) | No | Yes | Background blur material of the dialog box. Default value: **BlurStyle.COMPONENT_ULTRA_THICK** **NOTE** Set this parameter to **BlurStyle.NONE** to disable the background blur. When **backgroundBlurStyle** is set to a value other than NONE, do not set **backgroundColor**. Otherwise, the displayed color will not meet the expected effect. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 12. |
| backgroundBlurStyleOptions19+ | [BackgroundBlurStyleOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyleoptions10) | No | Yes | Background blur effect parameters, used to customize the display style of the dialog box background blur. It supports configuring attributes such as the color mode, adaptive color, and scale ratio to achieve different background blur visual effects. For the default value, see the **BackgroundBlurStyleOptions** type description. **NOTE** When not set, the default effect of **backgroundBlurStyle (BlurStyle.COMPONENT_ULTRA_THICK)** is used. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 19. |
| backgroundEffect19+ | [BackgroundEffectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundeffectoptions11) | No | Yes | Background effect parameters, used to customize the display effect of the dialog box background. It supports configuring attributes such as the blur radius, saturation, brightness, and color to achieve different background visual effects. For the default value, see the **BackgroundEffectOptions** type description. **NOTE** When not set, this parameter does not take effect, and the dialog box background blur effect is determined by **backgroundBlurStyle**. When set, it overrides the effect of **backgroundBlurStyle**. Since API version 26.0.0, after **systemMaterial** is set, neither **backgroundEffect** nor **backgroundBlurStyle** takes effect. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 19. |
| onDidAppear12+ | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | No | Yes | Event callback after the dialog box is displayed. **NOTE** 1. The normal timing sequence is: **onWillAppear** >> **onDidAppear** >> (**onDateAccept**/**onCancel**/**onDateChange**) >> **onWillDisappear** >> **onDidDisappear**. 2. Callback events that change the display effect of the dialog box set in **onDidAppear** take effect the next time **showDatePickerDialog** is called. 3. When the dialog box is rapidly and consecutively triggered to pop up and close, **onWillDisappear** may take effect before **onDidAppear**. 4. When the dialog box is closed before its entrance animation is complete, this callback is not triggered. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 12. |
| onDidDisappear12+ | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | No | Yes | Event callback after the dialog box disappears. **NOTE** 1. The normal timing sequence is: **onWillAppear** >> **onDidAppear** >> (onDateAccept/onCancel/onDateChange) >> **onWillDisappear** >> **onDidDisappear**. 2. When the dialog box is rapidly and consecutively triggered to pop up and close, **onWillDisappear** may take effect before **onDidAppear**. 3. When the dialog box is closed before its entrance animation is complete, this callback is not triggered. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 12. |
| onWillAppear12+ | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | No | Yes | Event callback before the dialog box display animation. **NOTE** 1. The normal timing sequence is: **onWillAppear** >> **onDidAppear** >> (onDateAccept/onCancel/onDateChange) >> **onWillDisappear** >> **onDidDisappear**. 2. Callback events that change the display effect of the dialog box set in **onWillAppear** take effect the next time **showDatePickerDialog** is called. 3. When the dialog box is rapidly and consecutively triggered to pop up and close, **onWillDisappear** may take effect before **onDidAppear**. 4. When the dialog box is closed before its entrance animation is complete, **onDidAppear** and subsequent callbacks are not triggered. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 12. |
| onWillDisappear12+ | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | No | Yes | Event callback before the dialog box exit animation. **NOTE** 1. The normal timing sequence is: **onWillAppear** >> **onDidAppear** >> (onDateAccept/onCancel/onDateChange) >> **onWillDisappear** >> **onDidDisappear**. 2. When the dialog box is rapidly and consecutively triggered to pop up and close, **onWillDisappear** may take effect before **onDidAppear**. 3. When the dialog box is closed before its entrance animation is complete, this callback is not triggered. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 12. |
| shadow12+ | [ShadowOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadowoptions) \| [ShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadowstyle10) | No | Yes | Shadow of the dialog box background. On 2-in-1 devices, in the default scenario, the focused shadow value is **ShadowStyle.OUTER_FLOATING_MD**, and the unfocused shadow value is **ShadowStyle.OUTER_FLOATING_SM**. Other devices have no shadow by default. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 12. |
| dateTimeOptions12+ | [DateTimeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-intl#datetimeoptionsdeprecated) | No | Yes | Whether the hour and minute are displayed with a leading zero. Currently, only the hour and minute parameters are supported, and this parameter takes effect only when **showTime** is **true**. Default value: **hour**: The default value is "2-digit" in the 24-hour format. Sets whether the hour is displayed as two digits. If the actual value is less than 10, a leading zero is added and displayed, that is, "0X". The default value is "numeric" in the 12-hour format, that is, no leading zero. The optional values are "numeric" or "2-digit". If another value is passed, the default value is used. **minute**: The default value is "2-digit". Sets whether the minute is displayed as two digits. If the actual value is less than 10, a leading zero is added and displayed, that is, "0X". The optional values are "numeric" or "2-digit". If another value is passed, the default value is used. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 12. |
| enableHoverMode14+ | boolean | No | Yes | Whether to respond to the hover state. The hover state refers to the interaction mode when devices such as foldable devices are in the hover folded state, rather than mouse hover. - true: respond to the hover state. - **false**: do not respond to the hover state. Default value: **false** **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 14. |
| hoverModeArea14+ | [HoverModeAreaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#hovermodeareatype14) | No | Yes | Default display area of the dialog box in the hover state. This parameter takes effect only when **enableHoverMode** is **true**. Default value: **HoverModeAreaType.BOTTOM_SCREEN** **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 14. |
| enableHapticFeedback18+ | boolean | No | Yes | Whether to enable touch feedback. - **true**: enable touch feedback (select this when you need to provide operation feedback to users). - **false**: disable touch feedback (select this when touch feedback is not needed or the device does not support it). Default value: **true** **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 18. **NOTE** 1. After this parameter is set to **true**, whether it takes effect depends on whether the system hardware supports it. 2. To enable touch feedback, configure the **requestPermissions** field in the "module" of the **src/main/module.json5** file of the project to enable the vibration permission. The configuration is as follows: "requestPermissions": [{"name": "ohos.permission.VIBRATE"}] |
| canLoop20+ | boolean | No | Yes | Whether cyclic scrolling is supported. - **true**: cyclic scrolling is supported. The year is linked and incremented or decremented as the month scrolls cyclically, and the month is linked and incremented or decremented as the day scrolls cyclically. - **false**: cyclic scrolling is not supported. When the year, month, or day reaches the top or bottom of its column, it can no longer be scrolled, and the year, month, and day can no longer be linked and incremented or decremented. Default value: **true** **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 20. |
| systemMaterial | [SystemUiMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemuimaterial) | No | Yes | System material of the dialog box. **NOTE** - The default value is an **ImmersiveMaterial** object whose style of **ImmersiveOptions** is **ImmersiveStyle.ULTRA_THICK**. When set to **undefined**, it is consistent with the default value. Different materials have different effects. For details about **ImmersiveMaterial**, see the [SystemUiMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemuimaterial) type definition. - This interface affects the background color [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor), background blur [backgroundBlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyle9), background blur effect [backgroundBlurStyleOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyleoptions10), background effect [backgroundEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundeffect11), border color [borderColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#bordercolor), border width [borderWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderwidth), and shadow [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow). When the system material is set, the preceding interfaces do not take effect. **Since:** 26.0.0 **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 26.0.0. |

#### LunarSwitchStyle14+

Defines the style of the lunar calendar switch in the **DatePickerDialog** component.

**Atomic service API**: This API can be used in atomic services since API version 14.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| selectedColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Background color of the switch when it is on. Default value: **$r('sys.color.ohos_id_color_text_primary_actived')** |
| unselectedColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Border color of the switch when it is off. Default value: **$r('sys.color.ohos_id_color_switch_outline_off')** |
| strokeColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Color of the inner icon of the switch. Default value: **Color.White** |

#### Example

For clarity in UI execution context, you are advised to use the [showDatePickerDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showdatepickerdialog) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).

#### Example 1: Setting the Display Time

This example demonstrates how to set the display time using **showTime**, **useMilitaryTime**, and **dateTimeOptions**.

```
// xxx.ets
@Entry
@Component
struct DatePickerDialogExample {
  selectedDate: Date = new Date('2010-01-01');

  build() {
    Column() {
      Button('DatePickerDialog')
        .margin(20)
        .onClick(() => {
          this.getUIContext().showDatePickerDialog({
            start: new Date('2000-01-01'),
            end: new Date('2100-12-31'),
            selected: this.selectedDate,
            showTime: true,
            useMilitaryTime: false,
            dateTimeOptions: { hour: 'numeric', minute: '2-digit' },
            onDateAccept: (value: Date) => {
              // Save the date settings when the OK button is touched. In this way, when the date picker dialog box is displayed again, the selected date is the date last confirmed.
              this.selectedDate = value;
              console.info('DatePickerDialog:onDateAccept()' + value.toString());
            },
            onCancel: () => {
              console.info('DatePickerDialog:onCancel()');
            },
            onDateChange: (value: Date) => {
              console.info('DatePickerDialog:onDateChange()' + value.toString());
            },
            onDidAppear: () => {
              console.info('DatePickerDialog:onDidAppear()');
            },
            onDidDisappear: () => {
              console.info('DatePickerDialog:onDidDisappear()');
            },
            onWillAppear: () => {
              console.info('DatePickerDialog:onWillAppear()');
            },
            onWillDisappear: () => {
              console.info('DatePickerDialog:onWillDisappear()');
            }
          })
        })
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/AAnUuZGvTpmbjkC__VLS-w/en-us_image_0000002800111516.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFA9510C3BEB9B887130673FC9D3128505A71C8B87489962337686CF4F0C02B3)

#### Example 2: Customizing the Style

In this example, **disappearTextStyle**, **textStyle**, **selectedTextStyle**, **acceptButtonStyle**, and **cancelButtonStyle** are configured to customize the text and button style.

```
// xxx.ets
@Entry
@Component
struct DatePickerDialogExample {
  selectedDate: Date = new Date('2010-01-01');

  build() {
    Column() {
      Button('DatePickerDialog')
        .margin(20)
        .onClick(() => {
          this.getUIContext().showDatePickerDialog({
            start: new Date('2000-01-01'),
            end: new Date('2100-12-31'),
            selected: this.selectedDate,
            disappearTextStyle: { color: '#297bec', font: { size: '20fp', weight: FontWeight.Bold } },
            textStyle: { color: Color.Black, font: { size: '18fp', weight: FontWeight.Normal } },
            selectedTextStyle: { color: Color.Blue, font: { size: '26fp', weight: FontWeight.Regular } },
            acceptButtonStyle: {
              type: ButtonType.Normal,
              style: ButtonStyleMode.NORMAL,
              role: ButtonRole.NORMAL,
              fontColor: 'rgb(81, 81, 216)',
              fontSize: '26fp',
              fontWeight: FontWeight.Bolder,
              fontStyle: FontStyle.Normal,
              fontFamily: 'sans-serif',
              backgroundColor: '#A6ACAF',
              borderRadius: 20
            },
            cancelButtonStyle: {
              type: ButtonType.Normal,
              style: ButtonStyleMode.NORMAL,
              role: ButtonRole.NORMAL,
              fontColor: Color.Blue,
              fontSize: '16fp',
              fontWeight: FontWeight.Normal,
              fontStyle: FontStyle.Italic,
              fontFamily: 'sans-serif',
              backgroundColor: '#50182431',
              borderRadius: 10
            },
            onDateAccept: (value: Date) => {
              // Save the date settings when the OK button is touched. In this way, when the date picker dialog box is displayed again, the selected date is the date last confirmed.
              this.selectedDate = value;
              console.info('DatePickerDialog:onDateAccept()' + value.toString());
            },
            onCancel: () => {
              console.info('DatePickerDialog:onCancel()');
            },
            onDateChange: (value: Date) => {
              console.info('DatePickerDialog:onDateChange()' + value.toString());
            },
            onDidAppear: () => {
              console.info('DatePickerDialog:onDidAppear()');
            },
            onDidDisappear: () => {
              console.info('DatePickerDialog:onDidDisappear()');
            },
            onWillAppear: () => {
              console.info('DatePickerDialog:onWillAppear()');
            },
            onWillDisappear: () => {
              console.info('DatePickerDialog:onWillDisappear()');
            }
          });
        })
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/Fm4_DJCMRF-jISfwEceAhg/en-us_image_0000002828551403.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=8433E664CDDCFFB37BFD0083BF80589F4C6D63334DB09A47F7BD6A6375D70E8A)

To implement a fully customized date picker dialog box, create a [custom dialog box](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-custom-dialog-box) and then implement the [DatePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datepicker) component.

#### Example 3: Configuring a Dialog Box in the Hover State

This example demonstrates how to set the layout area of a dialog box when the device is in semi-folded mode.

```
@Entry
@Component
struct DatePickerDialogExample {
  selectedDate: Date = new Date('2010-01-01');

  build() {
    Column() {
      Button('DatePickerDialog')
        .margin(20)
        .onClick(() => {
          this.getUIContext().showDatePickerDialog({
            start: new Date('2000-01-01'),
            end: new Date('2100-12-31'),
            selected: this.selectedDate,
            showTime: true,
            useMilitaryTime: false,
            disappearTextStyle: { color: Color.Pink, font: { size: '22fp', weight: FontWeight.Bold }},
            textStyle: { color: '#ff00ff00', font: { size: '18fp', weight: FontWeight.Normal }},
            selectedTextStyle: { color: '#ff182431', font: { size: '14fp', weight: FontWeight.Regular }},
            onDateAccept: (value: Date) => {
              // Save the date settings when the OK button is touched. In this way, when the date picker dialog box is displayed again, the selected date is the date last confirmed.
              this.selectedDate = value;
              console.info('DatePickerDialog:onDateAccept()' + value.toString());
            },
            onCancel: () => {
              console.info('DatePickerDialog:onCancel()');
            },
            onDateChange: (value: Date) => {
              console.info('DatePickerDialog:onDateChange()' + value.toString());
            },
            onDidAppear: () => {
              console.info('DatePickerDialog:onDidAppear()');
            },
            onDidDisappear: () => {
              console.info('DatePickerDialog:onDidDisappear()');
            },
            onWillAppear: () => {
              console.info('DatePickerDialog:onWillAppear()');
            },
            onWillDisappear: () => {
              console.info('DatePickerDialog:onWillDisappear()');
            },
            enableHoverMode: true,
            hoverModeArea: HoverModeAreaType.TOP_SCREEN
          });
        })
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/4bsSxg-cRfi3sHF4RnXVYg/en-us_image_0000002828671339.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=45EA32E242067662C64FE02270FEF0B0CE22FF33A1B931CDB06ED28F1D809066)

#### Example 4: Setting the Dialog Box Position

This example demonstrates how to set the position of a dialog box using **alignment** and **offset**.

```
// xxx.ets
@Entry
@Component
struct DatePickerDialogExample {
  selectedDate: Date = new Date('2010-01-01');

  build() {
    Column() {
      Button('DatePickerDialog')
        .margin(20)
        .onClick(() => {
          this.getUIContext().showDatePickerDialog({
            start: new Date('2000-01-01'),
            end: new Date('2100-12-31'),
            selected: this.selectedDate,
            alignment: DialogAlignment.Center,
            offset: { dx: 20, dy: 0 },
            onDateAccept: (value: Date) => {
              // Save the date settings when the OK button is touched. In this way, when the date picker dialog box is displayed again, the selected date is the date last confirmed.
              this.selectedDate = value;
              console.info('DatePickerDialog:onDateAccept()' + value.toString());
            }
          });
        })
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/TduQAYjHRuyQsUkobBp4FA/en-us_image_0000002800271450.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=74405C459C34B9D202381772A4DA9CE77D38ED77D00011CC48EED11E81A4C3C0)

#### Example 5: Setting the Mask Area

This example demonstrates how to set the mask area using **maskRect**.

```
// xxx.ets
@Entry
@Component
struct DatePickerDialogExample {
  selectedDate: Date = new Date('2010-01-01');

  build() {
    Column() {
      Button('DatePickerDialog')
        .margin(20)
        .onClick(() => {
          this.getUIContext().showDatePickerDialog({
            start: new Date('2000-01-01'),
            end: new Date('2100-12-31'),
            selected: this.selectedDate,
            maskRect: {
              x: 30,
              y: 60,
              width: '100%',
              height: '60%'
            },
            onDateAccept: (value: Date) => {
              // Save the date settings when the OK button is touched. In this way, when the date picker dialog box is displayed again, the selected date is the date last confirmed.
              this.selectedDate = value;
              console.info('DatePickerDialog:onDateAccept()' + value.toString());
            }
          });
        })
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/0leSPqMbSLmR-lpCRSctow/en-us_image_0000002800111518.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=0540313EA82AA95C0CD735788A6363648834CD13659E0C66451313B9EB588605)

#### Example 6: Setting the Background

This example demonstrates how to set the dialog box background using **backgroundColor**, **backgroundBlurStyle**, and **shadow**.

```
// xxx.ets
@Entry
@Component
struct DatePickerDialogExample {
  selectedDate: Date = new Date('2010-01-01');

  build() {
    Column() {
      Button('DatePickerDialog')
        .margin(20)
        .onClick(() => {
          this.getUIContext().showDatePickerDialog({
            start: new Date('2000-01-01'),
            end: new Date('2100-12-31'),
            selected: this.selectedDate,
            backgroundColor: 'rgb(204, 226, 251)',
            backgroundBlurStyle: BlurStyle.NONE,
            shadow: ShadowStyle.OUTER_FLOATING_SM,
            onDateAccept: (value: Date) => {
              // Save the date settings when the OK button is touched. In this way, when the date picker dialog box is displayed again, the selected date is the date last confirmed.
              this.selectedDate = value;
              console.info('DatePickerDialog:onDateAccept()' + value.toString());
            }
          });
        })
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/f4YVARCWQFiBDGXm21KAsg/en-us_image_0000002828551405.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=7322C11ED3379601956D2722E7734BFA512E5FECE69F600E7E58905A727FB9BC)

#### Example 7: Switching Between Gregorian and Lunar Calendars

This example demonstrates how to set the date picker dialog box to display either the Gregorian (solar) calendar or the lunar calendar using **lunar** and **lunarSwitch**.

```
// xxx.ets
@Entry
@Component
struct DatePickerDialogExample {
  selectedDate: Date = new Date('2010-11-09');

  build() {
    Column() {
      Button('DatePickerDialog')
        .margin(20)
        .onClick(() => {
          this.getUIContext().showDatePickerDialog({
            start: new Date('2000-01-01'),
            end: new Date('2100-12-31'),
            selected: this.selectedDate,
            lunar: false,
            onDateAccept: (value: Date) => {
              // Save the date settings when the OK button is touched. In this way, when the date picker dialog box is displayed again, the selected date is the date last confirmed.
              this.selectedDate = value;
              console.info('DatePickerDialog:onDateAccept()' + value.toString());
            }
          });
        })

      Button('Lunar DatePickerDialog')
        .margin(20)
        .onClick(() => {
          this.getUIContext().showDatePickerDialog({
            start: new Date('2000-01-01'),
            end: new Date('2100-12-31'),
            selected: this.selectedDate,
            lunar: true,
            lunarSwitch: true,
            onDateAccept: (value: Date) => {
              this.selectedDate = value;
              console.info('DatePickerDialog:onDateAccept()' + value.toString());
            }
          });
        })
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/1fcxrE3rTfWxtdcMjyS5ew/en-us_image_0000002828671341.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=0723C2FA77E8AC05FCEFE1A7CD1368F1E319A1334CBA6B37DF1DDBEF722C18ED)

#### Example 8: Setting Display of Month and Day Columns

This example demonstrates how to configure the **mode** parameter to display only the month and day columns in the date picker dialog box.

```
// xxx.ets
@Entry
@Component
struct DatePickerDialogExample {
  selectedDate: Date = new Date('2010-10-13');

  build() {
    Column() {
      Button('DatePickerDialog')
        .margin(20)
        .onClick(() => {
          this.getUIContext().showDatePickerDialog({
            start: new Date('2000-01-01'),
            end: new Date('2100-12-31'),
            selected: this.selectedDate,
            mode: DatePickerMode.MONTH_AND_DAY,
            onDateAccept: (value: Date) => {
              // Save the date settings when the OK button is touched. In this way, when the date picker dialog box is displayed again, the selected date is the date last confirmed.
              this.selectedDate = value;
              console.info('DatePickerDialog:onDateAccept()' + value.toString());
            }
          });
        })
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/88TCwpmUTzWhhJd9oVHDfQ/en-us_image_0000002800271452.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=37E5CE6000AA77D950C381D59020FFA1A55E731CBEF4B31F98B1D18E5A155B92)

#### Example 9: Setting Cyclic Scrolling

This example demonstrates how to set whether to enable cyclic scrolling using **canLoop**, available since API version 20.

```
// xxx.ets
@Entry
@Component
struct DatePickerDialogExample {
  @State isLoop: boolean = true;
  selectedDate: Date = new Date('2009-12-31');

  build() {
    Column() {
      Button('DatePickerDialog')
        .margin(20)
        .onClick(() => {
          this.getUIContext().showDatePickerDialog({
            start: new Date('2000-01-01'),
            end: new Date('2100-12-31'),
            selected: this.selectedDate,
            canLoop: this.isLoop,
            onDateAccept: (value: Date) => {
              // Save the date settings when the OK button is touched. In this way, when the date picker dialog box is displayed again, the selected date is the date last confirmed.
              this.selectedDate = value;
              console.info('DatePickerDialog:onDateAccept()' + value.toString());
            }
          });
        })

      Row() {
        Text ('Loop scrolling').fontSize(20)
        Toggle({ type: ToggleType.Switch, isOn: true })
          .onChange((isOn: boolean) => {
            this.isLoop = isOn;
          })
      }.position({ x: '60%', y: '40%' })
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/08zC8un-TCGn-PfP_hl3Bw/en-us_image_0000002800111520.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC71CCEE4317D1E097C36C8B07690B76CF25030863AC270EC27AA30E4EFE4E22)

#### Example 10: Customizing the Background Blur Effect

This example demonstrates how to customize the background blur effect by configuring [backgroundBlurStyleOptions](#datepickerdialogoptions), available since API version 19.

```
@Entry
@Component
struct DatePickerDialogExample {
  selectedDate: Date = new Date('2010-01-01');

  build() {
    Stack({ alignContent: Alignment.Top }) {
      // Replace $r('app.media.bg') with the image resource file required by the developer.
      Image($r('app.media.bg'))
      Column() {
        Button('DatePickerDialog')
          .margin(20)
          .onClick(() => {
            this.getUIContext().showDatePickerDialog({
              start: new Date('2000-01-01'),
              end: new Date('2100-12-31'),
              selected: this.selectedDate,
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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/e3YoCYCJToCLGtQM3oA9Ng/en-us_image_0000002828551407.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=D932E0EAA0152090128FD8DE180BDD0EB7A4D14B0A31CA65E2E04563A1F3EC8E)

#### Example 11: Customizing the Background Effect

This example demonstrates how to customize the background effect by configuring [backgroundEffect](#datepickerdialogoptions). This functionality is supported since API version 19.

```
@Entry
@Component
struct DatePickerDialogExample {
  selectedDate: Date = new Date('2010-01-01');

  build() {
    Stack({ alignContent: Alignment.Top }) {
      // Replace $r('app.media.bg') with the image resource file you use.
      Image($r('app.media.bg'))
      Column() {
        Button('DatePickerDialog')
          .margin(20)
          .onClick(() => {
            this.getUIContext().showDatePickerDialog({
              start: new Date('2000-01-01'),
              end: new Date('2100-12-31'),
              selected: this.selectedDate,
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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/yhoNHbRqSIe1iiSbGLKN8g/en-us_image_0000002828671343.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A9EC3BB37ED6C1DF15D3957F17B2B168C66E149E47DA765CDB9D6283BEF5F4A)

#### Example 12: Setting the System Material

This example implements the system material effect by configuring [systemMaterial](#datepickerdialogoptions).

Since API version 26.0.0, the **systemMaterial** attribute has been added to **DatePickerDialogOptions**.

```
import { uiMaterial } from '@kit.ArkUI';

@Entry
@Component
struct DatePickerDialogExample {
  selectedDate: Date = new Date('2010-01-01');

  build() {
    Stack({ alignContent: Alignment.Top }) {
      Column() {
        Button('DatePickerDialog')
          .margin(20)
          .onClick(() => {
            this.getUIContext().showDatePickerDialog({
              selected: this.selectedDate,
              systemMaterial: new uiMaterial.ImmersiveMaterial({ style: uiMaterial.ImmersiveStyle.ULTRA_THICK })
            });
          })
      }.width('100%')
    }
  }
}
```
