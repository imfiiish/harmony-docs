---
title: "Time Picker Dialog Box (TimePickerDialog)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-timepicker-dialog
fileName: ts-methods-timepicker-dialog
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Dialog Boxes"
updated: "2026-12-02 11:57:31"
---
# Time Picker Dialog Box (TimePickerDialog)

A time picker dialog box is a dialog box that allows users to select a time from the 24-hour range through scrolling. This component is applicable to scenarios where users need to select a time, such as setting an alarm clock, scheduling, or booking a time. This component provides intuitive time selection interaction, supports switching between the 12-hour format and 24-hour format, and allows you to customize the style and layout, helping your app quickly implement the time selection function and improving user experience.

- The APIs of this module are supported since API version 8. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The functionality of this module depends on UI context. This means that the APIs of this module cannot be used where [the UI context is ambiguous](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context). For details, see [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- This module does not support dynamic updates for color mode (light or dark) changes. To apply a new color mode, close and reopen the dialog box.
- The maximum number of rows that can be displayed varies by screen orientation: In portrait mode, the default number of rows is 5. In landscape mode, the number of rows depends on the system configuration. If no system configuration is set, the default is 3 rows. To check the specific system configuration value for landscape mode, use **$r('sys.float.ohos_id_picker_show_count_landscape')**.

#### TimePickerDialog

#### show(deprecated)

static show(options?: TimePickerDialogOptions)

Shows a time picker dialog box.

This API is supported since API version 8 and deprecated since API version 18. You are advised to use [showTimePickerDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showtimepickerdialog) instead. **showTimePickerDialog** can be called only after a [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) instance is obtained.

Since API version 10, you can use the [showTimePickerDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showtimepickerdialog) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext), which ensures that the time picker dialog box is shown in the intended UI instance.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [TimePickerDialogOptions](#timepickerdialogoptions) | No | Parameters of the time picker dialog box. If the parameter is not specified, the dialog box is not displayed. |

#### TimePickerDialogOptions

Defines the configuration options of the time picker dialog box.

Inherited from [TimePickerOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-timepicker#timepickeroptions).

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| useMilitaryTime | boolean | No | Yes | Whether to display the time in 24-hour format or 12-hour format. - **true**: 24-hour format. - **false**: 12-hour format. Default value: **false**. **Note**: The enableCascade parameter takes effect only when this parameter is set to false. **Atomic service API**: This API can be used in atomic services since API version 11. |
| disappearTextStyle10+ | [PickerTextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-picker-common#pickertextstyle) | No | Yes | Text color, font size, and font weight of edge items (the second item above or below the selected item). Default value: { color: '#ff182431', font: { size: '14fp', weight: FontWeight.Regular } } **Atomic service API**: This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only in the stage model. |
| textStyle10+ | [PickerTextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-picker-common#pickertextstyle) | No | Yes | Text color, font size, and font weight of candidate items (the first item immediately above or below the selected item). Default value: { color: '#ff182431', font: { size: '16fp', weight: FontWeight.Regular } } **Atomic service API**: This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only in the stage model. |
| selectedTextStyle10+ | [PickerTextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-picker-common#pickertextstyle) | No | Yes | Font color, font size, and font weight of the selected item. Default value: { color: '#ff007dff', font: { size: '20fp', weight: FontWeight.Medium } } **Atomic service API**: This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only in the stage model. |
| acceptButtonStyle12+ | [PickerDialogButtonStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-picker-common#pickerdialogbuttonstyle12) | No | Yes | Style of the accept button. Default value: See [PickerDialogButtonStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-picker-common#pickerdialogbuttonstyle12). **NOTE** 1. In **acceptButtonStyle** and **cancelButtonStyle**, at most one **primary** field can be set to **true**. If both are set to **true**, the **primary** field will remain at the default value of **false**. 2. The default button height is 40 vp, and the unit of **borderRadius** is vp. The default button height remains fixed even in accessibility and large-font modes. In addition, even if the button style is set to [ROUNDED_RECTANGLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttontype), the displayed effect is still a capsule button ([Capsule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttontype)). **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| cancelButtonStyle12+ | [PickerDialogButtonStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-picker-common#pickerdialogbuttonstyle12) | No | Yes | Style of the cancel button. Default value: See [PickerDialogButtonStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-picker-common#pickerdialogbuttonstyle12). **NOTE** 1. In **acceptButtonStyle** and **cancelButtonStyle**, at most one **primary** field can be set to **true**. If both are set to **true**, the **primary** field will remain at the default value of **false**. 2. The default button height is 40 vp, and the unit of **borderRadius** is vp. The default button height remains fixed even in accessibility and large-font modes. In addition, even if the button style is set to [ROUNDED_RECTANGLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttontype), the displayed effect is still a capsule button ([Capsule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttontype)). **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| alignment10+ | [DialogAlignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-alert-dialog-box#dialogalignment) | No | Yes | Alignment mode of the dialog box in the vertical direction. Default value: **DialogAlignment.Default** **Atomic service API**: This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only in the stage model. |
| offset10+ | [Offset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#offset) | No | Yes | Offset of the dialog box relative to the alignment position. Default value: **{ dx: 0 , dy: 0 }** Unit: vp **Atomic service API**: This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only in the stage model. |
| maskRect10+ | [Rectangle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-alert-dialog-box#rectangle8) | No | Yes | Mask area of the dialog box. Events outside the mask area are transparently transmitted, and events within the mask area are not. Default value: **{ x: 0, y: 0, width: '100%', height: '100%' }** **Atomic service API**: This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only in the stage model. |
| onAccept | (value: [TimePickerResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-timepicker#timepickerresult)) => void | No | Yes | Callback invoked when the OK button in the dialog box is clicked. The callback parameter is the selected time value, which is of the **TimePickerResult** type. **Atomic service API**: This API can be used in atomic services since API version 11. |
| onCancel | () => void | No | Yes | Callback invoked when the cancel button in the dialog box is clicked. This callback has no parameter. **Atomic service API**: This API can be used in atomic services since API version 11. |
| onChange | (value: [TimePickerResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-timepicker#timepickerresult)) => void | No | Yes | Triggered when the text picker in the dialog box snaps to the selected item. The callback parameter is the selected time value, which is of the **TimePickerResult** type. **Atomic service API**: This API can be used in atomic services since API version 11. |
| backgroundColor11+ | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Backplane color of the dialog box. Default value: **Color.Transparent** **NOTE** 1. When **backgroundColor** is set to a non-transparent color, **backgroundBlurStyle** must be set to **BlurStyle.NONE**; otherwise, the color display may not meet the expected effect. 2. In 26.0.0 and later versions, the **backgroundColor** parameter does not take effect after **systemMaterial** is set. **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| backgroundBlurStyle11+ | [BlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#blurstyle9) | No | Yes | Background blur style of the dialog box. Default value: **BlurStyle.COMPONENT_ULTRA_THICK** **NOTE** 1. Setting this parameter to **BlurStyle.NONE** disables the background blur. When **backgroundBlurStyle** is set to a value other than **NONE**, do not set **backgroundColor**. If you do, the color display may not produce the expected visual effect. 2. Since API version 26.0.0, **backgroundBlurStyle** does not take effect after **systemMaterial** is set. **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| backgroundBlurStyleOptions19+ | [BackgroundBlurStyleOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyleoptions10) | No | Yes | Background blur effect parameter, which is used to customize the display style of the pop-up window background blur. You can configure attributes such as the color mode, adaptive color, and zoom ratio to achieve different background blur effects. **NOTE** If this parameter is not set, the default effect of [backgroundBlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyle9) (**BlurStyle.COMPONENT_ULTRA_THICK**) is used. **Atomic service API**: This API can be used in atomic services since API version 19. **Model restriction:** This API can be used only in the stage model. |
| backgroundEffect19+ | [BackgroundEffectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundeffectoptions11) | No | Yes | Background effect parameter, which is used to customize the display effect of the pop-up window background. You can configure attributes such as the blur radius, saturation, brightness, and color to achieve different background effects. **NOTE** If this parameter is not set, the setting does not take effect. In this case, the background blur effect of the dialog box is determined by [backgroundBlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyle9). If this parameter is set, the **backgroundBlurStyle** effect will be overwritten. From API version 26.0.0, after **systemMaterial** is set, neither **backgroundEffect** nor **backgroundBlurStyle** takes effect. **Atomic service API**: This API can be used in atomic services since API version 19. **Model restriction:** This API can be used only in the stage model. |
| onDidAppear12+ | () => void | No | Yes | Event callback after the dialog box appears. **NOTE** 1. The normal timing sequence is as follows: onWillAppear > onDidAppear > (onAccept/onCancel/onChange) > onWillDisappear > onDidDisappear. 2. You can set the callback event for changing the dialog box display effect in **onDidAppear**. The settings take effect next time the dialog box appears. 3. If the user closes the dialog box immediately after it appears, **onWillDisappear** is invoked before **onDidAppear**. 4. If the dialog box is closed before its entrance animation is finished, this callback is not invoked. **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| onDidDisappear12+ | () => void | No | Yes | Event callback after the dialog box disappears. **NOTE** 1. The normal timing sequence is as follows: onWillAppear > onDidAppear > (onAccept/onCancel/onChange) > onWillDisappear > onDidDisappear. **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| onWillAppear12+ | () => void | No | Yes | Event callback when the dialog box is about to appear. **NOTE** 1. The normal timing sequence is as follows: onWillAppear > onDidAppear > (onAccept/onCancel/onChange) > onWillDisappear > onDidDisappear. 2. You can set the callback event for changing the dialog box display effect in **onWillAppear**. The settings take effect next time the dialog box appears. **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| onWillDisappear12+ | () => void | No | Yes | Event callback when the dialog box is about to disappear. **NOTE** 1. The normal timing sequence is as follows: onWillAppear > onDidAppear > (onAccept/onCancel/onChange) > onWillDisappear > onDidDisappear. 2. If the user closes the dialog box immediately after it appears, **onWillDisappear** is invoked before **onDidAppear**. **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| shadow12+ | [ShadowOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadowoptions) \| [ShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadowstyle10) | No | Yes | Shadow of the dialog box. Default value on 2-in-1 devices: **ShadowStyle.OUTER_FLOATING_MD** when the dialog box is focused and **ShadowStyle.OUTER_FLOATING_SM** otherwise. On other devices, the dialog box has no shadow by default. **NOTE** In API version 26.0.0 and later, the **shadow** effect does not take effect after **systemMaterial** is set. **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| dateTimeOptions12+ | [DateTimeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-intl#datetimeoptionsdeprecated) | No | Yes | Whether to display leading zeros for the time. Currently, only the **hour** and **minute** parameters can be set. Setting other parameters does not take effect. Default value: **hour**: For the 24-hour format, the default value is **"2-digit"**, meaning the hour is displayed as a two-digit number. If the actual value is less than 10, a leading zero is added, displayed as "0X". For the 12-hour format, the default value is **"numeric"**, meaning no leading zero. **minute**: The default value is **"2-digit"**, meaning the minute is displayed as a two-digit number. If the actual value is less than 10, a leading zero is added, displayed as "0X". **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction:** This API can be used only in the stage model. |
| enableHoverMode14+ | boolean | No | Yes | Whether to enable the hover mode. The hover state refers to the interaction mode when a device such as a foldable device is in the hover and folded state, not the mouse hover state. - **true**: Respond when the device is in semi-folded mode. - **false**: Do not respond when the device is in semi-folded mode. Default value: **false**. **Atomic service API**: This API can be used in atomic services since API version 14. **Model restriction:** This API can be used only in the stage model. |
| hoverModeArea14+ | [HoverModeAreaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#hovermodeareatype14) | No | Yes | Display area of the dialog box in hover mode. This parameter is valid only when **enableHoverMode** is set to **true**. Default value: **HoverModeAreaType.BOTTOM_SCREEN** **Atomic service API**: This API can be used in atomic services since API version 14. **Model restriction:** This API can be used only in the stage model. |
| onEnterSelectedArea18+ | Callback<[TimePickerResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-timepicker#timepickerresult)> | No | Yes | Callback invoked when the sliding distance of the current column exceeds half of the height of the selected item and the item enters the selection zone during scrolling. The difference between this event and the **onChange** event is that this event is triggered in real time during the sliding, which is applicable to scenarios where a real-time listener is required. The **onChange** event is triggered after the item is moved back to the selected position, which is applicable to scenarios where the final selected value needs to be confirmed. **NOTE** When **enableCascade** is set to **true**, using this callback is not recommended due to the interdependent relationship between the AM/PM and hour columns. This callback indicates the moment an option enters the divider area during scrolling, and only the value of the currently scrolled column will change. The values of other non-scrolled columns will remain unchanged. **Atomic service API**: This API can be used in atomic services since API version 18. **Model restriction:** This API can be used only in the stage model. |
| enableCascade18+ | boolean | No | Yes | Whether the AM/PM indicator automatically switches based on the hour value. Only takes effect when **useMilitaryTime** is set to **false**. - **true**: The AM/PM indicator automatically switches based on the hour value. - **false**: The AM/PM indicator remains static regardless of hour changes. Default value: **false**. **Atomic service API**: This API can be used in atomic services since API version 18. **Model restriction:** This API can be used only in the stage model. |
| enableHapticFeedback18+ | boolean | No | Yes | Whether to enable haptic feedback. - **true**: Enable haptic feedback. - **false**: Disable haptic feedback. Default value: **true**. **Atomic service API**: This API can be used in atomic services since API version 18. **Model restriction:** This API can be used only in the stage model. **NOTE** 1. Whether this parameter takes effect after being set to **true** depends on hardware support. 2. To enable haptic feedback, you must declare the following permission under **requestPermissions** in **module** in **src/main/module.json5** of the project. "requestPermissions": [{"name": "ohos.permission.VIBRATE"}] |
| systemMaterial | [SystemUiMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemuimaterial) | No | Yes | System material of the dialog box. **NOTE** - Default value: [ImmersiveMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersivematerial) object whose **style** in [ImmersiveOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersiveoptions) is **ImmersiveStyle.ULTRA_THICK** If this parameter is set to **undefined**, the default value is used. - Different materials produce distinct effects. This API impacts the following attributes: [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor), [backgroundBlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyle9), [backgroundEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundeffect11), [borderColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#bordercolor), [borderWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderwidth), and [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow). When the system material is set, the aforementioned attributes do not take effect. **Since:** 26.0.0 **Model restriction:** This API can be used only in the stage model. **Atomic service API**: This API can be used in atomic services since API version 26.0.0. |

#### Example

For clarity in UI execution context, you are advised to use the [showTimePickerDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#showtimepickerdialog) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).

#### Example 1: Setting the Display Time Format

This example demonstrates how to set the display time using **useMilitaryTime**, **dateTimeOptions**, and **format**.

```
@Entry
@Component
struct TimePickerDialogExample {
  private selectTime: Date = new Date('2020-12-25T08:30:00');

  build() {
    Column() {
      Button('TimePickerDialog 12-hour format')
        .margin(20)
        .onClick(() => {
          this.getUIContext().showTimePickerDialog({
            selected: this.selectTime,
            format: TimePickerFormat.HOUR_MINUTE,
            useMilitaryTime: false,
            dateTimeOptions: { hour: 'numeric', minute: '2-digit' },
            onAccept: (value: TimePickerResult) => {
              // Set selectTime to the time when the OK button is clicked. In this way, when the dialog box is displayed again, the selected time is the time when the operation was confirmed last time.
              if (value.hour != undefined && value.minute != undefined) {
                this.selectTime.setHours(value.hour, value.minute);
                console.info('TimePickerDialog:onAccept()' + JSON.stringify(value));
              }
            },
            onCancel: () => {
              console.info('TimePickerDialog:onCancel()');
            },
            onChange: (value: TimePickerResult) => {
              console.info('TimePickerDialog:onChange()' + JSON.stringify(value));
            },
            onDidAppear: () => {
              console.info('TimePickerDialog:onDidAppear()');
            },
            onDidDisappear: () => {
              console.info('TimePickerDialog:onDidDisappear()');
            },
            onWillAppear: () => {
              console.info('TimePickerDialog:onWillAppear()');
            },
            onWillDisappear: () => {
              console.info('TimePickerDialog:onWillDisappear()');
            }
          });
        })
      Button('TimePickerDialog 24-hour format')
        .margin(20)
        .onClick(() => {
          this.getUIContext().showTimePickerDialog({
            selected: this.selectTime,
            format: TimePickerFormat.HOUR_MINUTE_SECOND,
            useMilitaryTime: true,
            onAccept: (value: TimePickerResult) => {
              if (value.hour != undefined && value.minute != undefined) {
                this.selectTime.setHours(value.hour, value.minute);
                console.info('TimePickerDialog:onAccept()' + JSON.stringify(value));
              }
            },
          })
        })
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/8DL4mwmVSKuq8pRGHN3chw/en-us_image_0000002800271454.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=67780F80FDBAA0BF7EDB64170E6A8A46C0819058C8255D33012DA04A9A86019B)

#### Example 2: Customizing the Style

In this example, **disappearTextStyle**, **textStyle**, **selectedTextStyle**, **acceptButtonStyle**, and **cancelButtonStyle** are configured to customize the text and button style.

```
// xxx.ets
@Entry
@Component
struct TimePickerDialogExample {
  private selectTime: Date = new Date('2020-12-25T08:30:00');

  build() {
    Column() {
      Button('TimePickerDialog 12-hour format')
        .margin(20)
        .onClick(() => {
          this.getUIContext().showTimePickerDialog({
            disappearTextStyle: { color: '#297bec', font: { size: 15, weight: FontWeight.Lighter } },
            textStyle: { color: Color.Black, font: { size: 20, weight: FontWeight.Normal } },
            selectedTextStyle: { color: Color.Blue, font: { size: 30, weight: FontWeight.Bolder } },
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
            onAccept: (value: TimePickerResult) => {
              if (value.hour != undefined && value.minute != undefined) {
                this.selectTime.setHours(value.hour, value.minute);
                console.info('TimePickerDialog:onAccept()' + JSON.stringify(value));
              }
            }
          });
        })
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/Ivp0Zan9QLWrzM_FyjZrsQ/en-us_image_0000002800111522.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=E535886E49393911A14434BE668FFCC0531BF0AD22629708526F90D72B98E89C)

#### Example 3: Configuring a Dialog Box in the Hover State

This example demonstrates how to set the layout area of a dialog box in hover mode on a foldable device.

```
@Entry
@Component
struct TimePickerDialogExample {
  private selectTime: Date = new Date('2020-12-25T08:30:00');

  build() {
    Column() {
      Button('TimePickerDialog 12-hour format')
        .margin(20)
        .onClick(() => {
          this.getUIContext().showTimePickerDialog({
            selected: this.selectTime,
            disappearTextStyle: { color: Color.Red, font: { size: 15, weight: FontWeight.Lighter } },
            textStyle: { color: Color.Black, font: { size: 20, weight: FontWeight.Normal } },
            selectedTextStyle: { color: Color.Blue, font: { size: 30, weight: FontWeight.Bolder } },
            onAccept: (value: TimePickerResult) => {
              // Set selectTime to the time when the OK button is clicked. In this way, when the dialog box is displayed again, the selected time is the time when the operation was confirmed last time.
              if (value.hour != undefined && value.minute != undefined) {
                this.selectTime.setHours(value.hour, value.minute);
                console.info('TimePickerDialog:onAccept()' + JSON.stringify(value));
              }
            },
            onCancel: () => {
              console.info('TimePickerDialog:onCancel()');
            },
            onChange: (value: TimePickerResult) => {
              console.info('TimePickerDialog:onChange()' + JSON.stringify(value));
            },
            onDidAppear: () => {
              console.info('TimePickerDialog:onDidAppear()');
            },
            onDidDisappear: () => {
              console.info('TimePickerDialog:onDidDisappear()');
            },
            onWillAppear: () => {
              console.info('TimePickerDialog:onWillAppear()');
            },
            onWillDisappear: () => {
              console.info('TimePickerDialog:onWillDisappear()');
            },
            enableHoverMode: true,
            hoverModeArea: HoverModeAreaType.TOP_SCREEN
          });
        })
    }.width('100%')
  }
}
```

#### Example 4: Setting the Dialog Box Position

This example demonstrates how to set the position of a dialog box using **alignment** and **offset**.

```
// xxx.ets
@Entry
@Component
struct TimePickerDialogExample {
  private selectTime: Date = new Date('2020-12-25T08:30:00');

  build() {
    Column() {
      Button('TimePickerDialog')
        .margin(20)
        .onClick(() => {
          this.getUIContext().showTimePickerDialog({
            alignment: DialogAlignment.Center,
            offset: { dx: 20 , dy: 0 },
            onAccept: (value: TimePickerResult) => {
              // Set selectTime to the time when the OK button is clicked. In this way, when the dialog box is displayed again, the selected time is the time when the operation was confirmed last time.
              if (value.hour != undefined && value.minute != undefined) {
                this.selectTime.setHours(value.hour, value.minute);
                console.info('TimePickerDialog:onAccept()' + JSON.stringify(value));
              }
            }
          });
        })
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/fkGz1ohLShaOjfn9nZfxzw/en-us_image_0000002828551409.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=515451D9CC75DDF9CFD73D681A1BD14EFED2F49FB16514B8D9C05ECB5FE7D834)

#### Example 5: Setting the Mask Area

This example demonstrates how to set the mask area using **maskRect**.

```
// xxx.ets
@Entry
@Component
struct TimePickerDialogExample {
  private selectTime: Date = new Date('2020-12-25T08:30:00');

  build() {
    Column() {
      Button('TimePickerDialog')
        .margin(20)
        .onClick(() => {
          this.getUIContext().showTimePickerDialog({
            maskRect: { x: 30, y: 60, width: '100%', height: '60%' },
            onAccept: (value: TimePickerResult) => {
              // Set selectTime to the time when the OK button is clicked. In this way, when the dialog box is displayed again, the selected time is the time when the operation was confirmed last time.
              if (value.hour != undefined && value.minute != undefined) {
                this.selectTime.setHours(value.hour, value.minute);
                console.info('TimePickerDialog:onAccept()' + JSON.stringify(value));
              }
            }
          });
        })
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/n66XUc17QbuNuLHxFl7hVQ/en-us_image_0000002828671345.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=96FB5C1DC124EDEC13F1185558FE7661D4210D386C2981DD5BF615B2DC7FC0C2)

#### Example 6: Setting the Background

This example describes how to customize the background effect by setting [backgroundColor](#timepickerdialogoptions) and [shadow](#timepickerdialogoptions).

```
// xxx.ets
@Entry
@Component
struct TimePickerDialogExample {
  private selectTime: Date = new Date('2020-12-25T08:30:00');

  build() {
    Column() {
      Button('TimePickerDialog')
        .margin(20)
        .onClick(() => {
          this.getUIContext().showTimePickerDialog({
            backgroundColor: 'rgb(204, 226, 251)',
            backgroundBlurStyle: BlurStyle.NONE,
            shadow: ShadowStyle.OUTER_FLOATING_SM,
            onAccept: (value: TimePickerResult) => {
              // Set selectTime to the time when the OK button is clicked. In this way, when the dialog box is displayed again, the selected time is the time when the operation was confirmed last time.
              if (value.hour != undefined && value.minute != undefined) {
                this.selectTime.setHours(value.hour, value.minute);
                console.info('TimePickerDialog:onAccept()' + JSON.stringify(value));
              }
            }
          });
        })
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/DhD5BLbVRoKvNIvyTjtC4Q/en-us_image_0000002800271456.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE49B572E6A42910CAC7B63717B731C37285AB307DAEFC560D4BDD79903F979B)

#### Example 7: Setting the Start Time

This example demonstrates how to set the start time for the time picker dialog box.

```
// xxx.ets
@Entry
@Component
struct TimePickerDialogExample {
  private selectTime: Date = new Date('2022-07-22T08:50:00');

  build() {
    Column() {
      Button('TimePickerDialog')
        .margin(20)
        .onClick(() => {
          this.getUIContext().showTimePickerDialog({
            useMilitaryTime: false,
            selected: this.selectTime,
            format: TimePickerFormat.HOUR_MINUTE_SECOND,
            start: new Date('2022-07-22T08:30:00'),
            onAccept: (value: TimePickerResult) => {
              // Set selectTime to the time when the OK button is clicked. In this way, when the dialog box is displayed again, the selected time is the time when the operation was confirmed last time.
              if (value.hour != undefined && value.minute != undefined) {
                this.selectTime.setHours(value.hour, value.minute);
                console.info('TimePickerDialog:onAccept()' + JSON.stringify(value));
              }
            }
          });
        })
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/UK032ccwQxGtwVb_BcxCcQ/en-us_image_0000002800111524.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=03F2147BEEFCED26FDA0DC783EB23ADEA0D7A5703F8C59EE3B1A239213CCCDA2)

#### Example 8: Setting the End Time

This example demonstrates how to set the end time for the time picker dialog box.

```
// xxx.ets
@Entry
@Component
struct TimePickerDialogExample {
  private selectTime: Date = new Date('2022-07-22T08:50:00');

  build() {
    Column() {
      Button('TimePickerDialog')
        .margin(20)
        .onClick(() => {
          this.getUIContext().showTimePickerDialog({
            useMilitaryTime: false,
            selected: this.selectTime,
            format: TimePickerFormat.HOUR_MINUTE_SECOND,
            end: new Date('2022-07-22T15:20:00'),
            onAccept: (value: TimePickerResult) => {
              // Set selectTime to the time when the OK button is clicked. In this way, when the dialog box is displayed again, the selected time is the time when the operation was confirmed last time.
              if (value.hour != undefined && value.minute != undefined) {
                this.selectTime.setHours(value.hour, value.minute);
                console.info('TimePickerDialog:onAccept()' + JSON.stringify(value));
              }
            }
          });
        })
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/jta_htSmTNqN171GGQhpeQ/en-us_image_0000002828551411.png?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=636642BE84A0191EAF72253ACC74D1CA210D3E7FE3F359C3F5006D5D1C98E55D)

#### Example 9: Enabling the AM/PM Indicator to Automatically Switch Based on the Hour Value in 12-hour Format

This example demonstrates how to enable the AM/PM indicator to automatically switch based on the hour value in 12-hour format using **enableCascade**.

```
// xxx.ets
@Entry
@Component
struct TimePickerDialogExample {
  private selectTime: Date = new Date('2022-07-22T08:00:00');

  build() {
    Column() {
      Button('TimePickerDialog')
        .margin(20)
        .onClick(() => {
          this.getUIContext().showTimePickerDialog({
            useMilitaryTime: false,
            selected: this.selectTime,
            enableCascade: true,
            onAccept: (value: TimePickerResult) => {
              // Set selectTime to the time when the OK button is clicked. In this way, when the dialog box is displayed again, the selected time is the time when the operation was confirmed last time.
              if (value.hour != undefined && value.minute != undefined) {
                this.selectTime.setHours(value.hour, value.minute);
                console.info('TimePickerDialog:onAccept()' + JSON.stringify(value));
              }
            }
          });
        })
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/aUx5Yw72Rg2u5PmkvkvwXg/en-us_image_0000002828671347.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130530Z&HW-CC-Expire=31536000000&HW-CC-Sign=92B4D224F51201E66CF5E82A1DB93C80311682C2730A609F8D61BA845B58879E)

#### Example 10: Customizing the Background Blur Effect

This example demonstrates how to customize the background blur effect by configuring [backgroundBlurStyleOptions](#timepickerdialogoptions). This functionality is supported since API version 19.

```
@Entry
@Component
struct TimePickerDialogExample {
  build() {
    Stack({ alignContent: Alignment.Top }) {
      // Replace $r('app.media.bg') with the image resource file you use.
      Image($r('app.media.bg'))
      Column() {
        Button('TimePickerDialog')
          .margin(20)
          .onClick(() => {
            this.getUIContext().showTimePickerDialog({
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

#### Example 11: Customizing the Background Effect

This example demonstrates how to customize the background effect by configuring [backgroundEffect](#timepickerdialogoptions). This functionality is supported since API version 19.

```
@Entry
@Component
struct TimePickerDialogExample {
  build() {
    Stack({ alignContent: Alignment.Top }) {
      // Replace $r('app.media.bg') with the image resource file you use.
      Image($r('app.media.bg'))
      Column() {
        Button('TimePickerDialog')
          .margin(20)
          .onClick(() => {
            this.getUIContext().showTimePickerDialog({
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

#### Example 12: Setting the System Material

In this example, the system material effect is implemented by configuring [systemMaterial](#timepickerdialogoptions).

The **systemMaterial** attribute is added to **TimePickerDialogOptions** since API version 26.0.0.

```
import { uiMaterial } from '@kit.ArkUI';

@Entry
@Component
struct DatePickerDialogExample {
  build() {
    Stack({ alignContent: Alignment.Top }) {
      Column() {
        Button('TimePickerDialog')
          .margin(20)
          .onClick(() => {
            this.getUIContext().showTimePickerDialog({
              systemMaterial: new uiMaterial.ImmersiveMaterial({ style: uiMaterial.ImmersiveStyle.ULTRA_THICK })
            });
          })
      }.width('100%')
    }
  }
}
```
