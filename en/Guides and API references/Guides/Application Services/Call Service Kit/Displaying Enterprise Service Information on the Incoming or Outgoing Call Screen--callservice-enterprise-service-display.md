---
title: "Displaying Enterprise Service Information on the Incoming or Outgoing Call Screen"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/callservice-enterprise-service-display
fileName: callservice-enterprise-service-display
lang: en
section: "Guides and API references > Guides > Application Services > Call Service Kit"
updated: "2026-12-02 11:48:22"
---
# Displaying Enterprise Service Information on the Incoming or Outgoing Call Screen

Starting from API version 6.1.1(24), the function of displaying enterprise service information on the incoming or outgoing call screen is supported.

Starting from 26.0.1, the function of querying enterprise service information in a privacy-preserving manner is supported, and the takeout service type and data are added to the enterprise service information.

This function is available only for enterprise app developers.

#### Use Cases

1. When an employee receives or makes a call, the system retrieves the service information associated with the other party's mobile number, enabling the employee to quickly understand the relevant service information. For example, when a courier calls or receives a call from a customer, the system can display the customer's package information, including the tracking number and address.
2. When an incoming or outgoing call is made, the system uses the other party's mobile number to privately query the associated enterprise service information, helping enterprise employees quickly understand the services associated with the mobile number while protecting the privacy of the queried mobile number. For example, when a food delivery rider calls a customer, the system can query multiple enterprise apps of the same type simultaneously. Each app cannot see the specific query content of other apps, ensuring the privacy and security of both the queried mobile number and the returned data.
  Only the first piece of enterprise service information is displayed on the incoming or outgoing call screen. If multiple apps contain data, the apps are sorted lexicographically by app package name, and the first query result is displayed.

#### API Description

| API | Description |
| --- | --- |
| [queryNumberIdentifySwitchState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/callservicekit-numberldentify#querynumberidentifyswitchstate) (context: Context):SwitchState | Queries the status of the unknown number and information identification switch and the status of the app number identification switch that calls this API. |
| [onQueryBusinessServiceData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/callservicekit-callerinfoquery-extension-ability#onquerybusinessservicedata)(phoneNumber: string): Promise<Array<BusinessServiceData>> | Queries enterprise service information. |
| [onQueryBusinessServiceDataWithProtocol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/callservicekit-callerinfoquery-extension-ability#onquerybusinessservicedatawithprotocol)(privacyPhoneNumber: Uint8Array, privacyProtocol: PrivacyProtocol): Promise<PrivacySearchResult> | Queries enterprise service information in a privacy-preserving manner. |

#### Requesting the Permission

The capability of displaying enterprise service information is subject to restrictions. To use this capability, submit a request in AppGallery Connect as follows:

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/) and click **Development and services**.
2. Select your project from the project list. In the app list, select the app for which you want to request the enterprise service information display capability.
3. Go to **Project settings** > **Manage open capabilities**, and click **Request** next to the item related to the capability of displaying enterprise service information.
  no figure, ignore
4. In the dialog box that is displayed, enter the required information based on your service requirements. Then, submit the request by clicking the button in the upper right corner. The review will be completed within three working days. You can check the review result in the [interaction center](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/interactive).
  no figure, ignore

#### Replacing the Debug Profile

After the enterprise service information display capability is successfully applied for, you need to [request a debug profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-profile-0000002248181278) again. Then, replace the debug profile in DevEco Studio with the new one.

Before officially releasing your app, replace the debug profile with a [release profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090).

#### Development Procedure

1. Create a custom component of the **ExtensionAbility** type in the project, inherit [CallerInfoQueryExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/callservicekit-callerinfoquery-extension-ability#callerinfoqueryextensionability), and override the [onQueryBusinessServiceData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/callservicekit-callerinfoquery-extension-ability#onquerybusinessservicedata) method.
  When the [onQueryBusinessServiceData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/callservicekit-callerinfoquery-extension-ability#onquerybusinessservicedata) method is called, the system creates an **AbilityStage** instance of the app. Therefore, do not add complex and time-consuming logic to **AbilityStage** to avoid call timeout.
  Sample code:
  ```
  import { CallerInfoQueryExtensionAbility, numberIdentify } from '@kit.CallServiceKit';
  
  export default class EntryBusinessServiceDataQueryExtAbility extends CallerInfoQueryExtensionAbility {
    // During incoming or outgoing calls, the system dialer app actively calls this API to query enterprise service information.
    async onQueryBusinessServiceData(phoneNumber: string): Promise<Array<numberIdentify.BusinessServiceData>> {
      return new Promise<Array<numberIdentify.BusinessServiceData>>((resolve, reject) => {
        let isSuccess = true;
        // Implement the service logic for querying enterprise service information based on the number.
        if (isSuccess) {
          // If the query is successful, return the result.
          resolve([{
            type: numberIdentify.BusinessServiceType.DELIVERY,
            delivery: {
              customerName: "Zhang San",
              deliveryNumber: "ABC123456789",
              deliveryStatus: "Delivering",
              deliveryAddress: "Huawei Industrial Base, Bantian, Longgang, Shenzhen",
              deliveryTimeout: "Expected to be delivered before 11:00",
              deliveryStatusColor: numberIdentify.DeliveryStatusColor.GREEN
            }
          }]);
        } else {
          // If the query fails, return the error.
          reject("error reason");
        }
      });
    }
  }
  ```
2. Register **extensionAbilities** in the app configuration file **module.json5**. For details, see [module.json5 Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file).
  Configuration file example:
  ```
  {
    "module": {
      "extensionAbilities": [
        {
          "name": "EntryBusinessServiceDataQueryExtAbility",
          "srcEntry": "./ets/businessservicedataquery/EntryBusinessServiceDataQueryExtAbility.ets",
          "type": "callerInfoQuery",
          "metadata": [
            {
              "name": "queryInterface",
              "value": "onQueryCallerInfo, onQueryBusinessServiceData, onQueryBusinessServiceDataWithProtocol"
            }
          ]
        }
      ]
    }
  }
  ```
  - srcEntry is the path to the ExtensionAbility component specified in the preceding step.
  - type should be set to callerInfoQuery, indicating the extension type CallerInfoQueryExtensionAbility.
  - You can configure multiple values for queryInterface in metadata and separate them with commas (,), indicating that the app can implement both the enterprise incoming call API and the enterprise service information API. The enterprise service information display supports only one of the information query API or privacy-preserving query API. If both APIs are declared, only the first matched API is called.
  - The values of queryInterface in metadata are described as follows:
    | Type of Data to Query | Value | Description |
    | --- | --- | --- |
    | Enterprise contact information | onQueryCallerInfo | Information query API. |
    | Enterprise service information | onQueryBusinessServiceData | Information query API. |
    | Enterprise service information | onQueryBusinessServiceDataWithProtocol | Privacy-preserving query API. |
3. On the debugging device, open the **Phone** app, tap the **More** icon in the upper-right corner, choose **Settings**, and go to the section for unknown number and information identification. Alternatively, you can use the capability of [redirecting to the unknown number and information identification page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/callservice-enterprise-app-redirection). Once there, enable the feature for unknown number and information identification, and then activate the toggle for displaying enterprise service information as needed to proceed with your debugging.
