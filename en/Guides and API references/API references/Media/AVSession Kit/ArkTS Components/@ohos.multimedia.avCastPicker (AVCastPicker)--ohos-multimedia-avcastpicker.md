---
title: "@ohos.multimedia.avCastPicker (AVCastPicker)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-avcastpicker
fileName: ohos-multimedia-avcastpicker
lang: en
section: "Guides and API references > API references > Media > AVSession Kit > ArkTS Components"
updated: "2026-12-02 11:53:50"
---
# @ohos.multimedia.avCastPicker (AVCastPicker)

The module provides the **AVCastPicker** component, which offers a unified entry for device discovery and connection.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The Preview in DevEco Studio does not support actual casting. To see the real effect, test on a real device.
- This module is available to wearables since API version 26.0.0.

#### Modules to Import

```
import { AVCastPicker } from '@kit.AVSessionKit';
```

#### Properties

The [universal properties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) are supported.

#### AVCastPicker

```
AVCastPicker({
  normalColor?: Color | number | string;
  activeColor?: Color | number | string;
  pickerStyle?: AVCastPickerStyle;
  colorMode?: AVCastPickerColorMode;
  sessionType?: string;
  customPicker?: CustomBuilder;
  onStateChange?: (state: AVCastPickerState) => void;
})
```

Implements an **AVCastPicker** component, which can be used to cast audio and video onto other devices.

This component is a custom component. Some basic knowledge of [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component) will be helpful in using the component.

**Decorator**: [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components)

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.AVSession.AVCast

| Name | Type | Mandatory | Decorator | Description |
| --- | --- | --- | --- | --- |
| normalColor11+ | Color \| number \| string | No | @Prop | Color of the component in normal state. If this parameter is left unspecified, the color setting in **colorMode** is used. |
| activeColor11+ | Color \| number \| string | No | @Prop | Color of the component when the device is successfully connected. If **activeColor** is not set but **normalColor** is set, the value of **normalColor** is used. If **normalColor** is not set either, the value of **colorMode** is used. |
| pickerStyle12+ | [AVCastPickerStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-avcastpickerparam#avcastpickerstyle12) | No | @Prop | Style of the component. - **STYLE_PANEL**: displays the component in panel style. - **STYLE_MENU**: displays the component in menu style. - When **sessionType** is set to **audio** or **video**, the default value is **STYLE_PANEL**. - When **sessionType** is set to **voice_call** or **video_call**, the default value is **STYLE_MENU** and the value cannot be changed to **STYLE_PANEL**. |
| colorMode12+ | [AVCastPickerColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-avcastpickerparam#avcastpickercolormode12) | No | @Prop | Display mode. The default value is **AUTO**. - When **colorMode** is set to **AUTO**, the default system color in dark/light color mode is used. - When **colorMode** is set to **DARK** or **LIGHT**, the preset system color of the corresponding mode is used. |
| sessionType12+ | string | No | @Prop | Session type. For details, see [AVSessionType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-t#avsessiontype10). The default value is **AVSessionType** created by the application. |
| customPicker12+ | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | No | @Prop | Custom style. You are advised to customize a component style so that the component can be displayed quickly. |
| onStateChange11+ | (state: [AVCastPickerState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-avcastpickerparam#avcastpickerstate)) => void | No | - | Callback invoked when the casting state changes. This callback is triggered when the casting state changes. The value **STATE_APPEARING** indicates that the component starts to be displayed, and **STATE_DISAPPEARING** indicates that the component stops being displayed. |

#### Events

The [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) are supported.

#### Example

The following is an example of using **AVCastPicker**:

To experience complete functions, see [AVCastPicker Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/distributed-playback-guide) and [Using the Call Device Switching Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-switch-call-devices).

```
import { AVCastPickerState, AVCastPicker } from '@kit.AVSessionKit';

@Entry
@Component
struct Index {

  @State pickerImage: ResourceStr = $r('app.media.castPicker'); // Custom resources.

  private onStateChange(state: AVCastPickerState) {
    if (state == AVCastPickerState.STATE_APPEARING) {
      console.info('The picker starts showing.');
    } else if (state == AVCastPickerState.STATE_DISAPPEARING) {
      console.info('The picker finishes presenting.');
    }
  }

  @Builder
  customPickerBuilder() {
    Image(this.pickerImage)
      .width('100%')
      .height('100%')
      .fillColor(Color.Black)
  }

  build() {
    Row() {
      Column() {
        AVCastPicker({
          normalColor: Color.Red,
          customPicker: () => this.customPickerBuilder(),
          onStateChange: this.onStateChange
        })
          .width('40vp')
          .height('40vp')
          .border({ width: 1, color: Color.Red })
      }.height('50%')
    }.width('50%')
  }
}
```
