---
title: "Dialog Box (Dialog)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog
fileName: ohos-arkui-advanced-dialog
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Dialog Boxes"
updated: "2026-12-02 11:57:49"
---
# Dialog Box (Dialog)

A dialog is a modal window that temporarily displays information that requires user attention or actions that need to be performed, while preserving the current context. Users must complete the interaction before exiting this modal state.

- This component is supported since API version 10. Updates will be marked with a superscript to indicate their earliest API version.
- This component can be used only in the stage model.
- If the **Dialog** component has [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) and [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) configured, the compiler toolchain automatically generates an additional __Common__ node and mounts the universal attributes and universal events on this node rather than the **Dialog** component itself. As a result, the configured universal attributes and universal events may fail to take effect or behave as intended. For this reason, avoid using universal attributes and events with the **Dialog** component.

#### Modules to Import

```
import { TipsDialog, SelectDialog, ConfirmDialog, AlertDialog, LoadingDialog, CustomContentDialog } from '@kit.ArkUI';
```

#### Child Components

Not supported

#### TipsDialog

TipsDialog({controller: CustomDialogController, imageRes: ResourceStr | PixelMap, imageSize?: SizeOptions, title?: ResourceStr, content?: ResourceStr, checkTips?: ResourceStr, isChecked?: boolean, checkAction?: (isChecked: boolean) => void, onCheckedChange?: Callback<boolean>, primaryButton?: ButtonOptions, secondaryButton?: ButtonOptions, theme?: Theme | CustomTheme, themeColorMode?: ThemeColorMode})

Displays an image-attached confirmation dialog box.

**Decorator type**: @CustomDialog

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Decorator | Description |
| --- | --- | --- | --- | --- |
| controller | [CustomDialogController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-custom-dialog-box#customdialogcontroller) | Yes | - | Controller of the dialog box. **NOTE** If not decorated by @Require, this parameter is not subject to mandatory validation during construction. **Atomic service API**: This API can be used in atomic services since API version 11. |
| imageRes | [ResourceStr12+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) \| [PixelMap12+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | Yes | - | Image to be displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| imageSize | [SizeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#sizeoptions) | No | - | Image size. Default value: **64*64vp** **Atomic service API**: This API can be used in atomic services since API version 11. |
| title | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | - | Title of the dialog box. If this parameter is not set or is set to **undefined**, the title is not displayed. **NOTE** If the title exceeds two lines, it will be truncated with an ellipsis (...). **Atomic service API**: This API can be used in atomic services since API version 11. |
| content | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | - | Content of the dialog box. If this parameter is not set or is set to **undefined**, the content is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| checkTips | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | - | Content of the check box. If this parameter is not set or is set to **undefined**, the check box content is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| isChecked | boolean | No | @Prop | Whether to select the check box. The value **true** means to select the check box, and **false** means the opposite. Default value: **false**. **Atomic service API**: This API can be used in atomic services since API version 11. |
| checkAction12+ | (isChecked: boolean) => void | No | - | Event triggered when the selected status of the check box changes. **isChecked** indicates whether the check box is selected. The value **true** means the check box is selected, and **false** means the opposite. You are advised to use **onCheckedChange12+** instead. **Atomic service API**: This API can be used in atomic services since API version 12. |
| onCheckedChange12+ | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<boolean> | No | - | Callback invoked when the checked state of the checkbox changes. The callback parameter is of the boolean type. The value **true** indicates that the checkbox is checked, and **false** indicates that the checkbox is not checked. **Atomic service API**: This API can be used in atomic services since API version 12. |
| primaryButton | [ButtonOptions](#buttonoptions) | No | - | Left button of the dialog box. If this parameter is not set or is set to **undefined**, the left button is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| secondaryButton | [ButtonOptions](#buttonoptions) | No | - | Right button of the dialog box. If this parameter is not set or is set to **undefined**, the right button is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| theme12+ | [Theme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme#theme) \| [CustomTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme#customtheme) | No | - | Theme information, which can be a custom theme or a **Theme** instance obtained from **onWillApplyTheme**. **Atomic service API**: This API can be used in atomic services since API version 12. |
| themeColorMode12+ | [ThemeColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-foreground-blur-style#themecolormode) | No | - | Theme color mode of the dialog box. Default value: **ThemeColorMode.SYSTEM** **Atomic service API**: This API can be used in atomic services since API version 12. |

#### SelectDialog

SelectDialog({controller: CustomDialogController, title: ResourceStr, content?: ResourceStr, selectedIndex?: number, confirm?: ButtonOptions, radioContent: Array<SheetInfo>, theme?: Theme | CustomTheme, themeColorMode?: ThemeColorMode})

Displays a dialog box from which the user can select options presented in a list or grid.

**Decorator type**: @CustomDialog

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| controller | [CustomDialogController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-custom-dialog-box#customdialogcontroller) | Yes | Controller of the dialog box. **NOTE** If not decorated by @Require, this parameter is not subject to mandatory validation during construction. **Atomic service API**: This API can be used in atomic services since API version 11. |
| title | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | Yes | Title of the dialog box. **NOTE** If the title exceeds two lines, it will be truncated with an ellipsis (...). **Atomic service API**: This API can be used in atomic services since API version 11. |
| content | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Content of the dialog box. If this parameter is not set or is set to **undefined**, the content is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| selectedIndex | number | No | Index of the selected option in the dialog box. Value range: an integer no less than -1 The default value is **-1**, indicating that there is no selected option. Values less than -1 are treated as no selected option. **Atomic service API**: This API can be used in atomic services since API version 11. |
| confirm | [ButtonOptions](#buttonoptions) | No | Button at the bottom of the dialog box. **Atomic service API**: This API can be used in atomic services since API version 11. |
| radioContent | Array<[SheetInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-action-sheet#sheetinfo)> | Yes | List of subitems in the dialog box. You can set text and a select callback for each subitem. **Atomic service API**: This API can be used in atomic services since API version 11. |
| theme12+ | [Theme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme#theme) \| [CustomTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme#customtheme) | No | Theme information, which can be a custom theme or a **Theme** instance obtained from **onWillApplyTheme**. **Atomic service API**: This API can be used in atomic services since API version 12. |
| themeColorMode12+ | [ThemeColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-foreground-blur-style#themecolormode) | No | Theme color mode of the dialog box. Default value: **ThemeColorMode.SYSTEM** **Atomic service API**: This API can be used in atomic services since API version 12. |

#### ConfirmDialog

ConfirmDialog({controller: CustomDialogController, title: ResourceStr, content?: ResourceStr, checkTips?: ResourceStr, isChecked?: boolean, primaryButton?: ButtonOptions, secondaryButton?: ButtonOptions, theme?: Theme | CustomTheme, themeColorMode?: ThemeColorMode})

Displays an error dialog box that informs the user of an operational error (for example, a network error or low battery level) or an incorrect operation (for example, fingerprint enrollment).

**Decorator type**: @CustomDialog

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Decorator | Description |
| --- | --- | --- | --- | --- |
| controller | [CustomDialogController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-custom-dialog-box#customdialogcontroller) | Yes | - | Controller of the dialog box. **NOTE** If not decorated by @Require, this parameter is not subject to mandatory validation during construction. **Atomic service API**: This API can be used in atomic services since API version 11. |
| title | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | Yes | - | Title of the dialog box. **NOTE** If the title exceeds two lines, it will be truncated with an ellipsis (...). **Atomic service API**: This API can be used in atomic services since API version 11. |
| content | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | - | Content of the dialog box. If this parameter is not set or is set to **undefined**, the content is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| checkTips | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | - | Content of the check box. If this parameter is not set or is set to **undefined**, the check box content is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| isChecked | boolean | No | @Prop | Whether to select the check box. The value **true** means to select the check box, and **false** means the opposite. Default value: **false**. **Atomic service API**: This API can be used in atomic services since API version 11. |
| onCheckedChange12+ | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<boolean> | No | - | Callback invoked when the checked state of the checkbox changes. The callback parameter is of the boolean type. The value **true** indicates that the checkbox is checked, and **false** indicates that the checkbox is not checked. **Atomic service API**: This API can be used in atomic services since API version 12. |
| primaryButton | [ButtonOptions](#buttonoptions) | No | - | Left button of the dialog box. If this parameter is not set or is set to **undefined**, the left button is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| secondaryButton | [ButtonOptions](#buttonoptions) | No | - | Right button of the dialog box. If this parameter is not set or is set to **undefined**, the right button is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| theme12+ | [Theme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme#theme) \| [CustomTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme#customtheme) | No | - | Theme information, which can be a custom theme or a **Theme** instance obtained from **onWillApplyTheme**. **Atomic service API**: This API can be used in atomic services since API version 12. |
| themeColorMode12+ | [ThemeColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-foreground-blur-style#themecolormode) | No | - | Theme color mode of the dialog box. Default value: **ThemeColorMode.SYSTEM** **Atomic service API**: This API can be used in atomic services since API version 12. |

#### AlertDialog

AlertDialog({controller: CustomDialogController, primaryTitle?: ResourceStr, secondaryTitle?: ResourceStr, content: ResourceStr, primaryButton?: ButtonOptions, secondaryButton?: ButtonOptions, theme?: Theme | CustomTheme, themeColorMode?: ThemeColorMode})

Displays an alert dialog box to prompt the user to confirm an action that is irreversible and may cause serious consequences, such as deletion, reset, editing cancellation, and stop.

**Decorator type**: @CustomDialog

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| controller | [CustomDialogController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-custom-dialog-box#customdialogcontroller) | Yes | Controller of the dialog box. **NOTE** If not decorated by @Require, this parameter is not subject to mandatory validation during construction. **Atomic service API**: This API can be used in atomic services since API version 11. |
| primaryTitle12+ | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Level-1 title of the confirmation dialog box. If this parameter is not set or is set to undefined, the level-1 title of the confirmation dialog box is not displayed by default. **NOTE** If the title exceeds two lines, it will be truncated with an ellipsis (...). **Atomic service API**: This API can be used in atomic services since API version 12. |
| secondaryTitle12+ | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Level-2 title of the confirmation dialog box. If this parameter is not set or is set to **undefined**, the level-2 title is not displayed. **NOTE** If the title exceeds two lines, it will be truncated with an ellipsis (...). **Atomic service API**: This API can be used in atomic services since API version 12. |
| content | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | Yes | Content of the dialog box. If this parameter is not set or is set to **undefined**, the content is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| primaryButton | [ButtonOptions](#buttonoptions) | No | Left button of the dialog box. If this parameter is not set or is set to **undefined**, the left button is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| secondaryButton | [ButtonOptions](#buttonoptions) | No | Right button of the dialog box. If this parameter is not set or is set to **undefined**, the right button is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| theme12+ | [Theme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme#theme) \| [CustomTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme#customtheme) | No | Theme information, which can be a custom theme or a **Theme** instance obtained from **onWillApplyTheme**. **Atomic service API**: This API can be used in atomic services since API version 12. |
| themeColorMode12+ | [ThemeColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-foreground-blur-style#themecolormode) | No | Theme color mode of the dialog box. Default value: **ThemeColorMode.SYSTEM** **Atomic service API**: This API can be used in atomic services since API version 12. |

#### LoadingDialog

LoadingDialog({Controller: CustomDialogController, content?: ResourceStr, theme?: Theme | CustomTheme, themeColorMode?: ThemeColorMode})

Displays a loading dialog box to inform the user of the operation progress.

**Decorator type**: @CustomDialog

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| Controller | [CustomDialogController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-custom-dialog-box#customdialogcontroller) | Yes | Controller of the dialog box. **NOTE** If not decorated by @Require, this parameter is not subject to mandatory validation during construction. **Atomic service API**: This API can be used in atomic services since API version 11. |
| content | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Content of the dialog box. If this parameter is not set or is set to **undefined**, the content is not displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| theme12+ | [Theme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme#theme) \| [CustomTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme#customtheme) | No | Theme information, which can be a custom theme or a **Theme** instance obtained from **onWillApplyTheme**. **Atomic service API**: This API can be used in atomic services since API version 12. |
| themeColorMode12+ | [ThemeColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-foreground-blur-style#themecolormode) | No | Theme color mode of the dialog box. Default value: **ThemeColorMode.SYSTEM** **Atomic service API**: This API can be used in atomic services since API version 12. |

#### CustomContentDialog12+

CustomContentDialog({controller: CustomDialogController, contentBuilder: () => void, primaryTitle?: ResourceStr, secondaryTitle?: ResourceStr, contentAreaPadding?: Padding, buttons?: ButtonOptions[], theme?: Theme | CustomTheme, themeColorMode?: ThemeColorMode})

Displays a dialog box that contains custom content and operation area.

**Decorator type**: @CustomDialog

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Decorator | Description |
| --- | --- | --- | --- | --- |
| controller | [CustomDialogController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-custom-dialog-box#customdialogcontroller) | Yes | - | Controller of the dialog box. **NOTE** If not decorated by @Require, this parameter is not subject to mandatory validation during construction. |
| contentBuilder | () => void | Yes | @BuilderParam | Content of the dialog box. |
| primaryTitle | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | - | Primary title of the dialog box. If this parameter is not set or is set to **undefined**, the primary title is not displayed. **NOTE** If the title exceeds two lines, it will be truncated with an ellipsis (...). |
| secondaryTitle | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | - | Secondary title of the dialog box. If this parameter is not set or is set to **undefined**, the secondary title is not displayed. **NOTE** If the title exceeds two lines, it will be truncated with an ellipsis (...). |
| localizedContentAreaPadding | [LocalizedPadding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizedpadding12) | No | - | Padding of the content area of the dialog box. |
| contentAreaPadding | [Padding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#padding) | No | - | Padding of the content area of the dialog box. This attribute does not take effect when **localizedContentAreaPadding** is set. |
| buttons | [ButtonOptions](#buttonoptions)[] | No | - | Buttons in the operation area of the dialog box. A maximum of four buttons are allowed. |
| theme | [Theme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme#theme) \| [CustomTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-theme#customtheme) | No | - | Theme information, which can be a custom theme or a **Theme** instance obtained from **onWillApplyTheme**. |
| themeColorMode | [ThemeColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-foreground-blur-style#themecolormode) | No | - | Theme color mode of the dialog box. Default value: **ThemeColorMode.SYSTEM** |

When the height of the dialog box is insufficient, the area defined by **contentBuilder** will be compressed. Global scrolling will be enabled if the compressed area's height falls below 100 vp.

You must define scrolling of the content area in **CustomContentDialog**. In addition, the custom scrolling of the content area must be used in conjunction with the **nestedScroll** property, as in the **nestedScroll({ scrollForward: NestedScrollMode.PARALLEL, scrollBackward: NestedScrollMode.PARALLEL })** example.

#### PopoverDialog14+

PopoverDialog({visible: boolean, popover: PopoverOptions, targetBuilder: Callback<void>})

Displays a popover dialog box that is positioned relative to the target component. This dialog box can contain a variety of content types, including: TipsDialog, SelectDialog, ConfirmDialog, AlertDialog, LoadingDialog, and CustomContentDialog.

**Decorator**: @Component

**Atomic service API**: This API can be used in atomic services since API version 14.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Decorator | Description |
| --- | --- | --- | --- | --- |
| visible | boolean | Yes | @Link | Whether the popover dialog box is visible. The value **true** means that the popover dialog box is displayed, and **false** means the opposite. Default value: **false**. |
| popover | [PopoverOptions](#popoveroptions14) | Yes | @Prop @Require | Options of the popover dialog box. |
| targetBuilder | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> | Yes | @Require @BuilderParam | Target component relative to which the popover dialog box is positioned. |

#### ButtonOptions

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| value | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | No | Content of the button. **Atomic service API**: This API can be used in atomic services since API version 11. |
| action | () => void | No | Yes | Click event of the button. **Atomic service API**: This API can be used in atomic services since API version 11. |
| background | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Background color of the button. The setting follows **buttonStyle** by default. **Atomic service API**: This API can be used in atomic services since API version 11. |
| fontColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Font color of the button. The setting follows **buttonStyle** by default. **Atomic service API**: This API can be used in atomic services since API version 11. |
| buttonStyle12+ | [ButtonStyleMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttonstylemode11) | No | Yes | Style of the button. Default value: **ButtonStyleMode.NORMAL** for 2-in-1 devices and **ButtonStyleMode.TEXTUAL** for other devices **Atomic service API**: This API can be used in atomic services since API version 12. |
| role12+ | [ButtonRole](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttonrole12) | No | Yes | Role of the button. Default value: **ButtonRole.NORMAL** **Atomic service API**: This API can be used in atomic services since API version 12. |
| defaultFocus18+ | boolean | No | Yes | Whether the button is the default focus. **true**: The button is the default focus. **false**: The button is not the default focus. Default value: **false**. **Atomic service API**: This API can be used in atomic services since API version 18. |
| textAlign24+ | [TextAlign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#textalign) | No | Yes | Alignment method of the button text. Default value: **TextAlign.Start** **Atomic service API**: This API can be used in atomic services since API version 24. |

The priority of **buttonStyle** and **role** is higher than that of **fontColor** and **background**. If **buttonStyle** and **role** are at the default values, the settings of **fontColor** and **background** take effect.

If **defaultFocus** is set for multiple buttons, the default focus is the first button in the display order that has **defaultFocus** set to **true**.

#### PopoverOptions14+

Defines a set of options used to configure the popover dialog box, including its content and position.

Inherits [CustomPopupOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup#custompopupoptions8).

The default value of **radius** is **32vp**.

**Atomic service API**: This API can be used in atomic services since API version 14.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### Events

The [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) are not supported.

#### Example

#### Example 1: Dialog Box with an Image Above Text

This example implements a dialog box with an image above the text content, through the use of **imageRes**, **content**, and other properties.

```
import { TipsDialog } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  dialogControllerImage: CustomDialogController = new CustomDialogController({
    builder: TipsDialog({
      imageRes: $r('sys.media.ohos_ic_public_voice'),
      content: 'Delete this app?',
      primaryButton: {
        value: 'Cancel',
        action: () => {
          console.info('Callback when the first button is clicked')
        },
      },
      secondaryButton: {
        value: 'Delete',
        role: ButtonRole.ERROR,
        action: () => {
          console.info('Callback when the second button is clicked')
        }
      },
      onCheckedChange: () => {
        console.info('Callback when the checkbox is clicked')
      }
    }),
  })

  build() {
    Row() {
      Stack() {
        Column(){
          Button("Text Below Image")
            .width(96)
            .height(40)
            .onClick(() => {
              this.dialogControllerImage.open()
            })
        }.margin({bottom: 300})
      }.align(Alignment.Bottom)
      .width('100%').height('100%')
    }
    .backgroundImageSize({ width: '100%', height: '100%' })
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/6Nfrr3pvTfqdSffZZMPvdQ/en-us_image_0000002828671351.png?HW-CC-KV=V1&HW-CC-Date=20261205T130531Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D64F1AD909D03A0E856412235E64B9C13955358D8C59AB7BA48D98CC7F22892)

#### Example 2: List-only Dialog Box

This example presents a dialog box consisting solely of a list defined with **selectedIndex** and **radioContent**.

```
import { SelectDialog } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  // Set the index of the default selected option.
  radioIndex: number = 0;
  dialogControllerList: CustomDialogController = new CustomDialogController({
    builder: SelectDialog({
      title:'Title',
      selectedIndex: this.radioIndex,
      confirm: {
        value: 'Cancel',
        action: () => {},
      },
      radioContent: [
        {
          title: 'List item',
          action: () => {
            this.radioIndex = 0
          }
        },
        {
          title: 'List item',
          action: () => {
            this.radioIndex = 1
          }
        },
        {
          title: 'List item',
          action: () => {
            this.radioIndex = 2
          }
        },
      ]
    }),
  })

  build() {
    Row() {
      Stack() {
        Column() {
          Button("List Dialog Box")
            .width(96)
            .height(40)
            .onClick(() => {
              this.dialogControllerList.open()
            })
        }.margin({ bottom: 300 })
      }
      .align(Alignment.Bottom)
      .width('100%')
      .height('100%')
    }
    .backgroundImageSize({ width: '100%', height: '100%' })
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/HTxpE15FTmq6cbD3X9WmsQ/en-us_image_0000002800271462.png?HW-CC-KV=V1&HW-CC-Date=20261205T130531Z&HW-CC-Expire=31536000000&HW-CC-Sign=59AE27CDFBEB85355A9D454613066F2911AA71DCC55359D9DF2F59A18879B925)

#### Example 3: Dialog Box with Text and Check Boxes

This example illustrates a dialog box that combines text content with check boxes defined with **content** and **checkTips**.

```
import { ConfirmDialog } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  isChecked: boolean = false;
  dialogControllerCheckBox: CustomDialogController = new CustomDialogController({
    builder: ConfirmDialog({
      title:'Title',
      content: 'This is where the content of this dialog box is presented.',
      // Selected state of the check box
      isChecked: this.isChecked,
      // Content of the check box
      checkTips: 'Do not ask me again',
      primaryButton: {
        value: 'Deny',
        action: () => {},
      },
      secondaryButton: {
        value: 'Allow',
        action: () => {
          this.isChecked = false
          console.info('Callback when the second button is clicked')
        }
      },
      onCheckedChange: () => {
        console.info('Callback when the checkbox is clicked')
      },
    }),
    autoCancel: true,
    alignment: DialogAlignment.Bottom
  })

  build() {
    Row() {
      Stack() {
        Column(){
          Button("Text + Check Box Dialog Box")
            .width(96)
            .height(40)
            .onClick(() => {
              this.dialogControllerCheckBox.open()
            })
        }
        .margin({bottom: 300})
      }
      .align(Alignment.Bottom)
      .width('100%')
      .height('100%')
    }
    .backgroundImageSize({ width: '100%', height: '100%' })
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/NpcswneHQY2YGlOhejruTw/en-us_image_0000002800111530.png?HW-CC-KV=V1&HW-CC-Date=20261205T130531Z&HW-CC-Expire=31536000000&HW-CC-Sign=11FE817891004C1C7976CCF1E7C856F3E09878D73D7D446FFF4A5C9974D72F26)

#### Example 4: Text-only Dialog Box

This example demonstrates a simple text-only dialog box defined with **primaryTitle**, **secondaryTitle**, and **content**.

```
import { AlertDialog } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  dialogControllerConfirm: CustomDialogController = new CustomDialogController({
    builder: AlertDialog({
      primaryTitle: 'Primary title',
      secondaryTitle: 'Secondary title',
      content: 'This is where content is displayed.',
      primaryButton: {
        value: 'Cancel',
        action: () => {
        },
      },
      secondaryButton: {
        value: 'OK',
        role: ButtonRole.ERROR,
        action: () => {
          console.info('Callback when the second button is clicked')
        }
      },
    }),
  })

  build() {
    Row() {
      Stack() {
        Column() {
          Button("Text Dialog Box")
            .width(96)
            .height(40)
            .onClick(() => {
              this.dialogControllerConfirm.open()
            })
        }
        .margin({ bottom: 300 })
      }
      .align(Alignment.Bottom)
      .width('100%')
      .height('100%')
    }
    .backgroundImageSize({ width: '100%', height: '100%' })
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/rVJpVXC8TIa7Xk9jMwH3Cg/en-us_image_0000002828551419.png?HW-CC-KV=V1&HW-CC-Date=20261205T130531Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD2EA59A7D5F67A73527BB53B741B214BDED128FCC8C1180054F4E3BBC22756B)

#### Example 5: Loading Dialog Box

This example implements a loading dialog box that contains a progress indicator.

```
import { LoadingDialog } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  dialogControllerProgress: CustomDialogController = new CustomDialogController({
    builder: LoadingDialog({
      content: 'This is where content is displayed.',
    }),
  })

  build() {
    Row() {
      Stack() {
        Column() {
          Button("Loading Dialog Box")
            .width(96)
            .height(40)
            .onClick(() => {
              this.dialogControllerProgress.open()
            })
        }
        .margin({ bottom: 300 })
      }
      .align(Alignment.Bottom)
      .width('100%')
      .height('100%')
    }
    .backgroundImageSize({ width: '100%', height: '100%' })
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/Mxr5zTG1Q0mZmmcVvRUsXg/en-us_image_0000002828671353.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130531Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE42E3ABED9A663F04E7BCE2B3AABD4A54F9B9CBFA98BB9515E171AD24D47EFC)

#### Example 6: Dialog Box with a Custom Theme

This example presents a dialog box with a custom theme, through the use of **content**, **theme**, and other properties.

```
import { CustomColors, CustomTheme, LoadingDialog } from '@kit.ArkUI';

class CustomThemeImpl implements CustomTheme {
  colors?: CustomColors;

  constructor(colors: CustomColors) {
    this.colors = colors;
  }
}

// Custom text content and colors for the dialog box theme
class CustomThemeColors implements CustomColors {
  fontPrimary = '#ffd0a300';
  iconSecondary = '#ffd000cd';
}

@Entry
@Component
struct Index {
  @State customTheme: CustomTheme = new CustomThemeImpl(new CustomThemeColors());
  dialogController: CustomDialogController = new CustomDialogController({
    builder: LoadingDialog({
      content: 'text',
      theme: this.customTheme,
    })
  });

  build() {
    Row() {
      Stack() {
        Column() {
          Button('dialog')
            .width(96)
            .height(40)
            .onClick(() => {
              this.dialogController.open();
            })
        }
        .margin({ bottom: 300 })
      }
      .align(Alignment.Bottom)
      .width('100%')
      .height('100%')
    }
    .backgroundImageSize({ width: '100%', height: '100%' })
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/hKSjiMCITBCAQTcpHTHItw/en-us_image_0000002800271464.png?HW-CC-KV=V1&HW-CC-Date=20261205T130531Z&HW-CC-Expire=31536000000&HW-CC-Sign=4AEA4BB641665C342F95202C0432A04D4F66333F22EFC8A509B6D5A373A27F5D)

#### Example 7: Dialog Box in Custom Color Mode

This example presents a dialog box in the specified light or dark mode, through the use of **content**, **themeColorMode**, and other properties.

```
import { LoadingDialog } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  dialogController: CustomDialogController = new CustomDialogController({
    builder: LoadingDialog({
      content: 'Text',
      themeColorMode: ThemeColorMode.DARK, // Set the color mode to dark mode.
    })
  });

  build() {
    Row() {
      Stack() {
        Column() {
          Button('Dialog')
            .width(96)
            .height(40)
            .onClick(() => {
              this.dialogController.open();
            })
        }
        .margin({ bottom: 300 })
      }
      .align(Alignment.Bottom)
      .width('100%')
      .height('100%')
    }
    .backgroundImageSize({ width: '100%', height: '100%' })
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/600SKpouSeGCxQNPr0y2IA/en-us_image_0000002800111532.png?HW-CC-KV=V1&HW-CC-Date=20261205T130531Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D96261D8659EF08C676B9E04EBB4754E2715F8C90ACF0B1ECED2319176DFCA3)

#### Example 8: Dialog Box with Custom Content

This example implements a dialog box with custom content defined with **contentBuilder** and **buttons**.

```
import { CustomContentDialog } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  dialogController: CustomDialogController = new CustomDialogController({
    builder: CustomContentDialog({
      primaryTitle: 'Primary title',
      secondaryTitle: 'Secondary title',
      contentBuilder: () => {
        this.buildContent();
      },
      buttons: [
        {
          value: 'Button 1',
          buttonStyle: ButtonStyleMode.TEXTUAL,
          action: () => {
            console.info('Callback when the button is clicked')
          }
        },
        {
          value: 'Button 2',
          buttonStyle: ButtonStyleMode.TEXTUAL,
          role: ButtonRole.ERROR
        }
      ],
    }),
  });

  build() {
    Column() {
      Button("Dialog Box with Custom Content")
        .onClick(() => {
          this.dialogController.open()
        })
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center)
  }
  
  // Custom content area of the dialog box
  @Builder
  buildContent(): void {
    Column() {
      Text('Content area')
    }
    .width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/hMFVgR6cQM-WHIM0k9D39Q/en-us_image_0000002828551421.png?HW-CC-KV=V1&HW-CC-Date=20261205T130531Z&HW-CC-Expire=31536000000&HW-CC-Sign=31FAB818D7DFF541036C2F2E4C7C5C42B0F452FFAA39F300B58E2CBD5F016075)

#### Example 9: Popover Dialog Box

This example demonstrates a popover dialog box for alert purposes, through the use of **visible**, **popover**, **targetBuilder**, and other properties. This functionality is supported since API version 14.

```
import { AlertDialog, PopoverDialog, PopoverOptions } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  @State isShow: boolean = false;
  @State popoverOptions: PopoverOptions = {
    builder: () => {
      this.dialogBuilder();
    },
    width: 320,
  }
  
  // Popover dialog box
  @Builder dialogBuilder() {
    AlertDialog({
      content: 'Popover dialog box',
      primaryButton: {
        value: 'Cancel',
        action: () => {
          this.isShow = false;
        },
      },
      secondaryButton: {
        value: 'OK',
        action: () => {
          this.isShow = false;
        },
      },
    });
  }
  
  // Builder for the button that triggers the popover dialog box
  @Builder buttonBuilder() {
    Button('Target Component')
    .onClick(() => {
      this.isShow = true;
    });
  }

  build() {
    Column() {
      PopoverDialog({
        visible: this.isShow,
        popover: this.popoverOptions,
        targetBuilder: () => {
          this.buttonBuilder();
        },
      })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/2HE---4bTz22Z810FyKdzg/en-us_image_0000002828671355.png?HW-CC-KV=V1&HW-CC-Date=20261205T130531Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6280F96F5563EBB74C598BE9F6FAD6C6CE35B4BBCF9D0FEEDAFA09F078836FB)

#### Example 10: Setting the Default Focus Button for a Dialog Box

This example demonstrates how to set the button that receives focus by default in a dialog box using **AlertDialog**, including the **defaultFocus** property. This functionality is supported since API version 18.

```
import { AlertDialog } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  dialogController: CustomDialogController = new CustomDialogController({
    builder: AlertDialog({
      primaryTitle: 'AlertDialog',
      secondaryTitle: 'Subtitle',
      content: 'The second button gains focus by default.',
      primaryButton: {
        value: 'DEFAULT',
        action: () => {}
      },
      secondaryButton: {
        value: 'TRUE',
        defaultFocus: true, // Set the button as the default focus button.
        action: () => {}
      },
    })
  });

  build() {
    Row() {
      Stack() {
        Column() {
          Button("AlertDialog")
            .width(96)
            .height(40)
            .onClick(() => {
              this.dialogController.open()
            })
        }
        .margin({ bottom: 300 })
      }
      .align(Alignment.Bottom)
      .width('100%')
      .height('100%')
    }
    .backgroundImageSize({ width: '100%', height: '100%' })
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/RRoTNiooQOiJSct-iyvLQQ/en-us_image_0000002800271466.png?HW-CC-KV=V1&HW-CC-Date=20261205T130531Z&HW-CC-Expire=31536000000&HW-CC-Sign=270309413C6179F3358256BD4CDEB19662D6FA5F4F3A70C3E0653D576050C0FE)
