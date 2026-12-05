---
title: "atomicService (Convergent Scenario-specific APIs)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-atomicservice
fileName: scenario-fusion-atomicservice
lang: en
section: "Guides and API references > API references > Application Services > Scenario Fusion Kit > ArkTS APIs"
updated: "2026-12-02 11:54:55"
---
# atomicService (Convergent Scenario-specific APIs)

This module provides capabilities for obtaining system information and settings and providing the follow component.

**Since:** 5.0.0(12)

#### Modules to Import

```
import { atomicService } from '@kit.ScenarioFusionKit';
```

#### SystemSettingInfo

Provides an object for obtaining system setting attributes.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.AtomicserviceComponent.atomicservice

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| bluetoothEnabled | boolean | No | Yes | Indicates whether the Bluetooth function is enabled. **true**: yes; **false**: no. |
| locationEnabled | boolean | No | Yes | Indicates whether the location function is enabled. **true**: yes; **false**: no. |
| wifiEnabled | boolean | No | Yes | Indicates whether the Wi-Fi function is enabled. **true**: yes; **false**: no. |
| deviceOrientation | string | No | Yes | Current orientation of the device display. The options are **portrait** and **landscape**. |

#### SystemInfo

Provides an object for obtaining system information attributes.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.AtomicserviceComponent.atomicservice

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| brand | string | No | Yes | Device brand. |
| deviceModel | string | No | Yes | Device model. **NOTE** Special characters contained in the return value need to be escaped. |
| screenWidth | number | No | Yes | Screen width, in px. |
| screenHeight | number | No | Yes | Screen height, in px. |
| statusBarHeight | number | No | Yes | Height of the status bar, in px. |
| screenSafeArea | [window.AvoidArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#avoidarea7) | No | Yes | Safe area on the portrait screen. |
| language | string | No | Yes | System language. |
| osFullName | string | No | Yes | OS version. |
| fontSizeSetting | number | No | Yes | Logical pixel density of the display, which is the scaling coefficient between physical pixels and logical pixels. The calculation method is as follows: ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/ObWtn9EvSrafHvAbMfQ-fw/en-us_image_0000002800112384.png?HW-CC-KV=V1&HW-CC-Date=20261205T130641Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4E479BC80100A98D10A66EB73026E597EB6A7C9FFECF0D6D65282718B704DE4) The value is a floating-point number and is restricted by the range of [densityDPI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#display). The value range is [0.5, 4.0]. Generally, the value is **1.0** or **3.0**. The actual value depends on the [densityDPI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#display) provided by the device in use. |
| sdkApiVersion | number | No | Yes | SDK API version. |
| bluetoothEnabled | boolean | No | Yes | Indicates whether the Bluetooth function is enabled. **true**: yes; **false**: no. |
| locationEnabled | boolean | No | Yes | Indicates whether the location function is enabled. **true**: yes; **false**: no. |
| wifiEnabled | boolean | No | Yes | Indicates whether the Wi-Fi function is enabled. **true**: yes; **false**: no. |
| deviceOrientation | string | No | Yes | Current orientation of the device display. The options are **portrait** and **landscape**. |
| theme | [ColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-environment-variables#colormode) | No | Yes | Color mode. The options are as follows: - **ColorMode.LIGHT**: light mode - **ColorMode.DARK**: dark mode |
| windowWidth | number | No | Yes | Available window width, in px. The value must be an integer. |
| windowHeight | number | No | Yes | Available window height, in px. The value must be an integer. |

#### FollowResult

Defines the following result types.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 6.0.1(21).

**System capability:** SystemCapability.AtomicserviceComponent.atomicservice

**Device behavior differences:** This API is supported on phones and tablets. On other devices, it returns error code 801.

**Since:** 6.0.1(21)

| Name | Value | Description |
| --- | --- | --- |
| SUCCESS | 0 | Followed successfully. |
| FAILED | 1 | Following failed. |

#### FollowComponentParams

Obtains the parameters of the follow component.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 6.0.1(21).

**System capability:** SystemCapability.AtomicserviceComponent.atomicservice

**Device behavior differences:** This API is supported on phones and tablets. On other devices, it returns error code 801.

**Since:** 6.0.1(21)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| pubId | string | No | No | Business account ID. Obtain the value from the business account management console on HUAWEI Developers. The value contains 1 to 64 characters. |
| channelId | string | No | Yes | Channel ID. The value contains 0 to 32 characters, which can only be digits or letters. This parameter is used to identify the source channel from which the follow operation is triggered. |
| offset | [Position](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#position) \| [Edges](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edges12) \| [LocalizedEdges](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizededges12) | No | Yes | Component position, which is based on its offset from the screen center point. The unit is vp. Default value: **{ x: 0, y: 300 }** |

#### FollowComponentCallback

Callback API for the follow component. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 6.0.1(21).

**System capability:** SystemCapability.AtomicserviceComponent.atomicservice

**Device behavior differences:** This API is supported on phones and tablets. On other devices, it returns error code 801.

**Since:** 6.0.1(21)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| onFollowComplete | AsyncCallback<[FollowCompleteResult](#followcompleteresult)> | No | No | Callback used to return the result. If the follow operation is successful, **err** is **undefined** and **data** is the **FollowCompleteResult** obtained; otherwise, **err** is an error object. |

#### FollowCompleteResult

Defines the response body of the following result.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 6.0.1(21).

**System capability:** SystemCapability.AtomicserviceComponent.atomicservice

**Since:** 6.0.1(21)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| code | [FollowResult](#followresult) | No | No | Following result. The result is **FollowResult.SUCCESS** if the following is successful and is **FollowResult.FAILED** if the following fails. |

#### SystemInfoType

type SystemInfoType = 'brand' | 'deviceModel' | 'screenWidth' | 'screenHeight' | 'statusBarHeight' | 'screenSafeArea' | 'language' | 'osFullName' | 'fontSizeSetting' | 'sdkApiVersion' | 'bluetoothEnabled' | 'locationEnabled' | 'wifiEnabled' | 'deviceOrientation' | 'theme' | 'windowWidth' | 'windowHeight'

Defines an information setting type.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.AtomicserviceComponent.atomicservice

**Device behavior differences:** This API is supported on phones, tablets, PCs/2-in-1 devices, wearables, TVs, and cars. On other devices, it returns error code 801.

**Since:** 5.0.0(12)

| Type | Description |
| --- | --- |
| 'brand' | Device brand. |
| 'deviceModel' | Device model. |
| 'screenWidth' | Screen width. |
| 'screenHeight' | Screen height. |
| 'statusBarHeight' | Height of the status bar. |
| 'screenSafeArea' | Safe area on the portrait screen. |
| 'language' | System language. |
| 'osFullName' | OS version. |
| 'fontSizeSetting' | Logical pixel density of the display, which is the scaling coefficient between physical pixels and logical pixels. The calculation method is as follows: ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/F4VQBCGBQzWzRIN9mpC57g/en-us_image_0000002828552277.png?HW-CC-KV=V1&HW-CC-Date=20261205T130641Z&HW-CC-Expire=31536000000&HW-CC-Sign=66EBA6F4E68EAD0B091DF38E2C1E7067235A36B6D13F16D58575A465566F3100) The value is a floating-point number and is restricted by the range of [densityDPI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#display). The value range is [0.5, 4.0]. Generally, the value is **1.0** or **3.0**. The actual value depends on the [densityDPI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#display) provided by the device in use. |
| 'sdkApiVersion' | SDK API version. |
| 'bluetoothEnabled' | Indicates whether the Bluetooth function is enabled. |
| 'locationEnabled' | Indicates whether the location function is enabled. |
| 'wifiEnabled' | Indicates whether the Wi-Fi function is enabled. |
| 'deviceOrientation' | Current orientation of the device display. |
| 'theme' | System color mode. |
| 'windowWidth' | Available window width. |
| 'windowHeight' | Available window height. |

#### SystemSettingType

type SystemSettingType = 'bluetoothEnabled' | 'locationEnabled' | 'wifiEnabled' | 'deviceOrientation'

Defines a system setting type.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.AtomicserviceComponent.atomicservice

**Device behavior differences:** This API is supported on phones, tablets, PCs/2-in-1 devices, wearables, TVs, and cars. On other devices, it returns error code 801.

**Since:** 5.0.0(12)

| Type | Description |
| --- | --- |
| 'bluetoothEnabled' | Indicates whether the Bluetooth function is enabled. |
| 'locationEnabled' | Indicates whether the location function is enabled. |
| 'wifiEnabled' | Indicates whether the Wi-Fi function is enabled. |
| 'deviceOrientation' | Current orientation of the device display. |

#### getSystemInfoSync

getSystemInfoSync(properties?: Array<SystemInfoType>): SystemInfo

Obtains system information including the device, network, screen, language, and color mode information.

When the **getSystemInfoSync** API is called in multi-thread mode, do not obtain **theme**, **windowWidth**, **windowHeight**, **statusBarHeight**, and **screenSafeArea**. Otherwise, a null pointer exception may occur, leading to an abnormal termination of the program.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.AtomicserviceComponent.atomicservice

**Device behavior differences:** This API is supported on phones, tablets, PCs/2-in-1 devices, wearables, TVs, and cars. On other devices, it returns error code 801.

**Since:** 5.0.0(12)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| properties | Array<[SystemInfoType](#systeminfotype)> | No | Request object for obtaining system information including the device, network, screen, language, and color mode information. **NOTE** - The Wi-Fi permission and Bluetooth permission are not required for version 5.0.1(13) and later. - To obtain Wi-Fi information, the permission **ohos.permission.GET_WIFI_INFO** is required. - To obtain the Bluetooth function status, the permission **ohos.permission.ACCESS_BLUETOOTH** is required. - To obtain the user program access control permission, please refer to [app access control details](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestpermissionsfromuser9). |

**Returns**

| Type | Description |
| --- | --- |
| [SystemInfo](#systeminfo) | Returned [SystemInfo](#systeminfo) object. **NOTE** Currently, the **getSystemInfoSync** API cannot be called to obtain the **windowWidth**, **windowHeight**, **statusBarHeight**, and **screenSafeArea** attributes. To obtain them, call the [getSystemInfo](#getsysteminfo) API instead. |

**Example:**

```
import { atomicService } from '@kit.ScenarioFusionKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

let stateArray: Array<atomicService.SystemInfoType> =
  ['brand', 'deviceModel', 'screenWidth', 'screenHeight', 'language', 'osFullName', 'fontSizeSetting',
    'sdkApiVersion', 'bluetoothEnabled', 'wifiEnabled', 'locationEnabled', 'deviceOrientation', 'theme'];
try {
  let data = atomicService.getSystemInfoSync(stateArray);
  hilog.info(0x0000, 'testTag', 'succeeded in getting system info');
  // These parameters are not in use in this case. You need to implement the parameter processing logic based on your needs.
  let brand: string | undefined = data.brand;
  let deviceModel: string | undefined = data.deviceModel;
  let screenWidth: number | undefined = data.screenWidth;
  let screenHeight: number | undefined = data.screenHeight;
  let language: string | undefined = data.language;
  let osFullName: string | undefined = data.osFullName;
  let fontSizeSetting: number | undefined = data.fontSizeSetting;
  let sdkApiVersion: number | undefined = data.sdkApiVersion;
  let bluetoothEnabled: boolean | undefined = data.bluetoothEnabled;
  let wifiEnabled: boolean | undefined = data.wifiEnabled;
  let locationEnabled: boolean | undefined = data.locationEnabled;
  let deviceOrientation: string | undefined = data.deviceOrientation;
  let theme: ColorMode | undefined = data.theme;
} catch (error) {
  hilog.error(0x0000, 'testTag', 'Failed to get system info, failReason: %{public}d %{public}s', error.code, error.message);
}
```

#### getSystemInfo

getSystemInfo(properties?: Array<SystemInfoType>): Promise<SystemInfo>

Returns system information including the device, network, screen, language, and color mode information asynchronously through a promise.

When the **getSystemInfo** API is called in multi-thread mode, do not obtain **theme**, **windowWidth**, **windowHeight**, **statusBarHeight**, and **screenSafeArea**. Otherwise, a null pointer exception may occur, leading to an abnormal termination of the program.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.AtomicserviceComponent.atomicservice

**Device behavior differences:** This API is supported on phones, tablets, PCs/2-in-1 devices, wearables, TVs, and cars. On other devices, it returns error code 801.

**Since:** 5.0.0(12)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| properties | Array<[SystemInfoType](#systeminfotype)> | No | Request object for obtaining system information including the device, network, screen, language, and color mode information. **NOTE** - The Wi-Fi permission and Bluetooth permission are not required for version 5.0.1(13) and later. - To obtain Wi-Fi information, the permission **ohos.permission.GET_WIFI_INFO** is required. - To obtain the Bluetooth function status, the permission **ohos.permission.ACCESS_BLUETOOTH** is required. - To obtain the user program access control permission, please refer to [app access control details](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestpermissionsfromuser9). |

**Returns**

| Type | Description |
| --- | --- |
| Promise<[SystemInfo](#systeminfo)> | Promise used to return the [SystemInfo](#systeminfo) object obtained. |

**Example:**

```
import { atomicService } from '@kit.ScenarioFusionKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { window } from '@kit.ArkUI';

let stateArray: Array<atomicService.SystemInfoType> =
  ['brand', 'deviceModel', 'screenWidth', 'screenHeight', 'statusBarHeight', 'screenSafeArea', 'language', 'osFullName',
    'fontSizeSetting', 'sdkApiVersion', 'bluetoothEnabled', 'wifiEnabled', 'locationEnabled', 'deviceOrientation',
    'theme', 'windowWidth', 'windowHeight'];

atomicService.getSystemInfo(stateArray).then((data: atomicService.SystemInfo) => {
  hilog.info(0x0000, 'testTag', 'succeeded in getting system info asynchronously');
  // These parameters are not in use in this case. You need to implement the parameter processing logic based on your needs.
  let brand: string | undefined = data.brand;
  let deviceModel: string | undefined = data.deviceModel;
  let screenWidth: number | undefined = data.screenWidth;
  let screenHeight: number | undefined = data.screenHeight;
  let statusBarHeight: number | undefined = data.statusBarHeight;
  let screenSafeArea: window.AvoidArea | undefined = data.screenSafeArea;
  let language: string | undefined = data.language;
  let osFullName: string | undefined = data.osFullName;
  let fontSizeSetting: number | undefined = data.fontSizeSetting;
  let sdkApiVersion: number | undefined = data.sdkApiVersion;
  let bluetoothEnabled: boolean | undefined = data.bluetoothEnabled;
  let wifiEnabled: boolean | undefined = data.wifiEnabled;
  let locationEnabled: boolean | undefined = data.locationEnabled;
  let deviceOrientation: string | undefined = data.deviceOrientation;
  let theme: ColorMode | undefined = data.theme;
  let windowWidth: number | undefined = data.windowWidth;
  let windowHeight: number | undefined = data.windowHeight;
}).catch((error: BusinessError) => {
  hilog.error(0x0000, 'testTag', 'Failed to get system info asynchronously. Promise error: %{public}d %{public}s', error.code, error.message);
});
```

#### getSystemSetting

getSystemSetting(properties?: Array<SystemSettingType>): SystemSettingInfo

Obtains system information, including Bluetooth, location, Wi-Fi, and device orientation information.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.AtomicserviceComponent.atomicservice

**Device behavior differences:** This API is supported on phones, tablets, PCs/2-in-1 devices, wearables, TVs, and cars. On other devices, it returns error code 801.

**Since:** 5.0.0(12)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| properties | Array<[SystemSettingType](#systemsettingtype)> | No | Request object for obtaining system information including the Bluetooth, location, Wi-Fi, and device orientation information. **NOTE** - The Wi-Fi permission and Bluetooth permission are not required for version 5.0.1(13) and later. - To obtain Wi-Fi information, the permission **ohos.permission.GET_WIFI_INFO** is required. - To obtain the Bluetooth function status, the permission **ohos.permission.ACCESS_BLUETOOTH** is required. - To obtain the user program access control permission, please refer to [app access control details](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestpermissionsfromuser9). |

**Returns**

| Type | Description |
| --- | --- |
| [SystemSettingInfo](#systemsettinginfo) | Returned [SystemSettingInfo](#systemsettinginfo) object. |

**Example:**

```
import { atomicService } from '@kit.ScenarioFusionKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

let stateArray: Array<atomicService.SystemSettingType> =
  ['bluetoothEnabled', 'locationEnabled', 'deviceOrientation', 'wifiEnabled'];
try {
  let data = atomicService.getSystemSetting(stateArray);
  hilog.info(0x0000, 'testTag', 'succeeded in getting system setting info');
  // These parameters are not in use in this case. You need to implement the parameter processing logic based on your needs.
  let bluetoothEnabled: boolean | undefined = data.bluetoothEnabled;
  let locationEnabled: boolean | undefined = data.locationEnabled;
  let deviceOrientation: string | undefined = data.deviceOrientation;
  let wifiEnabled: boolean | undefined = data.wifiEnabled;
} catch (error) {
  hilog.error(0x0001, 'testTag', 'Failed to get system setting info, failReason: %{public}d %{public}s', error.code, error.message);
}
```

#### showFollowComponent

showFollowComponent(ctx: UIContext, params: FollowComponentParams, callback: FollowComponentCallback): Promise<void>

Displays the follow component. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 6.0.1(21).

**System capability:** SystemCapability.AtomicserviceComponent.atomicservice

**Device behavior differences:** This API is supported on phones and tablets. On other devices, it returns error code 801.

**Since:** 6.0.1(21)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| ctx | [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-api#uicontext) | Yes | **UIContext** instance. |
| params | [FollowComponentParams](#followcomponentparams) | Yes | Parameters of the follow component. |
| callback | [FollowComponentCallback](#followcomponentcallback) | Yes | Callback function, which returns the following result. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the following error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-scenario-fusion-arkts-api).

| ID | Error Message |
| --- | --- |
| [801](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section801-api-not-supported) | Capability not supported. Failed to call the API due to limited device capabilities. |
| [1009601001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-scenario-fusion-arkts-api#section1009601001-invalid-business-account-id) | Invalid service account id. |
| [1009601002](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-scenario-fusion-arkts-api#section1009601002-user-has-not-signed-in-to-huawei-id) | The user has not logged in with HUAWEI ID. |
| [1009601003](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-scenario-fusion-arkts-api#section1009601003-request-failed-to-be-sent-to-business-touch-cloud) | Request server failed. |
| [1009601004](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-scenario-fusion-arkts-api#section1009601004-unable-to-connect-to-the-network) | Network connection error. |
| [1009601005](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-scenario-fusion-arkts-api#section1009601005-other-exception) | Other error. |

**Example:**

```
import { atomicService } from '@kit.ScenarioFusionKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  aboutToAppear(): void {
    // One-tap follow component.
    // pubId: business account ID. The following uses the business account ID of Huawei's official assistant as an example.
    const pubId: string = '0cca1c645526449fb89d4a83e3bc25df';
    // channelId: channel ID. The value contains a maximum of 32 characters and can contain only digits and letters. offset: coordinates of the follow component.
    const params: atomicService.FollowComponentParams =
      { pubId: pubId, channelId: '', offset: { x: 0, y: 300 } };
    // Callback triggered when the follow button is tapped.
    const callbacks: atomicService.FollowComponentCallback = {
      onFollowComplete: (err, result) => {
        if (err) {
          // Error processing.
          hilog.error(0x0000, 'testTag', 'Failed to get the FollowCompleteResult, error: %{public}d %{public}s', err.code, err.message);
          return;
        }
        hilog.info(0x0000, 'testTag', 'follow result: %{public}d', result.code);
        if (result.code === atomicService.FollowResult.SUCCESS) {
          hilog.info(0x0000, 'testTag', 'follow succeeded handle');
        } else {
          hilog.info(0x0000, 'testTag', 'follow failed handle');
        }
      }
    };
    // Display the follow component.
    atomicService.showFollowComponent(this.getUIContext(), params, callbacks).catch((error: BusinessError<void>) => {
      hilog.error(0x0000, 'testTag', 'Failed to show the Follow Component, failReason: %{public}d %{public}s', error.code,
        error.message);
    });
  }

  build() {
    // Implement the logic.
  }
}
```
