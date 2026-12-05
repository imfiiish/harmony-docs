---
title: "Querying the Subscription Status"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-query-subscription-status
fileName: iap-query-subscription-status
lang: en
section: "Guides and API references > API references > Application Services > IAP Kit > REST APIs"
updated: "2026-12-02 11:55:06"
---
# Querying the Subscription Status

#### Function

Queries the latest status of an auto-renewable subscription.

#### Scenario

After receiving a key event notification from the IAP server, your app server calls this API to obtain the latest subscription status.

#### Prototype

- **Protocol:** HTTPS POST
- **Direction:** Your server -> IAP server
- **API URL:** {rootUrl}/subscription/harmony/v1/application/subscription/status/query
  Note: The value of **rootUrl** varies depending on the site. For details, please refer to [Site Information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-rest-common-statement#site-information).
- **Data format:**
  Request: Content-Type: application/json; charset=UTF-8
  Response: Content-Type: application/json; charset=UTF-8

#### Request Parameters

#### Request Header

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | Content type. The value is **application/json;charset=UTF-8**. |
| Authorization | Yes | String | Authentication information. JWT is used for authentication. For details, please refer to [Authorization Description](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-jwt-description#authorization-description). |

#### Request Body

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| purchaseOrderId | Yes | String | Order ID of a purchase. The value contains a maximum of 256 characters. |
| purchaseToken | Yes | String | Purchase token of a product, which you can obtain from the information returned after a purchase or an order query. The value contains a maximum of 256 characters. |

#### Request Example

For more detailed sample code or sample code in other programming languages, see [IAP Kit-Sample-ServerDemo](https://gitcode.com/HarmonyOS_Samples/iapkit-sample-serverdemo).

```
POST /subscription/harmony/v1/application/subscription/status/query
Content-Type: application/json;charset=UTF-8
Authorization: Bearer ***.***.***
Accept: application/json
{
  "purchaseToken": "***.*.***",
  "purchaseOrderId": "***.*.***"
}
```

#### Response Parameters

#### Response Header

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | Content type. The value is **application/json;charset=UTF-8**. |

#### Response Body

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| responseCode | Yes | String | Response code. **0**: success Other values: Failure. For details, please refer to [error codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-server-error-code). |
| responseMessage | No | String | Response description. |
| jwsSubGroupStatus | Yes | String | Subscription status information in JWS format. Follow the instructions in [Verifying the Signature in the Returned Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-verifying-signature) to decode and perform signature verification for the returned result to obtain subscription status information in JSON format. Check the parameters in the JSON string in [SubGroupStatusPayload](#subgroupstatuspayload). |

#### SubGroupStatusPayload

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| environment | Yes | String | Environment type. - **NORMAL**: normal environment. - **SANDBOX**: sandbox environment. |
| applicationId | Yes | String | App ID. |
| packageName | Yes | String | App package name. |
| subGroupId | Yes | String | Subscription group ID. |
| lastSubscriptionStatus | No | Object | Final subscription status ([SubscriptionStatus](#subscriptionstatus)) within a subscription group. For example, if a user switches from subscription A to B and then to C, this parameter indicates the status of subscription C. |
| historySubscriptionStatusList | No | List<Object> | List of recent active subscription statuses ([SubscriptionStatus](#subscriptionstatus)) within a subscription group, sorted in ascending order by the time of subscription switching. The list contains up to 10 valid status records. For example, if subscription A switches to B, and B switches to C, the list will include the three subscription status records for A, B, and C. |

#### SubscriptionStatus

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| subGroupGenerationId | Yes | String | Subscription group generation ID. - This ID remains unchanged when a user switches between different subscription products in the same group. - This ID will change when a user purchases a subscription again after the subscription expires and the [account hold period](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-subscription-functions#account-hold-period) ends. |
| subscriptionId | Yes | String | Subscription ID. The ID will change when: - A user switches from a subscription to another. - When a user purchases a subscription again after the subscription expires and the [account hold period](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-subscription-functions#account-hold-period) ends. |
| purchaseToken | Yes | String | Purchase token. In a consumable/non-consumable/non-renewable subscription purchase, each purchase token matches a specific order. In a subscription purchase, each purchase token matches a subscription ID. The value contains a maximum of 256 characters. |
| status | Yes | String | Subscription status. **1**: active. **2**: expired. **3**: billing retry. **5**: revoked. |
| expiresTime | Yes | Long | Time when the subscription expires. The value is a UTC timestamp, in milliseconds. |
| lastPurchaseOrder | No | Object | Latest purchase order for a subscription. For details about the parameters contained in the order, please refer to [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-server-data-model#purchaseorderpayload). |
| recentPurchaseOrderList | No | List<Object> | List of the latest orders for a subscription, including those generated upon renewal, proration, and extension. For details about the parameters contained in the order, please refer to [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-server-data-model#purchaseorderpayload). |
| renewalInfo | No | Object | Latest future billing plan of the current subscription. For details about the parameters contained in the billing plan, please refer to [SubRenewalInfo](#subrenewalinfo). |

#### SubRenewalInfo

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| environment | Yes | String | Environment type. - **NORMAL**: normal environment. - **SANDBOX**: sandbox environment. |
| subGroupGenerationId | Yes | String | Subscription group generation ID. - This ID remains unchanged when a user switches between different subscription products in the same group. - This ID will change when a user purchases a subscription again after the subscription expires and the [account hold period](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-subscription-functions#account-hold-period) ends. |
| nextRenewPeriodProductId | No | String | ID of the product to be renewed in the next billing cycle. |
| productId | Yes | String | ID of the product that is currently active. |
| autoRenewStatusCode | Yes | String | Auto-renewal status. **0**: disabled. **1**: enabled. |
| hasInBillingRetryPeriod | Yes | Boolean | Whether the system is still attempting to retry the billing. - **true**: yes. - **false**: no. |
| priceIncreaseStatusCode | No | String | Price increase status code. **1**: The user has not agreed to a price increase. **2**: The user has agreed to a price increase. |
| offerTypeCode | No | String | Offer type. **1**: introductory offers for new users. **2**: promotional offers for specific user groups. **4**: win-back offers for at-risk users. |
| offerId | No | String | Promotional offer ID. |
| renewalPrice | No | Long | Price charged on the next billing date, in cents. This parameter is not returned in the subscription cancellation scenario. |
| currency | No | String | Currency. For details, please refer to the [ISO 4217](https://www.iso.org/iso-4217-currency-codes.html) standard. For example, CNY, USD, and MYR. |
| renewalTime | No | Long | Time when the subscription is renewed. The value is a UTC timestamp, in milliseconds. |
| expirationIntent | No | String | Reason for subscription renewal failure. **1**: The user canceled the subscription. **2**: The product is invalid. **3**: The subscription agreement is invalid. **4**: An exception occurred during billing. **5**: The user did not agree to the price increase. **6**: The failure reason is unknown. **7**: There is an unfulfilled subscription order. |
| nextRenewPeriodPayload | No | String | Information stored on the merchant side, which you pass when calling the [purchase API](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapcreatepurchase). |

#### Response Example

```
HTTP/1.2 200 OK
Content-Type: application/json;charset=UTF-8
{
  "responseCode": "0",
  "jwsSubGroupStatus": "***"
}
```

Example of the [SubGroupStatusPayload](#subgroupstatuspayload) structure:

```
{
    "environment": "NORMAL",
    "applicationId": "10***58",
    "packageName": "demoApp",
    "subGroupId": "demoSubGroup",
    "lastSubscriptionStatus": {
        "subGroupGenerationId": "c0e5f80732852b92f7111b8b9ed4fbb************c842ea854dfa2da67ab9e",
        "subscriptionId": "*************.********.****",
        "purchaseToken": "***.*.***",
        "status": "5",
        "expiresTime": 1721716039363,
        "lastPurchaseOrder": {
            "subGroupGenerationId": "c0e5f80732852b92f7111b8b9ed4fbb************c842ea854dfa2da67ab9e",
            "purchaseOrderId": "*************.********.****",
            "subscriptionId": "*************.********.****",
            "purchaseToken": "***.*.***",
            "applicationId": "10***58",
            "productId": "demoProduct",
            "subGroupId": "demoSubGroup",
            "purchaseTime": 1721082441000,
            "duration": "P1W",
            "durationTypeCode": "0",
            "productType": "2",
            "developerPayload": "demoPayload",
            "signedTime": 1721111398533,
            "purchaseOrderRevocationReasonCode": "1",
            "revocationTime": 1721111240720,
            "offerTypeCode": "1",
            "offerId": "12**56",
            "environment": "NORMAL",
            "countryCode": "CN",
            "price": 880,
            "currency": "SGD",
            "finishStatus": "1"
        },
        "recentPurchaseOrderList": [
            {
                "subGroupGenerationId": "c0e5f80732852b92f7111b8b9ed4fbb************c842ea854dfa2da67ab9e",
                "purchaseOrderId": "*************.********.****",
                "subscriptionId": "*************.********.****",
                "purchaseToken": "***.*.***",
                "applicationId": "10***58",
                "productId": "demoProduct",
                "subGroupId": "demoSubGroup",
                "purchaseTime": 1721082441000,
                "duration": "P1W",
                "durationTypeCode": "0",
                "productType": "2",
                "developerPayload": "demoPayload",
                "signedTime": 1721111398533,
                "purchaseOrderRevocationReasonCode": "1",
                "revocationTime": 1721111240720,
                "offerTypeCode": "1",
                "offerId": "12**56",
                "environment": "NORMAL",
                "countryCode": "CN",
                "price": 880,
                "currency": "SGD",
                "finishStatus": "1"
            }
        ],
        "renewalInfo": {
            "subGroupGenerationId": "c0e5f80732852b92f7111b8b9ed4fbb************c842ea854dfa2da67ab9e",
            "productId": "demoProduct",
            "autoRenewStatusCode": "0",
            "hasInBillingRetryPeriod": false,
            "environment": "NORMAL"
        }
    },
    "historySubscriptionStatusList": [
        {
            "subGroupGenerationId": "c0e5f80732852b92f7111b8b9ed4fbb************c842ea854dfa2da67ab9e",
            "subscriptionId": "*************.********.****",
            "purchaseToken": "***.*.***",
            "status": "5",
            "expiresTime": 1721716039363,
            "lastPurchaseOrder": {
                "subGroupGenerationId": "c0e5f80732852b92f7111b8b9ed4fbb************c842ea854dfa2da67ab9e",
                "purchaseOrderId": "*************.********.****",
                "subscriptionId": "*************.********.****",
                "purchaseToken": "***.*.***",
                "applicationId": "10***58",
                "productId": "demoProduct",
                "subGroupId": "demoSubGroup",
                "purchaseTime": 1721082441000,
                "duration": "P1W",
                "durationTypeCode": "0",
                "productType": "2",
                "developerPayload": "demoPayload",
                "signedTime": 1721111398533,
                "purchaseOrderRevocationReasonCode": "1",
                "revocationTime": 1721111240720,
                "offerTypeCode": "1",
                "offerId": "12**56",
                "environment": "NORMAL",
                "countryCode": "CN",
                "price": 880,
                "currency": "SGD",
                "finishStatus": "1"
            },
            "recentPurchaseOrderList": [
                {
                    "subGroupGenerationId": "c0e5f80732852b92f7111b8b9ed4fbb************c842ea854dfa2da67ab9e",
                    "purchaseOrderId": "*************.********.****",
                    "subscriptionId": "*************.********.****",
                    "purchaseToken": "***.*.***",
                    "applicationId": "10***58",
                    "productId": "demoProduct",
                    "subGroupId": "demoSubGroup",
                    "purchaseTime": 1721082441000,
                    "duration": "P1W",
                    "durationTypeCode": "0",
                    "productType": "2",
                    "developerPayload": "demoPayload",
                    "signedTime": 1721111398533,
                    "purchaseOrderRevocationReasonCode": "1",
                    "revocationTime": 1721111240720,
                    "offerTypeCode": "1",
                    "offerId": "12**56",
                    "environment": "NORMAL",
                    "countryCode": "CN",
                    "price": 880,
                    "currency": "SGD",
                    "finishStatus": "1"
                }
            ],
            "renewalInfo": {
                "subGroupGenerationId": "c0e5f80732852b92f7111b8b9ed4fbb************c842ea854dfa2da67ab9e",
                "productId": "demoProduct",
                "autoRenewStatusCode": "0",
                "hasInBillingRetryPeriod": false,
                "environment": "NORMAL"
            }
        }
    ]
}
```
