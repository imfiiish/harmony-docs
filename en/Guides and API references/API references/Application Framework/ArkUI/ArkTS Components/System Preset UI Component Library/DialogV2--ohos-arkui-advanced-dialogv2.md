---
title: "DialogV2"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialogv2
fileName: ohos-arkui-advanced-dialogv2
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > System Preset UI Component Library"
updated: "2026-12-02 11:58:03"
---
# DialogV2

The dialog box is a modal window that commands attention while retaining the current context. It is frequently used to draw the user's attention to vital information or prompt the user to complete a specific task. As all modal windows, this component requires the user to interact before exiting.

This component is implemented based on [state management V2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview#state-management-v2). Compared with [state management V1](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview#state-management-v1), V2 offers a higher level of observation and management over data objects beyond the component level. You can now more easily manage dialog box data and states with greater flexibility, leading to faster UI updates.

- This component is supported since API version 18. Updates will be marked with a superscript to indicate their earliest API version.
- This component can be used only in the stage model.
- If the **DialogV2** component has [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) and [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) configured, the compiler toolchain automatically generates an additional __Common__ node and mounts the universal attributes and universal events on this node rather than the **DialogV2** component itself. As a result, the configured universal attributes and universal events may fail to take effect or behave as intended. For this reason, avoid using universal attributes and events with the **DialogV2** component.

#### Modules to Import

```
import { TipsDialogV2, SelectDialogV2, ConfirmDialogV2, AlertDialogV2, LoadingDialogV2, CustomContentDialogV2, PopoverDialogV2 } from '@kit.ArkUI';
```

#### Child Components

Not supported

#### TipsDialogV2

TipsDialogV2({imageRes: ResourceStr | PixelMap, imageSize?: SizeOptions, imageBorderColor: ColorMetrics, imageBorderWidth: LengthMetrics, title?: ResourceStr, content?: ResourceStr, checkTips?: ResourceStr, checked?: boolean, onCheckedChange?: AdvancedDialogV2OnCheckedChange, primaryButton?: AdvancedDialogV2Button, secondaryButton?: AdvancedDialogV2Button})

Displays an image-attached confirmation dialog box.

**Decorator**: @ComponentV2

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Decorator | Description |
| --- | --- | --- | --- | --- |
| imageRes | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) \| [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | Yes | @Param @Require | Image to be displayed. |
| imageSize | [SizeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#sizeoptions) | No | @Param | Size of the image. Default value: **64*64vp**. |
| imageBorderColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | @Param | Stroke color of the image. Default value: **Color.Black**. |
| imageBorderWidth | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | @Param | Stroke width of the image. By default, there is no stroke effect. |
| title | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | @Param | Title of the dialog box. It is not displayed by default. **NOTE** If the title exceeds two lines, it will be truncated with an ellipsis (...). |
| content | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | @Param | Content of the dialog box. It is not displayed by default. |
| checkTips | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | @Param | Content of the check box. It is not displayed by default. |
| checked | boolean | No | @Param | Whether to select the check box. **true**: The check box is selected. **false**: The check box is not selected. Default value: **false**. |
| onCheckedChange | [AdvancedDialogV2OnCheckedChange](#advanceddialogv2oncheckedchange) | No | @Param | Event triggered when the selected status of the check box changes. By default, there is no event. |
| primaryButton | [AdvancedDialogV2Button](#advanceddialogv2button) | No | @Param | Left button of the dialog box. It is not displayed by default. |
| secondaryButton | [AdvancedDialogV2Button](#advanceddialogv2button) | No | @Param | Right button of the dialog box. It is not displayed by default. |

#### AdvancedDialogV2OnCheckedChange

type AdvancedDialogV2OnCheckedChange = (checked: boolean) => void

Defines the event triggered when the selected status of the check box changes.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| checked | boolean | Yes | Whether to select the check box. Whether to select the check box. **true**: The check box is selected. **false**: The check box is not selected. |

#### SelectDialogV2

SelectDialogV2({title: ResourceStr, content?: ResourceStr, selectedIndex?: number, confirm?: AdvancedDialogV2Button, radioContent: SheetInfo[]})

Displays a dialog box from which the user can select items presented in a list or grid.

**Decorator**: @ComponentV2

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Decorator | Description |
| --- | --- | --- | --- | --- |
| title | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | Yes | @Param @Require | Title of the dialog box. **NOTE** If the title exceeds two lines, it will be truncated with an ellipsis (...). |
| content | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | @Param | Content of the dialog box. It is not displayed by default. |
| selectedIndex | number | No | @Param | Index of the selected item in the dialog box. The default value is **-1**, indicating that there is no selected option. Values beyond the valid range are treated as no selected option. Value range: less than the length of the list of items displayed in the dialog box. |
| confirm | [AdvancedDialogV2Button](#advanceddialogv2button) | No | @Param | Button at the bottom of the dialog box. It is not displayed by default. |
| radioContent | [SheetInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-action-sheet#sheetinfo)[] | Yes | @Param @Require | List of items displayed in the dialog box. You can set text and a selection callback for each item. |

#### ConfirmDialogV2

ConfirmDialogV2({title: ResourceStr, content?: ResourceStr, checkTips?: ResourceStr, checked?: boolean, onCheckedChange: AdvancedDialogV2OnCheckedChange, primaryButton?: AdvancedDialogV2Button, secondaryButton?: AdvancedDialogV2Button})

Displays an error dialog box that informs the user of an operational error (for example, a network error or low battery level) or an incorrect operation (for example, fingerprint enrollment).

**Decorator**: @ComponentV2

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Decorator | Description |
| --- | --- | --- | --- | --- |
| title | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | Yes | @Param @Require | Title of the dialog box. **NOTE** If the title exceeds two lines, it will be truncated with an ellipsis (...). |
| content | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | @Param | Content of the dialog box. It is not displayed by default. |
| checkTips | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | @Param | Content of the check box. It is not displayed by default. |
| checked | boolean | No | @Param | Whether to select the check box. The value **true** means to select the check box, and **false** means the opposite. Default value: **false**. |
| onCheckedChange | [AdvancedDialogV2OnCheckedChange](#advanceddialogv2oncheckedchange) | No | @Param | Event triggered when the selected status of the check box changes. By default, there is no event. |
| primaryButton | [AdvancedDialogV2Button](#advanceddialogv2button) | No | @Param | Left button of the dialog box. It is not displayed by default. |
| secondaryButton | [AdvancedDialogV2Button](#advanceddialogv2button) | No | @Param | Right button of the dialog box. It is not displayed by default. |

#### AlertDialogV2

AlertDialogV2({primaryTitle?: ResourceStr, secondaryTitle?: ResourceStr, content: ResourceStr, primaryButton?: AdvancedDialogV2Button, secondaryButton?: AdvancedDialogV2Button})

Displays an alert dialog box to prompt the user to confirm an action that is irreversible and may cause serious consequences, such as deletion, reset, editing cancellation, and stop.

**Decorator**: @ComponentV2

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Decorator | Description |
| --- | --- | --- | --- | --- |
| primaryTitle | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | @Param | Primary title of the dialog box. It is not displayed by default. **NOTE** If the title exceeds two lines, it will be truncated with an ellipsis (...). |
| secondaryTitle | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | @Param | Secondary title of the dialog box. It is not displayed by default. **NOTE** If the title exceeds two lines, it will be truncated with an ellipsis (...). |
| content | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | Yes | @Param @Require | Content of the dialog box. |
| primaryButton | [AdvancedDialogV2Button](#advanceddialogv2button) | No | @Param | Left button of the dialog box. It is not displayed by default. |
| secondaryButton | [AdvancedDialogV2Button](#advanceddialogv2button) | No | @Param | Right button of the dialog box. It is not displayed by default. |

#### LoadingDialogV2

LoadingDialogV2({content?: ResourceStr})

Displays a loading dialog box to inform the user of the operation progress.

**Decorator**: @ComponentV2

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Decorator | Description |
| --- | --- | --- | --- | --- |
| content | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | @Param | Content of the dialog box. It is empty by default. **NOTE** If the title exceeds 10 lines, it will be truncated with an ellipsis (...). |

#### CustomContentDialogV2

CustomContentDialogV2({contentBuilder: () => void, primaryTitle?: ResourceStr, secondaryTitle?: ResourceStr, contentAreaPadding?: LocalizedPadding, buttons?: AdvancedDialogV2Button[]})

Displays a dialog box that contains custom content and operation area.

**Decorator**: @ComponentV2

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Decorator | Description |
| --- | --- | --- | --- | --- |
| contentBuilder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | Yes | @BuilderParam | Content of the dialog box. |
| primaryTitle | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | @Param | Primary title of the dialog box. It is not displayed by default. **NOTE** If the title exceeds two lines, it will be truncated with an ellipsis (...). |
| secondaryTitle | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | @Param | Secondary title of the dialog box. It is not displayed by default. **NOTE** If the title exceeds two lines, it will be truncated with an ellipsis (...). |
| contentAreaPadding | [LocalizedPadding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizedpadding12) | No | @Param | Padding of the content area of the dialog box. It is not displayed by default. |
| buttons | [AdvancedDialogV2Button](#advanceddialogv2button)[] | No | @Param | Buttons in the operation area of the dialog box. A maximum of four buttons are allowed. It is not displayed by default. |

#### PopoverDialogV2OnVisibleChange

type PopoverDialogV2OnVisibleChange = (visible: boolean) => void

Defines the event triggered when the visibility of the popover dialog box changes.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| visible | boolean | Yes | Whether the popover dialog box is visible. **true**: The popover dialog box is displayed. **false**: The popover dialog box is hidden. |

#### PopoverDialogV2

PopoverDialogV2({visible: boolean, $visible: PopoverDialogV2OnVisibleChange, popover: PopoverDialogV2Options, targetBuilder: CustomBuilder})

Displays a popover dialog box that is positioned relative to the target component. This dialog box can contain a variety of content types, including: TipsDialogV2, SelectDialogV2, ConfirmDialogV2, AlertDialogV2, LoadingDialogV2, and CustomContentDialogV2.

**Decorator**: @ComponentV2

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Mandatory | Decorator | Description |
| --- | --- | --- | --- | --- |
| visible | boolean | Yes | @Param @Require | Whether the popover dialog box is visible. **true**: The popover dialog box is displayed. **false**: The popover dialog box is hidden. |
| $visible | [PopoverDialogV2OnVisibleChange](#popoverdialogv2onvisiblechange) | No | @Event | Callback invoked when the visibility of the dialog box changes. Use the **!!** syntax for two-way binding with **visible**. By default, there is no event. |
| popover | [PopoverDialogV2Options](#popoverdialogv2options) | Yes | @Param @Require | Options of the popover dialog box. |
| targetBuilder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | Yes | @BuilderParam | Target component relative to which the popover dialog box is positioned. |

#### PopoverDialogV2Options

Defines a set of options used to configure the popover dialog box, including its content and position.

Inherits [CustomPopupOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup#custompopupoptions8).

The default value of **radius** is **32vp**.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### AdvancedDialogV2ButtonAction

type AdvancedDialogV2ButtonAction = () => void

Defines the click event type for buttons in the dialog box action area.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### AdvancedDialogV2Button

Defines the button used in a dialog box to perform actions.

**Decorator**: @ObservedV2

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| content | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | No | Content of the button. Decorator: @Trace **Atomic service API**: This API can be used in atomic services since API version 18. |
| action | [AdvancedDialogV2ButtonAction](#advanceddialogv2buttonaction) | No | Yes | Action triggered when the button is clicked. By default, there is no action. Decorator: @Trace **Atomic service API**: This API can be used in atomic services since API version 18. |
| background | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Background of the button. The setting follows **buttonStyle** by default. Decorator: @Trace **Atomic service API**: This API can be used in atomic services since API version 18. |
| fontColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Font color of the button. The setting follows **buttonStyle** by default. Decorator: @Trace **Atomic service API**: This API can be used in atomic services since API version 18. |
| buttonStyle | [ButtonStyleMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttonstylemode11) | No | Yes | Style of the button. Default value: **ButtonStyleMode.NORMAL** for 2-in-1 devices and **ButtonStyleMode.TEXTUAL** for other devices Decorator: @Trace **Atomic service API**: This API can be used in atomic services since API version 18. |
| role | [ButtonRole](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttonrole12) | No | Yes | Role of the button. Default value: **ButtonRole.NORMAL** Decorator: @Trace **Atomic service API**: This API can be used in atomic services since API version 18. |
| defaultFocus | boolean | No | Yes | Whether the button is the default focus. **true**: The button is the default focus. **false**: The button is not the default focus. Default value: **false**. Decorator: @Trace **Atomic service API**: This API can be used in atomic services since API version 18. |
| enabled | boolean | No | Yes | Whether the button is enabled. **true**: The button is enabled. **false**: The button is disabled. Default value: **true**. Decorator: @Trace **Atomic service API**: This API can be used in atomic services since API version 18. |
| textAlign24+ | [TextAlign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#textalign) | No | Yes | Alignment method of the button text. Default value: **TextAlign.Start** Decorator: @Trace **Atomic service API**: This API can be used in atomic services since API version 24. |

The priority of **buttonStyle** and **role** is higher than that of **fontColor** and **background**. If **buttonStyle** and **role** are at the default values, the settings of **fontColor** and **background** take effect.

If **defaultFocus** is set for multiple buttons, the default focus is the first button in the display order that has **defaultFocus** set.

#### constructor

constructor(options: AdvancedDialogV2ButtonOptions)

A constructor used to create an **AdvancedDialogV2Button** instance.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [AdvancedDialogV2ButtonOptions](#advanceddialogv2buttonoptions) | Yes | Configuration options of the button. |

#### AdvancedDialogV2ButtonOptions

Provides options used to initialize an **AdvancedDialogV2Button** object.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| content | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | No | Content of the button. **Atomic service API**: This API can be used in atomic services since API version 18. |
| action | [AdvancedDialogV2ButtonAction](#advanceddialogv2buttonaction) | No | Yes | Action triggered when the button is clicked. By default, there is no event. **Atomic service API**: This API can be used in atomic services since API version 18. |
| background | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Background of the button. The setting follows **buttonStyle** by default. **Atomic service API**: This API can be used in atomic services since API version 18. |
| fontColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Font color of the button. The setting follows **buttonStyle** by default. **Atomic service API**: This API can be used in atomic services since API version 18. |
| buttonStyle | [ButtonStyleMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttonstylemode11) | No | Yes | Style of the button. Default value: **ButtonStyleMode.NORMAL** for 2-in-1 devices and **ButtonStyleMode.TEXTUAL** for other devices **Atomic service API**: This API can be used in atomic services since API version 18. |
| role | [ButtonRole](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttonrole12) | No | Yes | Role of the button. Default value: **ButtonRole.NORMAL** **Atomic service API**: This API can be used in atomic services since API version 18. |
| defaultFocus | boolean | No | Yes | Whether the button is the default focus. **true**: The button is the default focus. **false**: The button is not the default focus. Default value: **false**. **Atomic service API**: This API can be used in atomic services since API version 18. |
| enabled | boolean | No | Yes | Whether the button is enabled. **true**: The button is enabled. **false**: The button is disabled. Default value: **true**. **Atomic service API**: This API can be used in atomic services since API version 18. |
| textAlign24+ | [TextAlign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#textalign) | No | Yes | Alignment method of the button text. Default value: **TextAlign.Start** **Atomic service API**: This API can be used in atomic services since API version 24. |

#### Example

#### Example 1: Dialog Box with an Image Above Text

This example implements a dialog box with an image above the text content, through the use of **imageRes**, **content**, and other properties.

```
import { TipsDialogV2, AdvancedDialogV2Button, UIContext  } from '@kit.ArkUI';

@Entry
@ComponentV2
struct Index {
  @Local checked: boolean = false;

  @Builder
  dialogBuilder(): void {
    TipsDialogV2({
      imageRes: $r('sys.media.ohos_ic_public_voice'),
      content: 'Delete this app?',
      title: 'TipsDialogV2',
      checkTips: 'Do not show again',
      checked: this.checked,
      primaryButton: new AdvancedDialogV2Button({
        content: 'Cancel',
        action: () => {
          console.info('Callback when the first button is clicked');
        },
      }),
      secondaryButton: new AdvancedDialogV2Button({
        content: 'Delete',
        role: ButtonRole.ERROR,
        action: () => {
          console.info('Callback when the second button is clicked');
        }
      }),
      onCheckedChange: (checked: boolean) => {
        console.info('Callback when the checkbox is clicked');
        this.checked = checked;
      }
    })
  }

  build() {
    Row() {
      Stack() {
        Column() {
          Button("TipsDialogV2")
            .width(96)
            .height(40)
            .onClick(() => {
              let uiContext: UIContext = this.getUIContext();
              uiContext.getPromptAction().openCustomDialog({
                builder: () => {
                  this.dialogBuilder();
                },
              });
            })
        }.margin({ bottom: 300 })
      }.align(Alignment.Bottom)
      .width('100%').height('100%')
    }
    .backgroundImageSize({ width: '100%', height: '100%' })
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/2Ef9w9RsQBKYUZn_ZNV6dw/en-us_image_0000002828671385.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=273E8004472CF8A95A4B841DC665E2DB68EF0BAC4D756C2F4595EDD0291E1509)

#### Example 2: List-only Dialog Box

This example presents a dialog box consisting solely of a list defined with **selectedIndex** and **radioContent**.

```
import { SelectDialogV2, AdvancedDialogV2Button ,UIContext  } from '@kit.ArkUI';

@Entry
@ComponentV2
struct Index {
  @Local radioIndex: number = 0;
  @Builder
  dialogBuilder(): void {
    SelectDialogV2({
      title:'Title',
      selectedIndex: this.radioIndex,
      confirm: new AdvancedDialogV2Button({
        content: 'Cancel',
        action: () => {},
      }),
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
    })
  }
  build() {
    Row() {
      Stack() {
        Column() {
          Button("List Dialog Box")
            .width(96)
            .height(40)
            .onClick(() => {
              let uiContext: UIContext = this.getUIContext();
              uiContext.getPromptAction().openCustomDialog({
                builder: () => {
                  this.dialogBuilder();
                }
              })
            })
        }.margin({ bottom: 300 })
      }.align(Alignment.Bottom)
      .width('100%').height('100%')
    }
    .backgroundImageSize({ width: '100%', height: '100%' })
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/8jM_iVsaQa6tF3gtVXnkNw/en-us_image_0000002800271462.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=83A9EA6498B8B0875646C7ABC91CB8069EB5B06857D18BAD38FE86B6ECE79782)

#### Example 3: Dialog Box with Text and Check Boxes

This example illustrates a dialog box that combines text content with check boxes defined with **content** and **checkTips**.

```
import { ConfirmDialogV2, AdvancedDialogV2Button, UIContext  } from '@kit.ArkUI';

@Entry
@ComponentV2
struct Index {
  @Local checked: boolean = false;

  @Builder
  dialogBuilder(): void {
    ConfirmDialogV2({
      title:'Title',
      content: 'This is where the content of this dialog box is presented.',
      checked: this.checked,
      checkTips: 'Do not ask me again',
      primaryButton: new AdvancedDialogV2Button({
        content: 'Deny',
        action: () => {
          console.info('Callback when the primary button is clicked');
        },
      }),
      secondaryButton: new AdvancedDialogV2Button({
        content: 'Allow',
        action: () => {
          this.checked = false
          console.info('Callback when the second button is clicked');
        }
      }),
      onCheckedChange: (checked: boolean) => {
        console.info('Callback when the checkbox is clicked');
        this.checked = checked;
      },
    })
  }

  build() {
    Row() {
      Stack() {
        Column() {
          Button("Open ConfirmDialogV2")
            .width(96)
            .height(40)
            .onClick(() => {
              let uiContext: UIContext = this.getUIContext();
              uiContext.getPromptAction().openCustomDialog({
                builder: () => {
                  this.dialogBuilder();
                },
                alignment: DialogAlignment.Bottom
              });
            })
        }.margin({ bottom: 300 })
      }.align(Alignment.Bottom)
      .width('100%').height('100%')
    }
    .backgroundImageSize({ width: '100%', height: '100%' })
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/AX7S7SgyTZmu-1oGyaptww/en-us_image_0000002800111530.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=F91FA1E7883DBBCFC81F58B2D064F783E0C3FB2D56C11AE9FC078541978DD738)

#### Example 4: Text-only Dialog Box

This example demonstrates a simple text-only dialog box defined with **primaryTitle**, **secondaryTitle**, and **content**.

```
import { AlertDialogV2, AdvancedDialogV2Button, UIContext  } from '@kit.ArkUI';

@Entry
@ComponentV2
struct Index {
  @Builder
  dialogBuilder(): void {
    AlertDialogV2({
      primaryTitle: 'Primary title',
      secondaryTitle: 'Secondary title',
      content: 'This is where content is displayed.',
      primaryButton: new AdvancedDialogV2Button({
        content: 'Cancel',
        action: () => {
          console.info('Callback when the primary button is clicked');
        },
      }),
      secondaryButton: new AdvancedDialogV2Button({
        content: 'OK',
        role: ButtonRole.ERROR,
        action: () => {
          console.info('Callback when the second button is clicked');
        }
      }),
    })
  }

  build() {
    Row() {
      Stack() {
        Column() {
          Button("Open AlertDialogV2")
            .width(96)
            .height(40)
            .onClick(() => {
              let uiContext: UIContext = this.getUIContext();
              uiContext.getPromptAction().openCustomDialog({
                builder: () => {
                  this.dialogBuilder();
                }
              });
            })
        }.margin({ bottom: 300 })
      }.align(Alignment.Bottom)
      .width('100%').height('100%')
    }
    .backgroundImageSize({ width: '100%', height: '100%' })
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/xm-1xs0cQuqSKWG6HxarXg/en-us_image_0000002828551419.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=C183EB5B2E725DB9F5C2CD2AE250C5B872112A0919B4FC7618AACFAD9C15A04D)

#### Example 5: Loading Dialog Box

This example implements a loading dialog box that contains a progress indicator.

```
import { LoadingDialogV2, UIContext  } from '@kit.ArkUI';

@Entry
@ComponentV2
struct Index {
  @Builder
  dialogBuilder(): void {
    LoadingDialogV2({
      content: 'This is where content is displayed.',
    })
  }

  build() {
    Row() {
      Stack() {
        Column() {
          Button("Open LoadingDialogV2")
            .width(96)
            .height(40)
            .onClick(() => {
              let uiContext: UIContext = this.getUIContext();
              uiContext.getPromptAction().openCustomDialog({
                builder: () => {
                  this.dialogBuilder();
                }
              });
            })
        }.margin({ bottom: 300 })
      }.align(Alignment.Bottom)
      .width('100%').height('100%')
    }
    .backgroundImageSize({ width: '100%', height: '100%' })
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/Th8U2OCYSUeZiDDtgfARFg/en-us_image_0000002828671353.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=E02AF7916AA96415B6E47CCB1C98EA67336513372821AA860C5DDF45818FFF69)

#### Example 6: Dialog Box with a Custom Theme

This example presents a dialog box with a custom theme, through the use of **content**, **theme**, and other properties.

```
import { CustomColors, CustomTheme, LoadingDialogV2, UIContext  } from '@kit.ArkUI';

class CustomThemeImpl implements CustomTheme {
  colors?: CustomColors;

  constructor(colors: CustomColors) {
    this.colors = colors;
  }
}

class CustomThemeColors implements CustomColors {
  fontPrimary = '#ffd0a300';
  iconSecondary = '#ffd000cd';
}

@Entry
@ComponentV2
struct Index {
  @Builder
  dialogBuilder(): void {
    WithTheme({ theme: new CustomThemeImpl(new CustomThemeColors()) }) {
      LoadingDialogV2({
        content: 'This is where content is displayed.',
      })
    }
  }

  build() {
    Row() {
      Stack() {
        Column() {
          Button("Open LoadingDialogV2")
            .width(96)
            .height(40)
            .onClick(() => {
              let uiContext: UIContext = this.getUIContext();
              uiContext.getPromptAction().openCustomDialog({
                builder: () => {
                  this.dialogBuilder();
                }
              });
            })
        }.margin({ bottom: 300 })
      }.align(Alignment.Bottom)
      .width('100%').height('100%')
    }
    .backgroundImageSize({ width: '100%', height: '100%' })
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/LiVbN9-7QYub90FTjrOl4A/en-us_image_0000002800271496.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BAFFDE4315345BC2BE3EA3A2FEBEBC7D46295EC7747E2C1B918BA7EEC7B2AA8)

#### Example 7: Dialog Box with Custom Content

This example implements a dialog box with custom content defined with **contentBuilder** and **buttons**.

```
import { CustomContentDialogV2, AdvancedDialogV2Button, UIContext  } from '@kit.ArkUI';

@Entry
@ComponentV2
struct Index {
  @Builder
  dialogBuilder(): void {
    CustomContentDialogV2({
      primaryTitle: 'Primary title',
      secondaryTitle: 'Secondary title',
      contentBuilder: () => {
        this.buildContent();
      },
      buttons: [
        new AdvancedDialogV2Button({
          content: 'Button 1', buttonStyle: ButtonStyleMode.TEXTUAL,
          action: () => {
            console.info('Callback when the button is clicked');
          }
        }),
        new AdvancedDialogV2Button({
          content: 'Button 2', buttonStyle: ButtonStyleMode.TEXTUAL, role: ButtonRole.ERROR,
        })
      ],
    })
  }

  build() {
    Column() {
      Button("Open CustomContentDialogV2")
        .onClick(() => {
            let uiContext: UIContext = this.getUIContext();
            uiContext.getPromptAction().openCustomDialog({
            builder: () => {
              this.dialogBuilder();
            }
          })
        })
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center)
  }

  @Builder
  buildContent(): void {
    Column() {
      Text('Content area')
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/PxIP4ga3Ra2k1hIwDIkNXA/en-us_image_0000002800111564.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE7377C36E6A18BAE5A7A0C344716B24CC3C536A3857B3D63564FAF36EAEEBFC)

#### Example 8: Popover Dialog Box

This example demonstrates a popover dialog box for alert purposes, through the use of **visible**, **popover**, **targetBuilder**, and other properties.

```
import { AlertDialogV2, PopoverDialogV2, PopoverDialogV2Options, AdvancedDialogV2Button} from '@kit.ArkUI';

@Entry
@ComponentV2
struct Index {
  @Local isShow: boolean = false;
  @Local popoverOptions: PopoverDialogV2Options = {
    builder: () => {
      this.dialogBuilder();
    }
  }

  @Builder dialogBuilder() {
    AlertDialogV2({
      content: 'Popover dialog box',
      primaryButton: new AdvancedDialogV2Button({
        content: 'Cancel',
        action: () => {
          this.isShow = false;
        },
      }),
      secondaryButton: new AdvancedDialogV2Button({
        content: 'OK',
        action: () => {
          this.isShow = false;
        },
      }),
    });
  }

  @Builder buttonBuilder() {
    Button('Target Component').onClick(() => {
      this.isShow = true;
    });
  }

  build() {
    Column() {
      PopoverDialogV2({
        visible: this.isShow!!,
        popover: this.popoverOptions,
        targetBuilder: () => {
          this.buttonBuilder();
        },
      })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/IE4v6-wVQ2iS3h6-JUGK5g/en-us_image_0000002828551453.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=61D62C516522A62A0C9476E13D3C465637DE5DE23D1CEC95D7EE254BC983EF47)
