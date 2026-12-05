---
title: "Obtaining the Shipping Address"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-choose-address-dev
fileName: account-choose-address-dev
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > Access to User Information of a HUAWEI ID"
updated: "2026-12-02 11:48:57"
---
# Obtaining the Shipping Address

#### Use Cases

Account Kit provides the ability to obtain a user's shipping address, which can be an existing one selected or a new one added by the user. The following describes the function of obtaining the shipping address provided by Account Kit. Additionally, the [shipping address selection button](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-ship-to) provided by Scenario Fusion Kit can be used to obtain the shipping address.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/renrql8zToiGFpxTEJTeAg/en-us_image_0000002800270202.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=3FCA0C800B2ED5A59719553A5F4E8CB6C5BD3A18E43B6C96BAA2489DB4ACDCFE)

#### Constraints

1. Shipping addresses and associated mobile numbers must be from the Chinese mainland only.
2. The capability of obtaining the shipping address is supported on phones, tablets, and PCs/2-in-1 devices. In addition, starting from version 26.0.0, the capability is also supported on TVs.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/N3j-fHv_RX-X6tO8WRXcYg/en-us_image_0000002800110270.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9F07979B3F13C265D5FE111EBBA2A14864C325AE5EDA23CBFE252C1C00FC2C9)

The process is as follows:

1. When a user needs to specify a shipping address, the app calls the shipping address selection API to show the shipping address management screen of Account Kit.
2. The user can add a shipping address or select an existing one on the shipping address management screen. After the user confirms the operation, the added or selected shipping address is returned to the app.

#### API Description

The table below lists the key API for obtaining the shipping address of a user. For details about the APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-choose-address).

| API | Description |
| --- | --- |
| [chooseAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-choose-address#chooseaddress)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context)): Promise<[AddressInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-choose-address#addressinfo)> | Shows the shipping address management screen and returns the shipping address specified by a user. |

**Caution:**

The above APIs must be called within the lifecycle of the page or custom component.

#### Prerequisites

Before coding, make sure that the following preparations are complete:

1. Request necessary scopes. If the scopes are not requested, calling the API for obtaining the shipping address will result in error 1008100005.

**Note:**

If you have configured signing information and added a fingerprint before requesting necessary scopes, you will need to [request a debug profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-profile-0000002248181278) and [manually configure signing information](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual) again.

1. Configure the signing information and fingerprint and configure the client ID. If the API for obtaining a user's shipping address is called when you have not completed the two configuration tasks, error 1008100004 App Certificate Fingerprint Verification Failure will be returned.

#### Development Procedure

1. Import the [shippingAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-choose-address) module and related common modules.
  ```
  import { shippingAddress } from '@kit.AccountKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call the [chooseAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-choose-address#chooseaddress) method to show the shipping address management screen, on which the user can select or add an address. Then, the address finally confirmed by the user will be sent to the app.
  ```
  // Execute the request.
  try {
    // The following provides only code snippets. Use it in the custom component instance and pass a valid context object.
    shippingAddress.chooseAddress(this.getUIContext().getHostContext())
      .then((data: shippingAddress.AddressInfo) => {
        hilog.info(0x0000, 'testTag', 'Succeeded in choosing address.');
        const userName: string = data.userName;
        const mobileNumber: string = data.mobileNumber;
        const countryCode: string = data.countryCode;
        const provinceName: string = data.provinceName;
        const cityName: string = data.cityName;
        const districtName: string = data.districtName;
        const streetName: string = data.streetName;
        const detailedAddress: string = data.detailedAddress;
        // Process the obtained shipping address information.
        // ...
      }).catch((error: BusinessError) => {
      // ...
      dealAllError(error);
    });
  } catch (error) {
    // ...
    dealAllError(error);
  }
  ```
  ```
  // Handle the error.
  function dealAllError(error: BusinessError): void {
    hilog.error(0x0000, 'testTag', `Failed to chooseAddress. Code: ${error.code}, message: ${error.message}`);
  }
  ```
