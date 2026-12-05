---
title: "@ohos.multimedia.avVolumePanel (Volume Panel)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-avvolumepanel
fileName: ohos-multimedia-avvolumepanel
lang: en
section: "Guides and API references > API references > Media > Audio Kit > ArkTS Components"
updated: "2026-12-02 11:53:50"
---
# @ohos.multimedia.avVolumePanel (Volume Panel)

The module provides the capability of displaying the system volume panel for users to adjust the volume.

An application cannot directly adjust the system volume. However, it can invoke the system volume panel for users to adjust the volume. When the user adjusts the volume, a volume prompt UI is displayed to explicitly notify the user that the system volume changes.

- The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The sample effect is subject to the actual device. The current DevEco Studio previewer does not provide real volume display and adjustment.
- Device restrictions:
  - On wearable devices, this module can be used to adjust the system volume, but no UI is displayed. You need to design the UI on your own.
  - The APIs of this module are not supported on TV devices.
- System volume bar: taking a phone as an example, the system volume bar triggered by the side buttons.
- System volume panel: the default style of the AVVolumePanel component.
- Custom volume panel: a volume adjustment UI designed and displayed by the application after the system volume panel is hidden, using the AVVolumePanel component.

#### Modules to Import

```
import { AVVolumePanel } from '@kit.AudioKit';
```

#### Properties

The [universal properties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) are supported.

#### AVVolumePanel

AVVolumePanel({volumeLevel?: number, volumeParameter?: AVVolumePanelParameter})

Volume panel, which can be used to display the volume adjustment panel in your application.

**Decorator**: [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component)

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Audio.Volume

| Name | Type | Mandatory | Decorator | Description |
| --- | --- | --- | --- | --- |
| volumeLevel | number | No | @Prop | Volume value set through the volume panel. If this parameter is not set, the current device volume value is used. The value must be between the minimum and maximum volume values of the current device. If the value is greater than the maximum volume value of the current device, it is treated as setting the maximum volume value. If the value is less than the minimum volume value of the current device, it is treated as setting the minimum volume value. To obtain the maximum, minimum, and current values of the device, see [AudioVolumeGroupManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiovolumegroupmanager). |
| volumeParameter | [AVVolumePanelParameter](#avvolumepanelparameter) | No | @Prop | Custom parameters for the volume panel. If this parameter is not set, the system volume bar is used. |

#### AVVolumePanelParameter

Describes the volume panel parameters.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Audio.Volume

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| position | [Position](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#position) | No | Yes | Sets the position of the volume panel. Coordinate unit: vp. If this parameter is not set, the system default volume panel position is used. If this parameter is set and the parameter corresponds to a position within the valid range of the screen, the position set by the application is displayed; a position beyond the screen range is regarded as an off-screen position. If this parameter is set and the parameter corresponds to an off-screen position, for example, (-1, -1), the system default volume panel is hidden. **Note:** If an application needs to hide the system default volume panel, it must provide a custom volume panel to ensure that users can still adjust the volume. |

#### Events

The [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) are supported.

#### How to Use

1. When implementing a custom volume panel, the application is advised to use the volume change listener API of the audio framework. Based on the information returned by the callback, such as the volume type volumeEvent.volumeType, the volume level volumeEvent.volume, and whether to display the volume panel volumeEvent.updateUi, the application can determine whether to process the current data and display the custom volume panel. For details, see on('streamVolumeChange').
2. To ensure users are aware of volume changes, applications are not allowed to adjust the volume in the background. The system will take corresponding control measures.
3. The purpose of the system volume panel is to allow users to adjust the system volume by actively operating in the application UI, rather than the application adjusting it on its own. Therefore, if the application hides the default system volume panel by setting the volume panel position parameter, it must provide a custom volume panel to ensure that users can adjust the volume normally.

#### Example

To see how the volume panel works, refer to the sample code below. To experience the volume adjustment, you'll need to change the **volume** value or press the volume buttons.

```
import { AVVolumePanel } from '@kit.AudioKit';

@Entry
@Component
struct Index {

  @State volume: number = 0;

  build() {
    Row() {
      Column() {
        AVVolumePanel({
          volumeLevel: this.volume,
          volumeParameter: {
            position: {
              x: 100,
              y: 200
            }
          }
        })
      }
    }.width('50%').height('50%')
  }
}
```
