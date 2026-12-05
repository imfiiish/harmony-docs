---
title: "updateManager (Update)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-updatemanager
fileName: store-updatemanager
lang: en
section: "Guides and API references > API references > Application Services > AppGallery Kit > ArkTS APIs"
updated: "2026-12-02 11:55:03"
---
# updateManager (Update)

This module provides the new version detection and update functions.

Exceptions need to be captured when an API is called.

**Since:** 5.0.0(12)

#### Modules to Import

```
import { updateManager } from '@kit.AppGalleryKit';
```

#### UpdateAvailableCode

Enumerated detection result codes.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API is available for atomic services since version 6.0.0(20).

**System capability:** SystemCapability.AppGalleryService.Distribution.Update

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| LATER_VERSION_NOT_EXIST | 0 | No new version exists. |
| LATER_VERSION_EXIST | 1 | A new version exists. |

#### ShowUpdateResultCode

Enumerated result codes of displaying an update pop-up.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.AppGalleryService.Distribution.Update

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| SHOW_DIALOG_SUCCESS | 0 | An update pop-up is successfully displayed. |
| SHOW_DIALOG_FAILURE | 1 | Failed to display an update pop-up. |

#### CheckUpdateResult

Result of calling the API that checks whether an update is available.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API is available for atomic services since version 6.0.0(20).

**System capability:** SystemCapability.AppGalleryService.Distribution.Update

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| updateAvailable | [UpdateAvailableCode](#updateavailablecode) | Yes | No | Check result. |
| versionName | string | Yes | Yes | Version name, for example, **1.0.0.1**. **Since:** 6.0.0(20) **Note:** This parameter is available only for atomic services. For apps, **undefined** will be returned. |
| versionCode | number | Yes | Yes | Version number, for example, **1001**. **Since:** 6.0.0(20) **Note:** This parameter is available only for atomic services. For apps, **undefined** will be returned. |

#### RequestErrorCode

Enumerated result codes of the atomic service update detection API.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API is available for atomic services since version 6.0.0(20).

**System capability:** SystemCapability.AppGalleryService.Distribution.Update

**Since:** 6.0.0(20)

| Name | Value | Description |
| --- | --- | --- |
| NO_UPGRADE | 0 | No latest version is available. |
| NEED_UPGRADE | 1 | The latest version is available. |
| DOWNLOADED | 2 | Download completed. |

#### UpdateSessionState

Callback results from the atomic service update detection API.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API is available for atomic services since version 6.0.0(20).

**System capability:** SystemCapability.AppGalleryService.Distribution.Update

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| code | [RequestErrorCode](#requesterrorcode) | Yes | No | Result code. |
| checkUpdateResult | [CheckUpdateResult](#checkupdateresult) | Yes | Yes | Check result. **Note:** This parameter is not empty only when the value of **RequestErrorCode** is **NEED_UPGRADE** or **NO_UPGRADE**. |

#### updateManager.checkAppUpdate

checkAppUpdate(context: common.UIAbilityContext): Promise<CheckUpdateResult>

Checks whether there is any update. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.AppGalleryService.Distribution.Update

**Device behavior differences:** For versions earlier than 5.1.1(19), this API can be called on phones, tablets, and PCs/2-in-1 devices. For other device types, the value of **updateAvailable** in **CheckUpdateResult** returned by this API is always **LATER_VERSION_NOT_EXIST**, and the app update status cannot be checked. For 5.1.1(19), this API can be called on phones, tablets, PCs/2-in-1 devices, and TVs. For other device types, the value of **updateAvailable** in **CheckUpdateResult** returned by this API is always **LATER_VERSION_NOT_EXIST**, and the app update status cannot be checked. For 6.0.0(20) and later versions, this API can be called on phones, tablets, PCs/2-in-1 devices, TVs, and wearables.

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) | Yes | Context of the app that calls the API. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<[CheckUpdateResult](#checkupdateresult)> | Promise used to return the update detection result. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-appgallery).

| Error Code | Error Message |
| --- | --- |
| 401 | Parameter error. |
| 1009400001 | SA connect error. |
| 1009400002 | Request to service error. |
| 1009400003 | Network error. |
| 1009400004 | The application is not in the foreground. |
| 1009400005 | Not agreeing to the privacy agreement. |
| 1009400006 | Time limited. |
| 1009400007 | Other error. |

**Example:**

```
import { updateManager } from '@kit.AppGalleryKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { common } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  @State message: string = 'checkAppUpdate test'

  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
          .onClick(() => {
            try {
              // Check whether there is an update and return the result.
              updateManager.checkAppUpdate(this.getUIContext().getHostContext() as common.UIAbilityContext)
                .then((checkResult: updateManager.CheckUpdateResult) => {
                  hilog.info(0, 'TAG', "Succeeded in checking Result updateAvailable:" + checkResult.updateAvailable);
                }).catch((error: BusinessError) => {
                hilog.error(0, 'TAG', `checkAppUpdate onError.code is ${error.code}, message is ${error.message}`);
              });
            } catch (error) {
              hilog.error(0, 'TAG', `checkAppUpdate onError.code is ${error.code}, message is ${error.message}`);
            }
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

#### updateManager.showUpdateDialog

showUpdateDialog(context: common.UIAbilityContext): Promise<ShowUpdateResultCode>

Displays an update pop-up. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.AppGalleryService.Distribution.Update

**Device behavior differences:** For versions earlier than 5.1.1(19), this API can be called on phones, tablets, and PCs/2-in-1 devices. For other device types, the value of **ShowUpdateResultCode** returned by this API is always **SHOW_DIALOG_FAILURE**, and the app update pop-up cannot be displayed. For 5.1.1(19), this API can be called on phones, tablets, PCs/2-in-1 devices, and TVs. For other device types, the value of **ShowUpdateResultCode** returned by this API is always **SHOW_DIALOG_FAILURE**, and the app update pop-up cannot be displayed. For 6.0.0(20) and later versions, this API can be called on phones, tablets, PCs/2-in-1 devices, TVs, and wearables.

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) | Yes | Context of the app that calls the API. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<[ShowUpdateResultCode](#showupdateresultcode)> | Promise used to return the result of the user operation in the update pop-up. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-appgallery).

| Error Code | Error Message |
| --- | --- |
| 401 | Parameter error. |
| 1009400001 | SA connection error. |
| 1009400002 | Request to service error. |
| 1009400004 | The application is not in the foreground. |
| 1009400005 | Not agreeing to the privacy agreement. |
| 1009400007 | Other error. |

**Example:**

```
import { updateManager } from '@kit.AppGalleryKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { common } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  @State message: string = 'showUpdateDialog test'

  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
          .onClick(() => {
            try {
              // Display the update pop-up and return the result of the user operation in the update pop-up.
              updateManager.showUpdateDialog(this.getUIContext().getHostContext() as common.UIAbilityContext)
                .then((resultCode: updateManager.ShowUpdateResultCode) => {
                  hilog.info(0, 'TAG', "Succeeded in showing UpdateDialog resultCode:" + resultCode);
                })
                .catch((error: BusinessError) => {
                  hilog.error(0, 'TAG', `showUpdateDialog onError.code is ${error.code}, message is ${error.message}`);
                });
            } catch (error) {
              hilog.error(0, 'TAG', `showUpdateDialog onError.code is ${error.code}, message is ${error.message}`);
            }
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

#### updateManager.on('updateChange')

on(type: 'updateChange', callback: Callback<UpdateSessionState>, timeout?: number): void

Registers a listener for the atomic service update detection API. The detection result will be returned through a callback.

For the same device, this API can be called up to six times a day and at most once every 30 minutes by an atomic service.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API is available for atomic services since version 6.0.0(20).

**System capability:** SystemCapability.AppGalleryService.Distribution.Update

**Since:** 6.0.0(20)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | The value is always **updateChange**. |
| callback | Callback<[UpdateSessionState](#updatesessionstate)> | Yes | Callback used to return the result. |
| timeout | number | No | Maximum listening duration supported by the registered listener, in seconds. The value is an integer less than or equal to 20. If no value is passed, the default value **20** will be used. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-appgallery).

| Error Code | Error Message |
| --- | --- |
| 1009400001 | SA connection error. |
| 1009400002 | Request to service error. |
| 1009400007 | Other error. |
| 1009400008 | The number of parameters for the on API is incorrect. |
| 1009400009 | The type parameter for the on API is invalid. |
| 1009400010 | The callback parameter for the on API is invalid. |
| 1009400011 | The timeout parameter for the on API is invalid. |

**Example:**

```
import { updateManager } from '@kit.AppGalleryKit';
import { abilityManager, common } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

@Entry
@Component
struct Index {
  @State message: string = 'on'

  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
          .onClick(() => this.callOn)
      }
      .width('100%')
    }
    .height('100%')
  }

  private callOn() {
    // Register a listener for the atomic service update detection API. The detection result will be returned through a callback.
    let callback = (state: updateManager.UpdateSessionState) => {
      if (state.code === updateManager.RequestErrorCode.NO_UPGRADE) {
        hilog.info (0, 'TAG', `on success, no need update`);
        updateManager.off('updateChange');
      } else if (state.code === updateManager.RequestErrorCode.NEED_UPGRADE) {
        hilog.info (0, 'TAG', `on success, need update`);
      } else if (state.code === updateManager.RequestErrorCode.DOWNLOADED) {
        hilog.info (0, 'TAG', `on success, need update and download success`);
        updateManager.off('updateChange');
        abilityManager.restartSelfAtomicService(this.getUIContext().getHostContext() as common.Context);
      }
    };
    try {
      // Register a listener for the atomic service update detection API.
      updateManager.on('updateChange', callback, 20);
    } catch (error) {
      hilog.error(0, 'TAG', `on Error.code is ${error.code}, message is ${error.message}`);
    }
  }
}
```

#### updateManager.off('updateChange')

off(type: 'updateChange', callback?: Callback<UpdateSessionState>): void

Unregisters the listener for the atomic service update detection API.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API is available for atomic services since version 6.0.0(20).

**System capability:** SystemCapability.AppGalleryService.Distribution.Update

**Since:** 6.0.0(20)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | The value is always **updateChange**. |
| callback | Callback<[UpdateSessionState](#updatesessionstate)> | No | Callback used to return the result. If this parameter is left empty, all listeners of the current app will be unregistered. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-appgallery).

| Error Code | Error Message |
| --- | --- |
| 1009400001 | SA connection error. |
| 1009400002 | Request to service error. |
| 1009400007 | Other error. |
| 1009400012 | The number of parameters for the off API is incorrect. |
| 1009400013 | The type parameter for the off API is invalid. |
| 1009400014 | The callback parameter for the off API is invalid. |

**Example:**

```
import { updateManager } from '@kit.AppGalleryKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

@Entry
@Component
struct Index {
  @State message: string = 'off'

  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
          .onClick(() => this.Off)
      }
      .width('100%')
    }
    .height('100%')
  }

  private Off() {

    try {
      // Unregister the listener.
      updateManager.off('updateChange');
    } catch (error) {
      hilog.error(0, 'TAG', `off onError.code is ${error.code}, message is ${error.message}`);
    }
  }
}
```
