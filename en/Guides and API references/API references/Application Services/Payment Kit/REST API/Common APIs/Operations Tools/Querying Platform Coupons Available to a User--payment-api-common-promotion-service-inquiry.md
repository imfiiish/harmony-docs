---
title: "Querying Platform Coupons Available to a User"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-inquiry
fileName: payment-api-common-promotion-service-inquiry
lang: en
section: "Guides and API references > API references > Application Services > Payment Kit > REST API > Common APIs > Operations Tools"
updated: "2026-12-02 11:55:18"
---
# Querying Platform Coupons Available to a User

#### Function

Allows a merchant to query the platform coupons that a user is eligible for (such as the order amount and app ID) based on the custom matching conditions.

#### Prototype

- **Protocol:** HTTPS POST
- **Direction:** Your server -> Payment Kit server
- **URL:** [https://petalpay-developer.cloud.huawei.com.cn/api/merchantgrow/v1/ecocoupon/coupon/query/usable](https://petalpay-developer.cloud.huawei.com.cn/api/merchantgrow/v1/ecocoupon/coupon/query/usable)
- **Data format:**
  Request: Content-Type: application/json
  Response: Content-Type: application/json

#### Request Parameters

**Request Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | The value is **application/json; charset=UTF-8**. |
| PayMercAuth | Yes | String | The value is a JSON string of [PayMercAuth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#paymercauth). |

**Request Body**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| appId | Yes | String | App ID bound to the ID of the merchant calling the API. |
| openId | Yes | String | OpenID of a user. |
| sceneInfos | Yes | List<[RequestSceneInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#requestsceneinfo)> | List of scenario conditions for matching coupons. One scenario must correspond to one scene ID. If a coupon is matched based on a scenario condition, the result of the response parameter **matchedCoupon** contains the scene ID corresponding to that scenario condition. |

#### Request Example

The following example shows two scenarios of coupon matching, and the scene IDs are **uuid1** and **uuid2**, respectively. If the **sceneParams** value corresponding to a scene ID can match a coupon, the coupon number is returned in the result of **matchedCoupon**. Otherwise, no coupon number is returned.

```
POST /api/merchantgrow/v1/ecocoupon/coupon/query/usable HTTP/1.1
PayMercAuth: {"callerId":"10132120***","traceId":"202305151026422776499","time":1684117602555,"authId":"120291744647139***","headerSign":"u+H1Oe3fXV9mGCES89XA7tSjp8+TELYgG4bKyECwrVGwwExHtdWTnKc4WvEpfjLzpzKE2/+K*********************/z0UcN9QrxXSeR8r6X46b7491N1jKg/lOG7eAFfwjEWJu5JyvY5KunSeE6DiKs=","bodySign":"yWDtXOBqDoItPgHmF57L6U5G7F/LhsILChu8YSpVV0HwRQCzdGAz53wDkCRLiAEVGDDu6E6KxPAHE0TIkTxH*********************iUIFeaszpiRT2aQDaqLGaxvta6J5UxIUmAp+wGdV/juGEvQ="}
Content-Type: application/json
{
    "appId": "App00001",
    "openId": "Open00001232",
    "sceneInfos": [
        {
            "sceneId": "uuid1",
            "sceneParams": {
                "bundleName": "com.atomicservice.abcd",
                "bundleType": "ATOMIC_SERVICE",
                "deviceType": "phone",
                "osType": "HMOS",
                "tradeOrderAmount": 200
            }
        },
        {
            "sceneId": "uuid2",
            "sceneParams": {
                "bundleName": "com.atomicservice.abcd",
                "bundleType": "ATOMIC_SERVICE",
                "deviceType": "phone",
                "osType": "HMOS",
                "tradeOrderAmount": 300
            }
        }
    ]
}
```

#### Response Parameters

**Response Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | The value is **application/json; charset=UTF-8**. |

**Response Body**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| resultCode | Yes | String | Return code. **000000** indicates success, and other values indicate exceptions. For details, see [Result Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-error-code-rest#common-result-codes). |
| resultDesc | Yes | String | Result description. |
| subCode | No | String | Service result code. |
| subDesc | No | String | Service result description. |
| sign | Yes | String | Signature information. All fields except **sign** are involved in signing. |
| signType | No | String | Signature type. Algorithm used to generate the signature string. Currently, the SM2 algorithm is used. |
| certNo | No | String | Certificate number used for signing. |
| coupons | No | List<[ServCouponInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#servcouponinfo)> | Platform coupons that match the scenario conditions. |
| matchedCoupon | No | List<[SceneMatchedCouponNos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#scenematchedcouponnos)> | Coupon numbers matched based on the scenario conditions. |

#### Response Example

In the following example, only the **sceneParams** value corresponding to **uuid1** can match a coupon. No coupon is matched when the scene ID is **uuid2**. Therefore, the coupon number is returned in the result of **matchedCoupon** only when the scene ID is **uuid1**.

```
HTTP/1.1 200 OK
Content-Type: application/json; charset=UTF-8
{
  "resultCode": "000000",
  "resultDesc": "Success.",
  "sign":"MEQCIEIWzdpziRyTi8vhwWHFuDdxf********************CHljer0YAMabeCgTDG77e+2XJItvq/ZkIcCN5/B20pQ==",
  "coupons": [
    {
      "couponCode": "couponCode001",
      "batchNo": "batchNo001",
      "couponType": "NORMAL",
      "effectiveTime": 1753173740350,
      "expireTime": 1753260140350,
      "amount": 500,
      "displayInfo": {
        "couponDesc": "5 yuan off for every 20 yuan spent",
        "logoUrl": "https://www.logo.com/logourl"
      }
    }
  ],
  "matchedCoupon":[
    {
      "sceneId": "uuid1",
      "couponNos":[
        "couponCode001"
      ]
    }
  ]
}
```

#### Result Codes

For error codes of **resultCode** other than **400000**, see [Common Result Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-error-code-rest#common-result-codes).

| **Return Code** | **Result Code** | **Description** | **Solution** |
| --- | --- | --- | --- |
| 400000 | UNKNOW_ERROR | Service temporarily unavailable. Try again later. | Try again later. |
| 400000 | INVALID_ARGUMENTS | Invalid parameter. | Check the request parameters. |
| 400000 | INVALID_MERC_NO | Invalid merchant number. | Check whether the input merchant number is correct. |
| 400000 | CHECK_MERC_STATUS | Failed to verify the merchant status. | Check whether the merchant status is normal. |
| 400000 | INVALID_APPID | App ID not bound to a merchant. | Check whether the app ID is correct and has been bound to a merchant number. |
| 400000 | INSUFFICIENT_PERMISSION | Insufficient merchant permission. | Check and configure the product permission on the merchant platform. |
| 400000 | CUST_NOT_EXIST | The user does not exist or has been deregistered. | Check whether the HUAWEI ID status is normal or it has been deregistered. |
