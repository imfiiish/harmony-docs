---
title: "CallerInfoQueryExtensionAbility (Extended Ability for Querying Incoming and Outgoing Call Information)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/callservicekit-callerinfoquery-extension-ability
fileName: callservicekit-callerinfoquery-extension-ability
lang: en
section: "Guides and API references > API references > Application Services > Call Service Kit > ArkTS APIs"
updated: "2026-12-02 11:54:59"
---
# CallerInfoQueryExtensionAbility (Extended Ability for Querying Incoming and Outgoing Call Information)

**CallerInfoQueryExtensionAbility** is an extended ability for querying incoming and outgoing call information. It provides the capability of displaying enterprise contact information on the incoming and outgoing call screen. The restrictions are as follows:

- **CallerInfoQueryExtensionAbility** is designed for enterprises and is available only for enterprise app developers.
- **CallerInfoQueryExtensionAbility** is a lightweight independent subprocess that is not allowed to wake up the main process. The subprocess has a maximum lifespan of 2 seconds and will be automatically terminated upon expiration.
- **CallerInfoQueryExtensionAbility** can be used in [HAP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/hap-package) and [HAR](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/har-package).

**Since:** 5.0.2(14)

#### Modules to Import

```
import { CallerInfoQueryExtensionAbility, CallerInfo, numberIdentify } from '@kit.CallServiceKit';
```

#### CallerInfoQueryExtensionAbility

**Model restriction:** The attributes can be used only in the stage model.

**System capability:** SystemCapability.Telephony.NumberIdentifyService

**Since:** 5.0.2(14)

When the **onQueryCallerInfo** method is called, the system first creates an **AbilityStage** instance for the app. Therefore, avoid adding overly complex or time-consuming logic within **AbilityStage** to prevent call timeouts.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| context | [CallerInfoQueryExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/callservicekit-callerinfoquery-extension-context) | No | No | Context of [CallerInfoQueryExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/callservicekit-callerinfoquery-extension-context#callerinfoqueryextensioncontext), which is inherited from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext). |

#### onQueryCallerInfo

onQueryCallerInfo(phoneNumber: string):Promise<CallerInfo>

Queries enterprise contact persons. This API returns results through a promise and the results will be displayed on the incoming or outgoing call screen. Enterprise apps need to inherit from **CallerInfoQueryExtensionAbility** to implement this API. It is recommended that the API query time be less than 1s. Since the calling app caches contacts that have already been queried, use **resolve({ contactName: '' })** to clear the cached contact information. This API uses a promise to return the result.

**Model restriction:** The attributes can be used only in the stage model.

**System capability:** SystemCapability.Telephony.NumberIdentifyService

**Since:** 5.0.2(14)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| phoneNumber | string | Yes | Phone number to be queried. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<[CallerInfo](#callerinfo)> | Promise used to return the contact number. |

**Example:**

```
import { CallerInfoQueryExtensionAbility, CallerInfo } from '@kit.CallServiceKit';

export default class EntryCallerInfoQueryExtAbility extends CallerInfoQueryExtensionAbility {
  async onQueryCallerInfo(phoneNumber: string): Promise<CallerInfo> {
    return new Promise<CallerInfo>((resolve, reject) => {
      let isSuccess = true;
      // Implement the service logic for querying enterprise contact persons by mobile number.
      if (isSuccess) {
        // If the query is successful, return the result.
        resolve({
          contactName: "Zhang San",
          employeeId: "E123456",
          department: "Sales Dept",
          position: "Sales manager"
        });
      } else {
        // If the query fails, return the error.
        reject("error reason");
      }
    });
  }
}
```

**Example of the relational database (RDB) scenario:**

```
import { common } from '@kit.AbilityKit';
import { relationalStore } from '@kit.ArkData';
import { CallerInfo, CallerInfoQueryExtensionAbility } from '@kit.CallServiceKit';

export default class EntryCallerInfoQueryExtAbility extends CallerInfoQueryExtensionAbility {
  async onQueryCallerInfo(phoneNumber: string): Promise<CallerInfo> {
    // Change the context type when an RDB is used.
    const context = (this.context as common.ExtensionContext).getApplicationContext();
    let store = await relationalStore.getRdbStore(context, null);
    // Return the result of data query from the RDB.
    return new Promise<CallerInfo>((resolve, reject) => {
      let isSuccess = true;
      // Implement the service logic for querying enterprise contact persons by mobile number.
      if (isSuccess) {
        // If the query is successful, return the result.
        resolve({
          contactName: "Zhang San",
          employeeId: "S123456",
          department: "Human Resource Dept",
          position: "Recruitment manager"
        });
      } else {
        // If the query fails, return the error.
        reject("error reason");
      }
    });
  }
}
```

#### onQueryBusinessServiceData

onQueryBusinessServiceData(phoneNumber: string): Promise<Array<BusinessServiceData>>

Queries enterprise service information, which will be displayed on the incoming and outgoing call screens. This API uses a promise to return the result.

Enterprise apps need to inherit from **CallerInfoQueryExtensionAbility** to implement this API. It is recommended that the API query time be less than 1s.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Telephony.NumberIdentifyService

**Since:** 6.1.1(24)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| phoneNumber | string | Yes | Phone number to be queried. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<Array<[BusinessServiceData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/callservicekit-numberldentify#businessservicedata)>> | Promise used to return the enterprise service information list. |

**Example of the express delivery service type:**

```
import { CallerInfoQueryExtensionAbility, numberIdentify } from '@kit.CallServiceKit';

export default class EntryCallerInfoQueryExtAbility extends CallerInfoQueryExtensionAbility {
  async onQueryBusinessServiceData(phoneNumber: string): Promise<Array<numberIdentify.BusinessServiceData>> {
    return new Promise<Array<numberIdentify.BusinessServiceData>>((resolve, reject) => {
      let isSuccess = true;
      // Implement the service logic for querying express delivery service data based on the number.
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

**Relational database (RDB) scenario example:**

```
import { common } from '@kit.AbilityKit';
import { relationalStore } from '@kit.ArkData';
import { CallerInfoQueryExtensionAbility, numberIdentify } from '@kit.CallServiceKit';

export default class EntryCallerInfoQueryExtAbility extends CallerInfoQueryExtensionAbility {
  async onQueryBusinessServiceData(phoneNumber: string): Promise<Array<numberIdentify.BusinessServiceData>> {
    // Change the context type when an RDB is used.
    const context = (this.context as common.ExtensionContext).getApplicationContext();
    let store = await relationalStore.getRdbStore(context, null);
    // Return the result of data query from the RDB.
    return new Promise<Array<numberIdentify.BusinessServiceData>>((resolve, reject) => {
      let isSuccess = true;
      // Implement the service logic for querying express delivery service data based on the number.
      if (isSuccess) {
        // If the query is successful, return the result.
        resolve([{
          type: numberIdentify.BusinessServiceType.DELIVERY,
          delivery: {
            customerName: "Zhang San",
            deliveryNumber: "ABC123456789",
            deliveryStatus: "Delivering",
            deliveryAddress: "Huawei Industrial Base, Bantian, Longgang, Shenzhen",
            deliveryTimeout: "Expected to be delivered within 30 minutes",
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

**Example of the takeout service type:**

```
import { CallerInfoQueryExtensionAbility, numberIdentify } from '@kit.CallServiceKit';

export default class EntryCallerInfoQueryExtAbility extends CallerInfoQueryExtensionAbility {
  async onQueryBusinessServiceData(phoneNumber: string): Promise<Array<numberIdentify.BusinessServiceData>> {
    return new Promise<Array<numberIdentify.BusinessServiceData>>((resolve, reject) => {
      let isSuccess = true;
      // Implement the service logic for querying takeout service data based on the number.
      if (isSuccess) {
        // If the query is successful, return the result.
        resolve([{
          type: numberIdentify.BusinessServiceType.CARRYOUT,
          carryout: {
            customerName: "Zhang San",
            carryoutNumber: "123456789",
            carryoutMerchant: "xx Fried Chicken Shop",
            carryoutStatus: "Delivering",
            carryoutStatusColor: numberIdentify.StatusColor.GREEN,
            carryoutAddress: "Huawei Industrial Base, Bantian, Longgang, Shenzhen",
            carryoutTimeoutDescription: "Expected to be delivered within 30 minutes",
            deepLinking: "app://com.huawei.xxxx"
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

In the sample code for querying the takeout service type, Deep Linking is used for redirection. You need to configure the redirection in the app's module.json5 file. For details, see [Configuring the module.json5 File](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/deep-linking-startup#configuring-the-modulejson5-file). The scheme must be the same as the app bundle name.

#### onQueryBusinessServiceDataWithProtocol

onQueryBusinessServiceDataWithProtocol(privacyPhoneNumber: Uint8Array, privacyProtocol: PrivacyProtocol): Promise<PrivacySearchResult>

Enterprise service information for privacy query.

Enterprise apps need to inherit from **CallerInfoQueryExtensionAbility** to implement this API. It is recommended that the API query time be less than 1s.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Telephony.NumberIdentifyService

**Since:** 26.0.1

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| privacyPhoneNumber | Uint8Array | Yes | Phone number after privacy computing. |
| privacyProtocol | PrivacyProtocol | Yes | Privacy computing protocol parameters. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<PrivacySearchResult> | Promise used to return the privacy query result. |

**Example:**

```
import { CallerInfoQueryExtensionAbility, numberIdentify } from '@kit.CallServiceKit';
import { privacyComputation } from '@kit.DataProtectionKit'

export default class EntryBusinessServiceDataQueryExtAbility extends CallerInfoQueryExtensionAbility {
  async onQueryBusinessServiceDataWithProtocol(privacyPhoneNumber: Uint8Array, privacyProtocol: privacyComputation.PrivacyProtocol): Promise<privacyComputation.PrivacySearchResult> {
    // Define the order record type.
    interface OrderRecord {
      phone: string;
      carryoutData: numberIdentify.CarryoutData;
    }
    // Construct a CarryoutData object.
    const carryoutData: numberIdentify.CarryoutData = {customerName: " "Zhang San", carryoutNumber: "123456789", carryoutMerchant: "xx× restaurant", carryoutStatus: "Delivering", ", carryoutStatusColor: numberIdentify.StatusColor.BLUE, carryoutAddress: " "Huawei Industrial Base, Bantian, Longgang, Shenzhen", carryoutTimeoutDescription: "Expected to be delivered within 30 minutes", deepLinking: "app://com.huawei.xxxx" };
    // Query order data.
    const orders: Array<OrderRecord> = ([{ phone: "138xxxxxxxx", carryoutData: carryoutData }]);
    // Convert the order data into a privacy object. In the following code, elemValue is a numberIdentify.BusinessServiceData object.
    const elements: Array<privacyComputation.Element> = orders.map(o => {
      const businessData: numberIdentify.BusinessServiceData = {
        type: numberIdentify.BusinessServiceType.CARRYOUT,
        carryout: o.carryoutData
      };
      const element: privacyComputation.Element = {
        elemKey: stringToUint8Array (o.phone), // Matching key
        hashAlg: privacyComputation.HashAlg.SHA256, // Specifies the hash algorithm.
        elemValue: stringToUint8Array(JSON.stringify(businessData))
      };
      return element;
    });

    return await privacyComputation.privacySearch(privacyPhoneNumber, elements, privacyProtocol);
  }
}
```

- For details about the implementation of the stringToUint8Array method in the sample code, please refer to How to Convert Between Uint8Array, String, and Hex Types.
- In the sample code, privacyComputation.Element is a data API defined by Data Protection Kit.
- For details about the meaning and enumerated values of HashAlg in the sample code, please refer to privacyComputation.HashAlg.
- In the sample code, privacyComputation.privacySearch is a privacy query method provided by Data Protection Kit.

#### CallerInfo

Contact information.

**Model restriction:** The attributes can be used only in the stage model.

**System capability:** SystemCapability.Telephony.NumberIdentifyService

**Since:** 5.0.2(14)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| contactName | string | No | No | Contact name. For best display results, keep the setting within 20 characters. |
| employeeId | string | No | Yes | Employee ID. For best display results, keep the setting within 20 characters. If this parameter is not set, the employee ID is not displayed. |
| department | string | No | Yes | Department. For best display results, keep the setting within 20 characters. If this parameter is not set, the department is not displayed. |
| position | string | No | Yes | Position. For best display results, keep the setting within 20 characters. If this parameter is not set, the position is not displayed. |
