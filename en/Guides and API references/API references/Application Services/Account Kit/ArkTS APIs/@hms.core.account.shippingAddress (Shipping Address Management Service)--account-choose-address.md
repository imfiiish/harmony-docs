---
title: "@hms.core.account.shippingAddress (Shipping Address Management Service)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-choose-address
fileName: account-choose-address
lang: en
section: "Guides and API references > API references > Application Services > Account Kit > ArkTS APIs"
updated: "2026-12-02 11:54:58"
---
# @hms.core.account.shippingAddress (Shipping Address Management Service)

#### Module Overview

The **@hms.core.account.shippingAddress** module provides the shipping address management capability of Account Kit. You can use this capability to launch the shipping address selection screen, helping users quickly manage and select shipping addresses. On this screen, users can add, edit, and delete shipping addresses. After a user selects a shipping address, information such as the user's name, mobile number, and detailed address will be returned to your app for further use in relevant service scenarios.

**Since:** 5.0.0(12)

#### Modules to Import

```
import { shippingAddress } from '@kit.AccountKit';
```

#### ShippingAddressErrorCode

Enumerates error codes related to the shipping address management service APIs provided by Account Kit.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.AuthenticationServices.HuaweiID.ShippingAddress

**Since:** 5.0.0(12)

| **Name** | **Value** | **Description** |
| --- | --- | --- |
| INTERNAL_ERROR | [1008100001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1008100001-internal-error) | Internal error. |
| NETWORK_ERROR | [1008100002](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1008100002-network-unavailable) | The network is unavailable. |
| ACCOUNT_NOT_LOGGED_IN | [1008100003](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1008100003-account-not-signed-in) | The user has not signed in with their HUAWEI ID. |
| PACKAGE_FINGERPRINT_CHECK_ERROR | [1008100004](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1008100004-app-certificate-fingerprint-verification-failure) | The certificate fingerprint of the app fails to be verified. |
| PERMISSION_CHECK_ERROR | [1008100005](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1008100005-required-permissions-not-requested) | The app does not have the required permissions. |
| USER_CANCELED | [1008100006](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1008100006-user-exits-shipping-address-management-service-without-completing-current-operation) | The user exits the shipping address management service without completing the current operation. |
| UNSUPPORTED | [1008100007](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1008100007-shipping-address-management-service-unavailable-for-current-huawei-id) | The shipping address management service is unavailable for the HUAWEI ID signed in. |

#### AddressInfo

Defines the shipping address data structure. It is the response type of the [chooseAddress](#chooseaddress) API and includes data such as the user name, mobile number, and detailed address.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.AuthenticationServices.HuaweiID.ShippingAddress

**Since:** 5.0.0(12)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| userName | string | Yes | No | User name. The value contains 2 to 20 characters. |
| mobileNumber | string | Yes | No | Mobile number. The value contains 2 to 20 characters. **NOTE** Currently, only mobile numbers registered in the Chinese mainland are supported. The shipping address supports plaintext mobile numbers in three formats: 183******58, +86183******58, and 0086183******58. The format of the mobile number returned by the API is the same as that entered by the user. |
| telNumber | string | Yes | Yes | Fixed-line phone number. The value contains 1 to 256 characters. If the user has not set any fixed-line phone number, no value will be returned by default. |
| zipCode | string | Yes | Yes | Postal code. The value contains 1 to 256 characters. If the user has not set any postal code, no value will be returned by default. |
| countryCode | string | Yes | No | Country/Region code. The value contains 1 to 256 characters. |
| provinceName | string | Yes | No | Province name. The value contains 1 to 50 characters. |
| cityName | string | Yes | No | City name. The value contains 1 to 50 characters. |
| districtName | string | Yes | No | District name. The value contains 1 to 50 characters. **Note:** Currently, this field is available only in the Chinese mainland. |
| streetName | string | Yes | No | Street name. The value contains 1 to 50 characters. |
| detailedAddress | string | Yes | No | Detailed address. The value contains 1 to 50 characters. |

#### chooseAddress

chooseAddress(context: common.Context): Promise<AddressInfo>

Selects a shipping address. This API returns the user-selected shipping address asynchronously through a promise. You can use this API to obtain a user's shipping address and complete their personal information. Calling this API shows the shipping address selection screen, where users can add, edit, and delete shipping addresses. For details about the shipping address information, please refer to [AddressInfo](#addressinfo). The shipping address selection screen allows users to remain active for an extended period. After a user selects a shipping address, the shipping address information is returned. In other scenarios, for example, if the user closes the screen, an error code is returned.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.AuthenticationServices.HuaweiID.ShippingAddress

**Since:** 5.0.0(12)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context) | Yes | Context. The following contexts are supported for apps: [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) and [UIExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiextensioncontext). Apps cannot use [UIExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiextensioncontext) in non-full-screen components such as sheets, pop-ups, and sub-windows. The following context is supported for atomic services: [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext). |

**Returns**

| Type | Description |
| --- | --- |
| Promise<[AddressInfo](#addressinfo)> | Promise used to return the [AddressInfo](#addressinfo) object, which contains the detailed shipping address information. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit).

| ID | Error Message |
| --- | --- |
| [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types. |
| [1008100001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1008100001-internal-error) | Internal error. |
| [1008100002](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1008100002-network-unavailable) | The network is unavailable. |
| [1008100003](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1008100003-account-not-signed-in) | The user has not signed in with HUAWEI ID. |
| [1008100004](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1008100004-app-certificate-fingerprint-verification-failure) | Failed to check the fingerprint of the app bundle. |
| [1008100005](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1008100005-required-permissions-not-requested) | The app does not have the required permissions. |
| [1008100006](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1008100006-user-exits-shipping-address-management-service-without-completing-current-operation) | The user quits the shipping address management service without finishing. |
| [1008100007](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1008100007-shipping-address-management-service-unavailable-for-current-huawei-id) | The shipping address management service does not support the HUAWEI ID that is already signed in. |

**Example:**

```
import { shippingAddress } from '@kit.AccountKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

// Execute the request.
try {
  // The following provides only code snippets. Use it in the custom component instance and pass a valid context object.
  shippingAddress.chooseAddress(this.getUIContext().getHostContext()).then((data: shippingAddress.AddressInfo) => {
    hilog.info(0x0000, 'testTag', 'Succeeded in choosing address');
    const userName: string = data.userName;
    const mobileNumber: string = data.mobileNumber;
    const countryCode: string = data.countryCode;
    const provinceName: string = data.provinceName;
    const cityName: string = data.cityName;
    const districtName: string = data.districtName;
    const streetName: string = data.streetName;
    const detailedAddress: string = data.detailedAddress;
    // Process the obtained shipping address information.
  }).catch((error: BusinessError) => {
    dealAllError(error);
  });
} catch (error) {
  dealAllError(error);
}

// Handle the error.
function dealAllError(error: BusinessError): void {
  hilog.error(0x0000, 'testTag', `Failed to chooseAddress. Code: ${error.code}, message: ${error.message}`);
  // In scenarios involving UI interactions, it is advised to guide users with the following error code prompts:
  if (error.code === shippingAddress.ShippingAddressErrorCode.ACCOUNT_NOT_LOGGED_IN) {
    // Not signed in with a HUAWEI ID. Sign in with a HUAWEI ID and try again.
  } else if (error.code === shippingAddress.ShippingAddressErrorCode.NETWORK_ERROR) {
    // Network error. Check the network connection and try again.
  } else if (error.code === shippingAddress.ShippingAddressErrorCode.USER_CANCELED) {
    // The operation for selecting a shipping address is canceled.
  } else {
    // Failed to select a shipping address. Try again later.
  }
}
```
