---
title: "ExceptionPrompt"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-exceptionprompt
fileName: ohos-arkui-advanced-exceptionprompt
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > System Preset UI Component Library"
updated: "2026-12-02 11:58:20"
---
# ExceptionPrompt

The exception prompt component is used to show an error message when an error arises.

- This component is supported since API version 11. Updates will be marked with a superscript to indicate their earliest API version.
- This component can be used only in the stage model.
- If the **ExceptionPrompt** component has [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) and [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) configured, the compiler toolchain automatically generates an additional __Common__ node and mounts the universal attributes and universal events on this node rather than the **ExceptionPrompt** component itself. As a result, the configured universal attributes and universal events may fail to take effect or behave as intended. For this reason, avoid using universal attributes and events with the **ExceptionPrompt** component.

#### Modules to Import

```
import { ExceptionPrompt, PromptOptions, MarginType } from '@kit.ArkUI';
```

#### Child Components

Not supported

#### ExceptionPrompt

ExceptionPrompt({ options: PromptOptions, onTipClick?: ()=>void, onActionTextClick?: ()=>void })

**Decorator**: @Component

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

**Parameters**

| Name | Type | Mandatory | Decorator | Description |
| --- | --- | --- | --- | --- |
| options | [PromptOptions](#promptoptions) | Yes | @Prop | Exception prompt configuration. |
| onTipClick | ()=>void | No | - | Callback invoked when the tip text on the left is clicked. No operation is performed if this parameter is not specified. |
| onActionTextClick | ()=>void | No | - | Callback invoked when the icon on the right is clicked. No operation is performed if this parameter is not specified. |

#### PromptOptions

Defines the exception prompt options.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| icon | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Icon style of the exception prompt. If this parameter is not set or is set to **undefined**, the icon is not displayed. **Atomic service API**: This API can be used in atomic services since API version 12. |
| symbolStyle18+ | [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-symbolglyphmodifier#symbolglyphmodifier) | No | Yes | Symbol icon style of the exception prompt, which has higher priority than **icon**. If this parameter is not set or is set to **undefined**, the symbol icon is not displayed. **Atomic service API**: This API can be used in atomic services since API version 18. |
| tip | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Text content of the exception prompt. By default, the following text resources are provided: 1. **ohos_network_not_connected**: displayed when there is no Internet connection. 2. **ohos_network_connected_unstable**: displayed when the Internet connection is unstable. 3. **ohos_unstable_connect_server**: displayed when the server fails to be connected. 4. **ohos_custom_network_tips_left**: displayed when an Internet connection is available but the location fails to be obtained. If this parameter is not set or is set to **undefined**, the text content is not displayed. **Atomic service API**: This API can be used in atomic services since API version 12. |
| marginType | [MarginType](#margintype) | No | No | Margin type of the exception prompt. **Atomic service API**: This API can be used in atomic services since API version 12. |
| actionText | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Text of the icon on the right of the exception prompt. If this parameter is not set or is set to **undefined**, the text is not displayed. **Atomic service API**: This API can be used in atomic services since API version 12. |
| marginTop | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | No | Top margin of the exception prompt. **Atomic service API**: This API can be used in atomic services since API version 12. |
| isShown | boolean | No | Yes | Whether the exception prompt is displayed. **true**: The exception prompt is displayed. **false**: The exception prompt is hidden. Default value: **false**. **Atomic service API**: This API can be used in atomic services since API version 12. |

#### MarginType

Defines the margin type.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Value | Description |
| --- | --- | --- |
| DEFAULT_MARGIN | 0 | Default margin: Margin 1: referenced from **ohos_id_card_margin_start**. Margin 2: referenced from **ohos_id_card_margin_end**. |
| FIT_MARGIN | 1 | Adaptable margin: Margin 1: referenced from **ohos_id_max_padding_start**. Margin 2: referenced from **ohos_id_max_padding_end**. |

#### Events

The [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) are not supported.

#### Example

#### Example 1: Configuring an Exception Prompt

This example demonstrates how to configure an exception prompt, including the exception icon, text, margin, and the text content of the right-side icon button.

```
import { ExceptionPrompt, PromptOptions, MarginType } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  @State options: PromptOptions = {
    icon: $r('sys.media.ohos_ic_public_fail'),
    tip: 'Error',
    marginType: MarginType.DEFAULT_MARGIN,
    actionText: 'Set network',
    marginTop: 80,
    isShown: true,
  }

  build() {
    Column() {
      ExceptionPrompt({
        options: this.options,
        onTipClick: () => {
          // Handle clicks on the left text to switch to a connected state.
        },
        onActionTextClick: () => {
          // Handle clicks on the Set network button to open the network settings dialog box.
        },
      })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/_PQq23gHRD2inZptYyXYJg/en-us_image_0000002800111568.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=08AA05FD864AA2D55D4443D9B8031500DDDC9E4E7A4C1A832233447A1E57E23C)

#### Example 2: Setting a Dialog-Type Exception Prompt

This example uses a custom dialog box to set a dialog-type exception prompt.

```
import { ExceptionPrompt, PromptOptions, MarginType } from '@kit.ArkUI';

@CustomDialog
struct CustomDialogExample {
  @Link textValue: string;
  @Link inputValue: string;
  @State options: PromptOptions = {
    icon: $r('sys.media.ohos_ic_public_fail'),
    tip: 'Error',
    marginType: MarginType.DEFAULT_MARGIN,
    actionText: 'Settings',
    marginTop: 5,
    isShown: true,
  };
  cancel: () => void = () => {
  };
  confirm: () => void = () => {
  };
  controller?: CustomDialogController;

  // To pass multiple other controllers into a CustomDialog to open another or several other custom dialog boxes within it,
  // place the controller pointing to itself last.
  build() {
    Column() {
      ExceptionPrompt({
        options: this.options,
      })
      TextInput({ placeholder: '', text: this.textValue }).margin({ top: 70 }).height(60).width('90%')
        .onChange((value: string) => {
          this.textValue = value;
        })
      Text('Are you sure you want to change the text?').fontSize(16).margin({ bottom: 10 })
      Flex({ justifyContent: FlexAlign.SpaceAround }) {
        Button('No')
          .onClick(() => {
            this.controller?.close();
            this.cancel();
          }).backgroundColor(0xffffff).fontColor(Color.Black)
        Button('OK')
          .onClick(() => {
            this.inputValue = this.textValue;
            this.controller?.close();
            this.confirm();
          }).backgroundColor(0xffffff).fontColor(Color.Red)
      }.margin({ bottom: 10 })
    }
  }
}

@Entry
@Component
struct Index1 {
  @State ButtonText: string = '';
  @State MAP_HEIGHT: string = '30%';
  @State duration: number = 2500;
  @State tips: string = '';
  @State actionText: string = '';
  controller: TextInputController = new TextInputController();
  cancel: () => void = () => {
  };
  confirm: () => void = () => {
  };
  @State options: PromptOptions = {
    icon: $r('sys.media.ohos_ic_public_fail'),
    tip: '',
    marginType: MarginType.DEFAULT_MARGIN,
    actionText: '',
    marginTop: 80,
    isShown: true,
  }
  @State textValue: string = '';
  @State inputValue: string = 'click me';
  dialogController: CustomDialogController | undefined = new CustomDialogController({
    builder: CustomDialogExample({
      cancel: this.onCancel,
      confirm: this.onAccept,
      textValue: $textValue,
      inputValue: $inputValue,
    }),
    cancel: this.existApp,
    autoCancel: true,
    alignment: DialogAlignment.Bottom,
    offset: { dx: 0, dy: -20 },
    gridCount: 4,
    customStyle: false,
  })

  aboutToDisappear() {
    this.dialogController = undefined; // Set dialogController to undefined.
  }

  onCancel() {
    console.info('Callback when the first button is clicked');
  }

  onAccept() {
    console.info('Callback when the second button is clicked');
  }

  existApp() {
    console.info('Click the callback in the blank area');
  }

  build() {
    Column() {
      Button('Click Me')
        .width('30%')
        .margin({ top: 420 })
        .zIndex(999)
        .onClick(() => {
          if (this.dialogController != undefined) {
            this.dialogController.open();
          }
        })
    }
    .height('100%')
    .width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/McW2qqSjQ6SDy8mdLf0-jA/en-us_image_0000002828551457.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=F93994BB914C3C98D8A6ED304A5A46A4A327FD22DF4E3E17EF2E67A1DA17ED32)

#### Example 3: Setting the Symbol Icon

This example demonstrates how to use **symbolStyle** in **PromptOptions** to set custom symbol icons. This functionality is supported since API version 18.

```
import { ExceptionPrompt, MarginType, SymbolGlyphModifier } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  build() {
    Column() {
      ExceptionPrompt({
        options: {
          icon: $r('sys.symbol.house'),
          tip: 'Error',
          marginType: MarginType.DEFAULT_MARGIN,
          actionText: 'Set network',
          marginTop: 80,
          isShown: true,
        },
      })
      ExceptionPrompt({
        options: {
          icon: $r('sys.symbol.house'),
          symbolStyle: new SymbolGlyphModifier($r('sys.symbol.bell')).fontColor([Color.Red]),
          tip: 'Error',
          marginType: MarginType.DEFAULT_MARGIN,
          actionText: 'Set network',
          marginTop: 200,
          isShown: true,
        },
      })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/VJT1UGxZTIibig4QJKRB-A/en-us_image_0000002828671391.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB34DF29BE2A3EE62C5EB31663671FE117AB08DACEF60D0808CAD39CC54145FC)
