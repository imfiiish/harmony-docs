---
title: "realNameService (Real-Name Service)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-realnameservice
fileName: payment-realnameservice
lang: en
section: "Guides and API references > API references > Application Services > Payment Kit > ArkTS API"
updated: "2026-12-02 11:54:56"
---
# realNameService (Real-Name Service)

This module provides APIs for the real-name service, including APIs for real-name verification, real-name authorization, and facial verification.

**Model restriction:** APIs of this module can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.1.1(19).

**System capability:** SystemCapability.Payment.RealNameService

**Since:** 5.1.1(19)

#### Modules to Import

```
import { realNameService } from '@kit.PaymentKit';
```

#### startRealNameVerification

startRealNameVerification(context: common.UIAbilityContext | common.UIExtensionContext, preVerifyId: string): Promise<string>

Provides real-name verification. This API starts the real-name verification component and uses a promise to return the verification result. Before calling this API, ensure that the network is connected.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.1.1(19).

**System capability:** SystemCapability.Payment.RealNameService

**Since:** 5.1.1(19)

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| context | common.[UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) \| common.[UIExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiextensioncontext) | Yes | UIAbility context. |
| preVerifyId | string | Yes | Pre-verification ID. For details, see [Real-Name Pre-verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-verification-preverify). |

**Returns**

| Type | Description |
| --- | --- |
| Promise<string> | Promise used to return the real-name verification ID used in [Real-Name Verification Result Query](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-verification-result). |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-payment).

| ID | Error Message |
| --- | --- |
| 801 | Capability not supported. Failed to call the API due to limited device capabilities. |
| 1020100000 | The application does not have the required capability. |
| 1020100001 | The user did not accept the agreement. |
| 1020100002 | The user canceled the operation. |
| 1020100003 | The pre-verify ID is invalid. |
| 1020100004 | The network is unavailable. |
| 1020100005 | System internal error. |
| 1020100008 | The app ID does not match. |
| 1020100009 | The user ID does not match. |

**Example**

For details about how to obtain the context in the example, see [Obtaining the Context of UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-usage#obtaining-the-context-of-uiability).

```
import { realNameService } from '@kit.PaymentKit';
import { common } from '@kit.AbilityKit';

@Entry
@Component
struct Index {
  context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  requestStartRealNameVerificationPromise() {
    // Use the actual pre-verification ID (preVerifyId) of the developer.
    let preVerifyId = 'your_pre_verify_id';
    realNameService.startRealNameVerification(this.context, preVerifyId)
      .then((verifyResultId: string) => {
        // Verification is successful.
        console.info(`succeeded in verifying, verifyResultId: ${verifyResultId}`);
      })
  }

  build() {
    Column() {
      Button('requestStartRealNameVerificationPromise')
        .type(ButtonType.Capsule)
        .width('50%')
        .margin(20)
        .onClick(() => {
          this.requestStartRealNameVerificationPromise();
        });
    }
    .width('100%')
    .height('100%')
  }
}
```

#### startRealNameAuth

startRealNameAuth(context: common.UIAbilityContext | common.UIExtensionContext): Promise<string>

Provides real-name authorization. This API starts the real-name authorization component and uses a promise to return the authorization result. Before calling this API, ensure that the network is connected.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.1.1(19).

**System capability:** SystemCapability.Payment.RealNameService

**Since:** 5.1.1(19)

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| context | common.[UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) \| common.[UIExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiextensioncontext) | Yes | UIAbility context. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<string> | Promise used to return the real-name authorization ID used in [Real-Name Authorization Result Query](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-auth-result). |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-payment).

| ID | Error Message |
| --- | --- |
| 801 | Capability not supported. Failed to call the API due to limited device capabilities. |
| 1020100000 | The application does not have the required capability. |
| 1020100001 | The user did not accept the agreement. |
| 1020100002 | The user canceled the operation. |
| 1020100004 | The network is unavailable. |
| 1020100005 | System internal error. |

**Example**

For details about how to obtain the context in the example, see [Obtaining the Context of UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-usage#obtaining-the-context-of-uiability).

```
import { realNameService } from '@kit.PaymentKit';
import { common } from '@kit.AbilityKit';

@Entry
@Component
struct Index {
  context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  requestStartRealNameAuthPromise() {
    realNameService.startRealNameAuth(this.context)
      .then((realNameAuthId: string) => {
        // Authorization is successful.
        console.info(`succeeded in authorizing, realNameAuthId: ${realNameAuthId}`);
      })
  }

  build() {
    Column() {
      Button('requestStartRealNameAuthPromise')
        .type(ButtonType.Capsule)
        .width('50%')
        .margin(20)
        .onClick(() => {
          this.requestStartRealNameAuthPromise();
        });
    }
    .width('100%')
    .height('100%')
  }
}
```

#### startFaceVerification

startFaceVerification(context: common.UIAbilityContext | common.UIExtensionContext, preVerifyId: string): Promise<string>

Provides facial verification. This API starts the facial verification component and uses a promise to return the verification result. Before calling this API, ensure that the network is connected.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.1.1(19).

**System capability:** SystemCapability.Payment.RealNameService

**Since:** 5.1.1(19)

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| context | common.[UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) \| common.[UIExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiextensioncontext) | Yes | UIAbility context. |
| preVerifyId | string | Yes | Pre-verification ID. For details, see [Facial Pre-verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-face-verifactaion-preverify). |

**Returns**

| Type | Description |
| --- | --- |
| Promise<string> | Promise used to return the verification result ID used in [Facial Verification Result Query](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-face-verifactaion-result). |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-payment).

| ID | Error Message |
| --- | --- |
| 801 | Capability not supported. Failed to call the API due to limited device capabilities. |
| 1020100000 | The application does not have the required capability. |
| 1020100001 | The user did not accept the agreement. |
| 1020100002 | The user canceled the operation. |
| 1020100003 | The pre-verify ID is invalid. |
| 1020100004 | The network is unavailable. |
| 1020100005 | System internal error. |
| 1020100006 | The camera permission is not granted. |
| 1020100007 | The liveness detection failed. |
| 1020100008 | The app ID does not match. |
| 1020100009 | The user ID does not match. |

**Example**

For details about how to obtain the context in the example, see [Obtaining the Context of UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-usage#obtaining-the-context-of-uiability).

```
import { realNameService } from '@kit.PaymentKit';
import { common } from '@kit.AbilityKit';

@Entry
@Component
struct Index {
  context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  requestStartFaceVerificationPromise() {
    // Use the actual pre-verification ID (preVerifyId) of the developer.
    let preVerifyId = 'your_pre_verify_id';
    realNameService.startFaceVerification(this.context, preVerifyId)
      .then((verifyResultId:string) => {
        // Facial verification is successful.
        console.info(`succeeded in face verifying, verifyResultId: ${verifyResultId}`);
      });
  }

  build() {
    Column() {
      Button('requestStartFaceVerificationPromise')
        .type(ButtonType.Capsule)
        .width('50%')
        .margin(20)
        .onClick(() => {
          this.requestStartFaceVerificationPromise();
        })
    }
    .width('100%')
    .height('100%')
  }
}
```
