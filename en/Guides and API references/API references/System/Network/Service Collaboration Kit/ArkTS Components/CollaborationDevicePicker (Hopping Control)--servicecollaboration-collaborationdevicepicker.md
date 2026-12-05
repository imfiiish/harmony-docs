---
title: "CollaborationDevicePicker (Hopping Control)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-collaborationdevicepicker
fileName: servicecollaboration-collaborationdevicepicker
lang: en
section: "Guides and API references > API references > System > Network > Service Collaboration Kit > ArkTS Components"
updated: "2026-12-02 12:01:31"
---
# CollaborationDevicePicker (Hopping Control)

This module provides the hopping entry component, and the device selection panel is displayed after the component is tapped.

This module is used together with devicePicker.[createDevicePickerController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-devicepicker#createdevicepickercontroller). The created controller can be used to interact with the device selection panel.

**Since:** 4.0.0(10)

#### Modules to Import

```
import { CollaborationDevicePicker } from '@kit.ServiceCollaborationKit';
```

#### CollaborationDevicePicker

Hopping control object, which is used to create a control instance.

**Model restriction:** This API can be used only in the stage model.

**Decorator:** @Component

**System capability:** SystemCapability.Collaboration.DevicePicker

**Since:** 4.0.0(10)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| controller | devicePicker.[DevicePickerController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-devicepicker#devicepickercontroller) | No | No | Device selection controller, which is used to interact with the device selection screen. |
| attribute | devicePicker.[DevicePickerAttribute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-devicepicker#devicepickerattribute) | No | No | Attributes for device selection, which determine how an app is displayed on the device selection screen. If this parameter is not set, the information in the ability configuration file of the caller is used by default. |

#### build

build(): void

Default constructor of the struct. You cannot directly call this method.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.DevicePicker

**Since:** 4.0.0(10)

**Example:**

```
import { devicePicker, CollaborationDevicePicker } from '@kit.ServiceCollaborationKit';

@Entry
@Component
struct Index {
  controller: devicePicker.DevicePickerController = devicePicker.createDevicePickerController();

  build() {
    Column() {
      // Hopping control, which is the entry for app hopping.
      CollaborationDevicePicker({
        controller: this.controller, attribute: {
          abilityName: 'Hopping test',
          abilityDesc: 'Hopping test control',
          abilityIcon: $r('sys.media.ohos_app_icon'),
          businessDesc: 'Hop to'
        }
      })
    }.width('100%').alignItems(HorizontalAlign.Center)
  }
}
```

| **Figure 1** App description on the device selection screen | **Figure 2** Displaying the device selection panel after the hopping entry component is tapped | **Figure 3** Successful device hopping | **Figure 4** Hopping failure |
| --- | --- | --- | --- |
| The app description, which includes the app icon, name, and description, is displayed on the top of the device selection screen. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/xIe-xT48TXiPZUugPUXfQA/en-us_image_0000002800112002.png?HW-CC-KV=V1&HW-CC-Date=20261205T130603Z&HW-CC-Expire=31536000000&HW-CC-Sign=5342EDC4B6A3817C75E6E0B781F3AD4948D2C883AEB2972062546999C6CB2F5F) | The hopping icon is displayed in the upper right corner of the screen. After you tap the icon, the device selection panel is displayed from the bottom of the device. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/rUJlvSyiR4CZjKe_vvie_Q/en-us_image_0000002828551891.png?HW-CC-KV=V1&HW-CC-Date=20261205T130603Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D5EDC16790431E24FA1AFF1160577D6B1A1D14629ABA7F7A91534D093EF6B01) | The hopping icon and device information turn blue. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/tXA2KbgkQiyNIZ2XDoehyw/en-us_image_0000002828671827.png?HW-CC-KV=V1&HW-CC-Date=20261205T130603Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F19CD442AD96101D2C244E625A84453EE8D6AE9D9FE6A4E1E7B5EA714D876C8) | Hopping failure effect. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/dpFRqbK4Qea9NTRbeomHGA/en-us_image_0000002800271940.png?HW-CC-KV=V1&HW-CC-Date=20261205T130603Z&HW-CC-Expire=31536000000&HW-CC-Sign=99EC18313853CE527F1AD80FB1B068EB5083AC793CE5A5CF527BD9E2156D543B) |
