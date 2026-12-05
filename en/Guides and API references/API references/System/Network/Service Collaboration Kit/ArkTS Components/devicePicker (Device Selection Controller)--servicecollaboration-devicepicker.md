---
title: "devicePicker (Device Selection Controller)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-devicepicker
fileName: servicecollaboration-devicepicker
lang: en
section: "Guides and API references > API references > System > Network > Service Collaboration Kit > ArkTS Components"
updated: "2026-12-02 12:01:39"
---
# devicePicker (Device Selection Controller)

This module provides a device selection controller and panel. The device selection panel does not provide an API for direct display. It needs to be used together with the [CollaborationDevicePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-collaborationdevicepicker) component. After the [CollaborationDevicePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-collaborationdevicepicker) component is tapped, the panel is automatically displayed. A user can interact with the device selection panel through the device selection controller. The device selection panel displays the app description and the list of discovered devices with the same HUAWEI ID signed in and Wi-Fi and Bluetooth enabled (currently, only trusted devices can be displayed in the device list) are displayed.

After a user chooses a device, an API of the device selection controller is called, and information about the selected device is returned. The app can process the distributed service based on the obtained device information. For example, the app can start **UIAbility** on the remote device using **startAbility**. After the **UIAbility** on the remote device is successfully started, the [updateState](#updatestate) API can be called to update the service status. The specified status is then displayed on the app screen.

**Since:** 4.0.0(10)

#### Modules to Import

```
import { devicePicker } from '@kit.ServiceCollaborationKit';
```

#### DeviceEvent

type DeviceEvent = 'deviceSelected' | 'deviceUnselected' | 'selectedDeviceOffline'

Device event type, which can be device selection, cancellation of a device selection, or a selected device going offline.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.DevicePicker

**Since:** 4.0.0(10)

| Type | Description |
| --- | --- |
| 'deviceSelected' | Device selection. This event is triggered when a user taps a device in idle state. |
| 'deviceUnselected' | Cancellation of a device selection. This event is triggered when a user taps a device in successful service state. When device A is in successful service state, the **deviceUnselected** event of device A will also be triggered if device B is tapped. |
| 'selectedDeviceOffline' | A selected device going offline. This event is triggered when a device in successful state goes offline. |

#### createDevicePickerController

createDevicePickerController(): DevicePickerController

Creates a device selection controller. Users can interact with the device selection panel through the APIs provided by the controller.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.DevicePicker

**Since:** 4.0.0(10)

**Returns:**

| Type | Description |
| --- | --- |
| [DevicePickerController](#devicepickercontroller) | Device selection controller instance, which can be used together with the [CollaborationDevicePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-collaborationdevicepicker) component. |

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

#### DevicePickerController

Provides APIs for interacting with the device selection panel.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.DevicePicker

**Since:** 4.0.0(10)

#### on('deviceSelected' | 'deviceUnselected' | 'selectedDeviceOffline')

on(event: DeviceEvent, callback: Callback<distributedDeviceManager.DeviceBasicInfo>): void

Registers callbacks for device-related events. Currently, the following events are supported: device selection, selection cancellation of a device, and go-offline of a selected device.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.DevicePicker

**Since:** 4.0.0(10)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [DeviceEvent](#deviceevent) | Yes | Device-related event, which can be device selection, selection cancellation of a device, or go-offline of a selected device. |
| callback | Callback<[distributedDeviceManager.DeviceBasicInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributeddevicemanager#devicebasicinfo)> | Yes | Callback that returns the information about the device on which the corresponding event occurs. The returned device information can be used in the callback to start the app ability component on the remote device. |

**Example:**

```
import { common, Want } from '@kit.AbilityKit';
import { CollaborationDevicePicker, devicePicker } from '@kit.ServiceCollaborationKit';
import { distributedDeviceManager } from '@kit.DistributedServiceKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

@Entry
@Component
struct CustomControls {
  // Create a device selection controller.
  controller: devicePicker.DevicePickerController = devicePicker.createDevicePickerController();
  // Obtain the context of the ability.
  context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  abilityId: number = 0;

  aboutToAppear() {
    // Register the device selection event.
    this.controller.on('deviceSelected', (device: distributedDeviceManager.DeviceBasicInfo) => {
      let want: Want = {
        // Obtain the device ID through device.
        deviceId: device.networkId,
        // The values of bundleName and abilityName specified here are only examples. The bundleName and abilityName that actually exist on the remote device shall be passed to start the specified service.
        bundleName: 'com.example.myapplication',
        abilityName: 'ExtensionAbility'
      };
      this.getUIContext().getPromptAction().showToast({ message: 'device selected' });
      this.context.startAbility(want).then(() => {
        hilog.info(0x0000, 'testTag', '%{public}s', 'Succeeded in starting Ability');
        // Update the device status.
        this.controller.updateState(device.networkId, devicePicker.BusinessState.SUCCESSFUL);
      }).catch(() => {
        hilog.error(0x0000, 'testTag', '%{public}s', 'Failed to startAbility');
        // Update the device status and add the failure cause which will be displayed below the device name.
        this.controller.updateState(device.networkId, devicePicker.BusinessState.FAILED, 'the remote device is busy');
      });
    });

    // Register the device selection cancellation event.
    this.controller.on('deviceUnselected', () => {
      this.getUIContext().getPromptAction().showToast({ message: 'device unselected' });
    });
  }

  build() {
    Column() {
      CollaborationDevicePicker({
        controller: this.controller, attribute: {
          abilityName: 'Hopping test',
          abilityDesc: 'Hopping test control',
          abilityIcon: $r('sys.media.ohos_app_icon'),
          businessDesc: 'Hop to'
        }
      });
    }.width('100%').alignItems(HorizontalAlign.Center);
  }
}
```

| **Figure 1** Device in idle state | **Figure 2** Device in success state |
| --- | --- |
| In the following figure, my phone is in idle state. Tapping it will trigger the **deviceSelected** event. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/HM4UuyedT-ic2IaFiDdg0Q/en-us_image_0000002800112004.png?HW-CC-KV=V1&HW-CC-Date=20261205T130603Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7C78BA982F118F002D89C4D4241459EB9EF4D2738ABD3C8FF51E93ECE69DE9B) | In the following figure, my phone is in the success state. Tapping it will trigger the **deviceUnselected** event. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/e6pF2xDaT9uPamuTeq8uFA/en-us_image_0000002828551893.png?HW-CC-KV=V1&HW-CC-Date=20261205T130603Z&HW-CC-Expire=31536000000&HW-CC-Sign=41A49E192A9ABC3E91541DA6FCA82033188814B6AD79DE06FA8B5013E8A7CD3D) |

#### off('deviceSelected' | 'deviceUnselected' | 'selectedDeviceOffline')

off(event: DeviceEvent, callback?: Callback<distributedDeviceManager.DeviceBasicInfo>): void

Unregisters callbacks for device-related events. Currently, the following events are supported: device selection, selection cancellation of a device, and go-offline of a selected device.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.DevicePicker

**Since:** 4.0.0(10)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [DeviceEvent](#deviceevent) | Yes | Device-related event, which can be device selection, selection cancellation of a device, or go-offline of a selected device. |
| callback | Callback<[distributedDeviceManager.DeviceBasicInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributeddevicemanager#devicebasicinfo)> | No | Device information of the specified event. It corresponds to the [on('deviceSelected' \| 'deviceUnselected' \| 'selectedDeviceOffline')](#ondeviceselected--deviceunselected--selecteddeviceoffline) API and can be canceled at the position where the device event does not need to be listened for. For example, if the **on** API is called for event registration when the **aboutToAppear()** method is implemented, the **off** API can be called when the **aboutToDisappear()** method is implemented to cancel the registration. |

**Example:**

```
import { common } from '@kit.AbilityKit';
import { CollaborationDevicePicker, devicePicker } from '@kit.ServiceCollaborationKit';

@Entry
@Component
struct CustomControls {
  // Create a device selection controller.
  controller: devicePicker.DevicePickerController = devicePicker.createDevicePickerController();
  // Obtain the context of the ability.
  context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;

  aboutToDisappear() {
    // Unregister the device selection event.
    this.controller.off('deviceSelected', () => {
      this.getUIContext().getPromptAction().showToast({ message: 'off device selected' });
    });

    // Unregister the device selection cancellation event.
    this.controller.off('deviceUnselected', () => {
      this.getUIContext().getPromptAction().showToast({ message: 'device unselected' });
    });
  }

  build() {
    Column() {
      CollaborationDevicePicker({
        controller: this.controller, attribute: {
          abilityName: 'Hopping test',
          abilityDesc: 'Hopping test control',
          abilityIcon: $r('sys.media.ohos_app_icon'),
          businessDesc: 'Hop to'
        }
      });
    }.width('100%').alignItems(HorizontalAlign.Center)
  }
}
```

#### updateState

updateState(networkId: string, state: BusinessState, desc?: ResourceStr): void

Updates the service status of a device. The updated status will be displayed on the device selection panel. When a service fails, the failure description can be passed and displayed together with the status.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.DevicePicker

**Since:** 4.0.0(10)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| networkId | string | Yes | Network ID of a device. |
| state | [BusinessState](#businessstate) | Yes | Service status, which can be **IDLE**, **SUCCESSFUL**, or **FAILED**. |
| desc | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Description of a service failure. This parameter can be passed when a service fails and will be displayed under the specified device name. The length ranges from 1 to 128 characters. |

**Example:**

```
import { common, Want } from '@kit.AbilityKit';
import { CollaborationDevicePicker, devicePicker } from '@kit.ServiceCollaborationKit';
import { distributedDeviceManager } from '@kit.DistributedServiceKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

@Entry
@Component
struct CustomControls {
  // Create a device selection controller.
  controller: devicePicker.DevicePickerController = devicePicker.createDevicePickerController();
  // Obtain the context of the ability.
  context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  abilityId: number = 0;

  aboutToAppear() {
    // Register the device selection event.
    this.controller.on('deviceSelected', (device: distributedDeviceManager.DeviceBasicInfo) => {
      let want: Want = {
        // Obtain the device ID through device.
        deviceId: device.networkId,
        // The values of bundleName and abilityName specified here are only examples. The bundleName and abilityName that actually exist on the remote device shall be passed to start the specified service.
        bundleName: 'com.example.myapplication',
        abilityName: 'ExtensionAbility'
      };
      this.getUIContext().getPromptAction().showToast({ message: 'device selected' });
      this.context.startAbility(want).then(() => {
        hilog.info(0x0000, 'testTag', '%{public}s', 'Succeeded in starting Ability');
        // Update the device status.
        this.controller.updateState(device.networkId, devicePicker.BusinessState.SUCCESSFUL);
      }).catch(() => {
        hilog.error(0x0000, 'testTag', '%{public}s', 'Failed to startAbility');
        // Update the device status and add the failure cause which will be displayed below the device name.
        this.controller.updateState(device.networkId, devicePicker.BusinessState.FAILED, 'the remote device is busy');
      });
    })

    // Register the device selection cancellation event.
    this.controller.on('deviceUnselected', () => {
      this.getUIContext().getPromptAction().showToast({ message: 'device unselected' });
    });
  }

  build() {
    Column() {
      CollaborationDevicePicker({
        controller: this.controller, attribute: {
          abilityName: 'Hopping test',
          abilityDesc: 'Hopping test control',
          abilityIcon: $r('sys.media.ohos_app_icon'),
          businessDesc: 'Hop to'
        }
      });
    }.width('100%').alignItems(HorizontalAlign.Center);
  }
}
```

| **Figure 3** Device hopping process | **Figure 4** Successful device hopping | **Figure 5** Hopping failed | **Figure 6** Application description |
| --- | --- | --- | --- |
| In the following figure, my phone is in the hopping process. The hopping animation is displayed on the right of the device name. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/9rOrnkQpTUiI7IgzmUZq_Q/en-us_image_0000002828671829.png?HW-CC-KV=V1&HW-CC-Date=20261205T130603Z&HW-CC-Expire=31536000000&HW-CC-Sign=764ACE242EBBFDC380AF4ED3A3D18302D822FCC1653A866393A2D785994858EA) | In the following figure, hopping is successful for my phone. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/7jTqbRzlQ_m7Ser1Nua8vA/en-us_image_0000002800271942.png?HW-CC-KV=V1&HW-CC-Date=20261205T130603Z&HW-CC-Expire=31536000000&HW-CC-Sign=84030708454FDE689B582890966B756D6EB3F0933CE7DBD1E65C9C95DC0B33A1) | In the following figure, hopping fails for my phone because the peer device is busy. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/BvbvYv2ZSbeyUu5bl-OGvA/en-us_image_0000002800112006.png?HW-CC-KV=V1&HW-CC-Date=20261205T130603Z&HW-CC-Expire=31536000000&HW-CC-Sign=91C4CB31ADA3B5F99ADC198E37148C7018902F8202B1D47E43A124669CE5F140) | The app information, which includes the app icon, app name, and app description, is displayed at the top of the device selection panel. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/H-2HPU4QQLaK0_e-gkLscQ/en-us_image_0000002828551895.png?HW-CC-KV=V1&HW-CC-Date=20261205T130603Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E02D44511731240CA09409CEA745F84633B2EEA046E2C49D2714ADF698843A1) |

#### release

release(): void

Releases the device selection controller. This method corresponds to the [createDevicePickerController](#createdevicepickercontroller) method.

When an app does not need the device selection controller, **release()** can be called to release the controller. For example, a controller is created through [createDevicePickerController](#createdevicepickercontroller) when the **onCreate()** method is implemented, and **release()** can be called when the **onDestroy()** method is implemented to release the controller.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.DevicePicker

**Since:** 4.0.0(10)

**Example:**

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { UIAbility } from '@kit.AbilityKit';
import { devicePicker } from '@kit.ServiceCollaborationKit';

export default class EntryAbility extends UIAbility {
  // Create a device selection controller.
  controller: devicePicker.DevicePickerController = devicePicker.createDevicePickerController();

  onCreate() {
    hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onCreate');
  }

  onDestroy() {
    hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onDestroy');
    // Release the device selection controller.
    this.controller.release();
  }
}
```

#### DevicePickerAttribute

Attribute class for the device selection controller. The configured information will be displayed in the app information part of the device selection panel. If no attribute is set, the tag information in the ability configuration file of the caller will be used. This attribute is used together with the [CollaborationDevicePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-collaborationdevicepicker) API.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.DevicePicker

**Since:** 4.0.0(10)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| abilityIcon | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Ability icon displayed to users in the app information part on the device selection panel. If this attribute is not set, **icon** in **module.json5** is used by default. |
| abilityName | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Ability name displayed to users in the app information part on the device selection panel. If this attribute is not set, **label** in **module.json5** is used by default. |
| abilityDesc | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Ability description, which is displayed in the app information part on the device selection panel. If this attribute is not set, **description** in **module.json5** is used by default. |
| businessDesc | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Description of a distributed service, for example, **Hop to** for the hopping service, and **Cast to** for the screen casting service. If this attribute is not set, **Hop to** is displayed by default. |

#### BusinessState

Enumerates service statuses.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.DevicePicker

**Since:** 4.0.0(10)

| Name | Value | Description |
| --- | --- | --- |
| IDLE | 0 | Idle. |
| SUCCESSFUL | 1 | Successful. |
| FAILED | 2 | Failed. |
