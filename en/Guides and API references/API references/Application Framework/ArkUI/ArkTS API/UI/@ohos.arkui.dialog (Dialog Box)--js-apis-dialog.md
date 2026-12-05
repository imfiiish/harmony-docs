---
title: "@ohos.arkui.dialog (Dialog Box)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-dialog
fileName: js-apis-dialog
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI"
updated: "2026-12-02 11:56:56"
---
# @ohos.arkui.dialog (Dialog Box)

To meet the requirements of flexibly configuring and managing dialog boxes in applications, this module provides unified **Dialog** type declarations, including dialog box options, button configuration, worksheet items, and enums such as the dialog box controller, alignment, and state. To call specific APIs, use the [DialogPresenter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dialogpresenter) object in **UIContext**.

To show, update, and close a dialog box, obtain the [DialogPresenter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dialogpresenter) object through the [getDialogPresenter()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getdialogpresenter) API in UIContext, and then call the related API.

**Since**: 26.0.1

#### Modules to Import

```
import { dialog } from '@kit.ArkUI';
```

#### DialogTextStyleOptions

Defines text style options in a dialog box, which can be used as the text style of the message content.

**Since**: 26.0.1

**Atomic service API**: This API can be used in atomic services since API version 26.0.1.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| wordBreak | [WordBreak](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#wordbreak11) | No | Yes | Word breaking type. Default value: **WordBreak.BREAK_ALL** |

#### DialogButton

Defines the button configuration of a fixed-style dialog box.

**Since**: 26.0.1

**Atomic service API**: This API can be used in atomic services since API version 26.0.1.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| value | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | No | Text content of the button. |
| fontColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Font color of the button. Default value: follows the system theme color. |
| backgroundColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Background color of the button. Default value: follows the system theme color. |
| enabled | boolean | No | Yes | Whether to respond when the button is clicked. The value **true** means to respond, and **false** means not to respond. Default value: **true** |
| primary | boolean | No | Yes | Whether the button responds to the **Enter**/**Space** key by default. The value **true** means to respond by default, and **false** means not to respond by default. Default value: **false** |
| style | [DialogButtonStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#dialogbuttonstyle10) | No | Yes | Style of the button. Default value: **DialogButtonStyle.DEFAULT** |
| action | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | No | No | Callback invoked when the button is clicked. |

#### DialogSheet

Defines the configuration item of a dialog box in the **ActionSheet** style.

**Since**: 26.0.1

**Atomic service API**: This API can be used in atomic services since API version 26.0.1.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| title | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | No | Title content. |
| icon | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Icon content. Default value: the value is empty. |
| action | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | No | No | Callback invoked when the item is clicked. |

#### DialogBaseOptions

Provides basic options shared by all dialog boxes, defining common attributes such as the background, border, alignment, mask, and avoidance of a dialog box. Both [DialogStyleOptions](#dialogstyleoptions) and [DialogCustomOptions](#dialogcustomoptions) are inherited from this API.

**Since**: 26.0.1

**Atomic service API**: This API can be used in atomic services since API version 26.0.1.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| controller | [DialogBaseController](#dialogbasecontroller) | No | Yes | Dialog box controller. |
| width | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Width of the dialog box. Default value: adaptive to the content. |
| height | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Height of the dialog box. Default value: adaptive to the content. |
| backgroundColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Background color of the dialog box. Default value: **Color.Transparent** **Note:** When **backgroundColor** is set to a non-transparent color, **backgroundBlurStyle** must be set to **BlurStyle.NONE**. |
| backgroundBlurStyle | [BlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#blurstyle9) | No | Yes | Background blur style of the dialog box. Default value: **BlurStyle.COMPONENT_ULTRA_THICK** **Note:** Set this parameter to **BlurStyle.NONE** to disable the background blur. When **backgroundBlurStyle** is set to a value other than **BlurStyle.NONE**, do not set **backgroundColor**; otherwise, the color display will not meet expectations. When **systemMaterial** is set, **backgroundBlurStyle** does not take effect. |
| backgroundBlurStyleOptions | [BackgroundBlurStyleOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyleoptions10) | No | Yes | Background blur style with items. The default value is the same as that in the **BackgroundBlurStyleOptions** type description. |
| backgroundEffect | [BackgroundEffectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundeffectoptions11) | No | Yes | Background effect with items. The default value is the same as that in the **BackgroundEffectOptions** type description. |
| borderRadius | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) \| [BorderRadiuses](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#borderradiuses9) \| [LocalizedBorderRadiuses](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizedborderradiuses12) | No | Yes | Corner radius of the background border. Default value: **{ topLeft: '32vp', topRight: '32vp', bottomLeft: '32vp', bottomRight: '32vp' }** |
| borderWidth | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) \| [EdgeWidths](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edgewidths9) \| [LocalizedEdgeWidths](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizededgewidths12) | No | Yes | Border width of the dialog box. Default value: **0** |
| borderColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) \| [EdgeColors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edgecolors9) \| [LocalizedEdgeColors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizededgecolors12) | No | Yes | Border color of the dialog box. Default value: **Color.Black** |
| borderStyle | [BorderStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#borderstyle) \| [EdgeStyles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edgestyles9) | No | Yes | Border style of the dialog box. Default value: **BorderStyle.Solid** |
| shadow | [ShadowOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadowoptions) \| [ShadowStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadowstyle10) | No | Yes | Shadow of the dialog box. On PCs/2-in-1 devices, the default shadow value is **ShadowStyle.OUTER_FLOATING_MD** when the component gains focus and **ShadowStyle.OUTER_FLOATING_SM** when the component loses focus. Other devices have no shadow by default. |
| alignment | [DialogBaseAlignment](#dialogbasealignment) | No | Yes | Alignment mode of the dialog box. Default value: **DialogBaseAlignment.DEFAULT** |
| offset | [Offset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#offset) | No | Yes | Offset of the dialog box relative to the alignment position. Default value: **{ dx: 0, dy: 0 }** |
| maskRect | [Rectangle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-alert-dialog-box#rectangle8) | No | Yes | Mask area of the dialog box. Default value: **{ x: 0, y: 0, width: '100%', height: '100%' }** |
| maskColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Mask color of the dialog box. Default value: follows the system theme color. |
| isModal | boolean | No | Yes | Whether the dialog box is modal. The value **true** indicates that it is modal and has a mask, and the value **false** indicates that it is non-modal and has no mask. Default value: **true** |
| showInSubWindow | boolean | No | Yes | Whether to display the dialog box in a subwindow. The value **true** indicates that it is displayed in a subwindow, and the value **false** indicates that it is displayed in the application. Default value: **false** **Note:** **isModal** set to **true** and **showInSubWindow** set to **true** cannot be used at the same time. |
| displayModeInSubWindow | [DialogDisplayMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#dialogdisplaymode) | No | Yes | Display mode of the dialog box when displayed in a subwindow. Default value: **DialogDisplayMode.SCREEN_BASED** |
| autoCancel | boolean | No | Yes | Whether to allow exiting by touching the mask or pressing the **Back** key. The value **true** indicates to allow the exiting, and **false** indicates the opposite. Default value: **true** |
| focusable | boolean | No | Yes | Whether the dialog box is focusable. The value **true** indicates that the dialog box is focusable, and **false** indicates the opposite. Default value: **true** |
| dialogTransition | [TransitionEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-transition-animation-component#transitioneffect10) | No | Yes | Transition effect for opening/closing the content area of the dialog box. Default value: the default transition effect of the system. |
| maskTransition | [TransitionEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-transition-animation-component#transitioneffect10) | No | Yes | Transition effect for opening/closing the mask. Default value: the default mask transition effect of the system. |
| keyboardAvoidMode | [KeyboardAvoidMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup#keyboardavoidmode12) | No | Yes | Keyboard avoidance mode. Default value: **KeyboardAvoidMode.DEFAULT** |
| keyboardAvoidDistance | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Distance between the dialog box and the system keyboard. Default value: the default avoidance distance of the system. |
| onWillAppear | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | No | Yes | Callback invoked before the dialog box opening animation starts. |
| onDidAppear | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | No | Yes | Callback invoked when the dialog box appears. |
| onWillDisappear | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | No | Yes | Callback invoked before the dialog box closing animation starts. |
| onDidDisappear | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | No | Yes | Callback invoked when the dialog box disappears. |
| onWillDismiss | Callback<[DialogDismissal](#dialogdismissal)> | No | Yes | Callback invoked when the dialog box is dismissed by interaction. **Note:** If this callback is registered, the dialog box will not be closed immediately after the user taps the mask or presses the **Back** button. The **reason** parameter in the callback is used to determine whether the dialog box can be closed. |
| enableHoverMode | boolean | No | Yes | Whether to enable the hover mode. The value **true** indicates to enable the hover mode, and **false** indicates the opposite. Default value: **false** |
| hoverModeArea | [HoverModeAreaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#hovermodeareatype14) | No | Yes | Display area of the dialog box in hover mode. Default value: **HoverModeAreaType.BOTTOM_SCREEN** |
| levelMode | [LevelMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#levelmode15) | No | Yes | Display level of the dialog box. Default value: **LevelMode.OVERLAY** |
| levelUniqueId | number | No | Yes | Unique ID of the node under the display layer of the page-level dialog box. Value range: an integer greater than or equal to 0. **Note:** This parameter takes effect only when **levelMode** is set to **LevelMode.EMBEDDED**. |
| immersiveMode | [ImmersiveMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#immersivemode15) | No | Yes | Mask effect of the page-level dialog box. Default value: **ImmersiveMode.DEFAULT** **Note:** This parameter takes effect only when **levelMode** is set to **LevelMode.EMBEDDED**. |
| levelOrder | [LevelOrder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#levelorder18) | No | Yes | Display order of the dialog box. Default value: the value returned by LevelOrder.clamp(0). |
| systemMaterial | [SystemUiMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemuimaterial) | No | Yes | System material for the dialog box. Different materials have different effects and affect the background color, border, shadow, and other visual attributes of the dialog box. **Note:** - Default value: the [ImmersiveMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersivematerial) object whose **style** of [ImmersiveOptions] is set to **ImmersiveStyle.ULTRA_THICK**. When this parameter is set to **undefined**, it has the same effect as the default value. - This parameter affects the [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor), [backgroundBlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyle9), [backgroundEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundeffect11), [borderColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#bordercolor), [borderWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderwidth), and [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow) attributes. When the system material is set, the preceding attributes do not take effect. |

#### DialogMessage

Defines the message content and text style of the dialog box. This API is inherited from [DialogTextStyleOptions](#dialogtextstyleoptions).

**Since**: 26.0.1

**Atomic service API**: This API can be used in atomic services since API version 26.0.1.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| content | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | No | Message content of the dialog box. |

#### DialogStyleOptions

Defines the options for a dialog box with a fixed style. This API is inherited from [DialogBaseOptions](#dialogbaseoptions). For specific usage, see the [present](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dialogpresenter#present) API example of **DialogPresenter**.

**Since**: 26.0.1

**Atomic service API**: This API can be used in atomic services since API version 26.0.1.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| title | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Title of the dialog box. Default value: no title is displayed when not set. |
| subtitle | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Subtitle of the dialog box. Default value: no subtitle is displayed when not set. |
| message | [DialogMessage](#dialogmessage) | No | Yes | Message content and text style of the dialog box. Default value: no message content is displayed when not set. |
| buttons | Array<[DialogButton](#dialogbutton)> | No | Yes | Array of buttons in the dialog box. When provided, the dialog box is displayed as an alert-style dialog box with buttons; when used together with sheets, the buttons are displayed below the worksheet item list. Default value: no buttons are displayed when not set. |
| buttonDirection | [DialogButtonOrientation](#dialogbuttonorientation) | No | Yes | Arrangement of the buttons. Default value: **DialogButtonOrientation.AUTO** |
| sheets | Array<[DialogSheet](#dialogsheet)> | No | Yes | Array of worksheet items in the action-sheet style. When provided, the dialog box displays worksheet items for the user to select. Default value: no worksheet items are displayed when not set. |
| gridCount | number | No | Yes | Number of grid columns for the worksheet items in the dialog box, used to control the column layout of worksheet items in the grid. Default value: **4** Value range: an integer greater than 0. |

#### DialogCustomOptions

Defines the options for a custom-style dialog box. This API is inherited from [DialogBaseOptions](#dialogbaseoptions).

The content of the dialog box is provided by the first parameter of the [DialogPresenter.present](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dialogpresenter#present) API, not in this option object. For specific usage, see the [present](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dialogpresenter#present) API example of **DialogPresenter**.

**Since**: 26.0.1

**Atomic service API**: This API can be used in atomic services since API version 26.0.1.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| customStyle | boolean | No | Yes | Whether to enable the custom style. The value **true** means to enable the custom style, and **false** means the opposite. Default value: **false** |

#### DialogBaseController

A class used to control a dialog box. It can be bound to a dialog box through the controller attribute in [DialogBaseOptions](#dialogbaseoptions). For specific usage, see the [present](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dialogpresenter#present) API example of **DialogPresenter**.

#### constructor

constructor()

A constructor of the controller.

**Since**: 26.0.1

**Atomic service API**: This API can be used in atomic services since API version 26.0.1.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### close

close(): void

Closes the corresponding dialog box.

**Since**: 26.0.1

**Atomic service API**: This API can be used in atomic services since API version 26.0.1.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### getState

getState(): DialogState

Obtains the state of the dialog box.

**Since**: 26.0.1

**Atomic service API**: This API can be used in atomic services since API version 26.0.1.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| [DialogState](#dialogstate) | State of the dialog box. |

**Example**

This example demonstrates how to show a dialog box by binding **DialogBaseController** to the dialog box, close the dialog box through the controller, and obtain the state of the dialog box.

```
import { DialogBaseController, DialogPresenter, DialogState } from '@kit.ArkUI';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  private ctx: UIContext = this.getUIContext();
  private dialogPresenter: DialogPresenter = this.ctx.getDialogPresenter();
  private controller: DialogBaseController = new DialogBaseController();
  @State dialogState: DialogState = DialogState.UNINITIALIZED;

  @Builder
  customDialogComponent() {
    Column() {
      Text('Dialog').fontSize(20)
      Column({ space: 10 }) {
        Button('Close dialog via controller').onClick(() => {
          try {
            this.controller.close();
          } catch (error) {
            let message = (error as BusinessError).message;
            let code = (error as BusinessError).code;
            console.error(`Failed to close dialog. Code: ${code}, message: ${message}`);
          }
        })
        Button('Get dialog state')
          .onClick(() => {
            this.dialogState = this.controller.getState();
            console.info('dialog state: ' + this.dialogState);
          })
      }
    }.height(150).padding(20).justifyContent(FlexAlign.SpaceBetween)
  }

  build() {
    Column({ space: 50 }) {
      Text(`Dialog state: ${this.dialogState}`)
      Button('Present dialog')
        .onClick(() => {
          this.dialogPresenter.present(() => { this.customDialogComponent() },
          {
            controller: this.controller,
          })
            .catch((error: BusinessError) => {
              console.error(`Failed to present dialog. Code: ${error.code}, message: ${error.message}`);
            })
        })
      Button('Get dialog state')
        .onClick(() => {
          this.dialogState = this.controller.getState();
          console.info('dialog state: ' + this.dialogState);
        })
    }.width('100%').height('100%').justifyContent(FlexAlign.Start)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/b8z-jA6VTfmfmjdhlWnNiw/en-us_image_0000002828670651.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130521Z&HW-CC-Expire=31536000000&HW-CC-Sign=2855D2CF36B3804E33383A0426A9808B698F8CD0D582DF2A49A92D36C9633BBA)

#### DialogResult

Provides the response result of the dialog box.

**Since**: 26.0.1

**Atomic service API**: This API can be used in atomic services since API version 26.0.1.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| dialogId | number | No | No | ID of the dialog box. Value range: an integer greater than or equal to 0. |

#### DialogDismissal

Provides the information and API for dismissing a dialog box.

**Since**: 26.0.1

**Atomic service API**: This API can be used in atomic services since API version 26.0.1.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| dismiss | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | No | No | Callback for dismissing the dialog box. This callback is invoked only when the dialog box needs to be dismissed. |
| reason | [DismissReason](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup#dismissreason12) | No | No | Type of the reason that triggers the dialog box dismissal. |

#### DialogBaseAlignment

Defines the alignment mode of the dialog box.

**Since**: 26.0.1

**Atomic service API**: This API can be used in atomic services since API version 26.0.1.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| TOP | 0 | Vertically top aligned. |
| CENTER | 1 | Vertically centered. |
| BOTTOM | 2 | Vertically bottom aligned. |
| DEFAULT | 3 | Default alignment. |
| TOP_START | 4 | Top-left aligned. |
| TOP_END | 5 | Top-right aligned. |
| CENTER_START | 6 | Left-centered. |
| CENTER_END | 7 | Right-centered. |
| BOTTOM_START | 8 | Bottom-left aligned. |
| BOTTOM_END | 9 | Bottom-right aligned. |

#### DialogButtonOrientation

Defines the arrangement of buttons in a dialog box.

**Since**: 26.0.1

**Atomic service API**: This API can be used in atomic services since API version 26.0.1.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| AUTO | 0 | Buttons are arranged horizontally when there are two or fewer buttons, and vertically when there are more than two buttons. |
| HORIZONTAL | 1 | Buttons are arranged horizontally. |
| VERTICAL | 2 | Buttons are arranged vertically. |

#### DialogState

Enumerates the states of a dialog box.

**Since**: 26.0.1

**Atomic service API**: This API can be used in atomic services since API version 26.0.1.

**Model restriction**: This API can be used only in the stage model.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| UNINITIALIZED | 0 | Not initialized. |
| INITIALIZED | 1 | Initialized. |
| APPEARING | 2 | Appearing. |
| APPEARED | 3 | Appeared. |
| DISAPPEARING | 4 | Disappearing. |
| DISAPPEARED | 5 | Disappeared. |
