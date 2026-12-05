---
title: "Deleting the Device Marking Status"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-deviceverify-deletedevicestatus
fileName: devicesecurity-deviceverify-deletedevicestatus
lang: en
section: "Guides and API references > API references > System > Security > Device Security Kit > REST API"
updated: "2026-12-02 12:01:37"
---
# Deleting the Device Marking Status

#### Function Description

Your app server can call this API to delete the device marking status.

#### Description

Your app server can call this API to delete the device marking status. After the deletion, the marking becomes invalid on the cloud.

#### Constraints

None

#### Prototype

- Protocol: HTTPS POST
- Direction: Your server -> Device Security server
- Interface URL: https://connect-api.cloud.huawei.com/api/rms/v1/deviceVerify/delDeviceStatus
- **Data format:** Request header: Content-Type: application/json;charset=utf-8
  Response: Content-Type: application/json;charset=utf-8

#### Request Parameters

**Request Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | No | String | Content type. The value is **application/json;charset=utf-8**. |
| Authorization | Yes | String | Access token generated from a service account. |
| bundleName | Yes | String | Your app package name. |

The value of **Authorization** is **Bearer** followed by a space character and then the obtained authentication information. For details about how to generate a token, see [Sample Code](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-deviceverify-token#sample-code)

**Request Body**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| mode | Yes | Int | Granularity of the device marking status. The options are as follows: **1**: app-level **2**: developer-level |
| deviceToken | Yes | String | Temporary device token obtained by the client via [getDeviceToken](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-deviceverify-api#devicecertificategetdevicetoken). |
| transactionId | No | String | Unique transaction ID of an app service, which is used to associate the service context. |
| timestamp | Yes | Long | UTC time on the app server, in milliseconds. |

When constructing a message body, you need to wrap a data structure around the message body. For details, see the following API call example.

#### Request Example

```
POST /api/rms/v1/deviceVerify/delDeviceStatus HTTP/1.1
Host: xxx
Authorization: Bearer eyJr*****OiIx---****.eyJh*****iJodHR--***.QRod*****4Gp---****
bundleName: com.huawei.xxx
Content-Type: application/json;charset=utf-8

{"data":{ "mode":1, "deviceToken":"xxx", "transactionId":"ddc740b9-45bb-424a-bc50-64e8a813acab", "timestamp":1711072205525}}
```

#### Response Parameters

**Response Body**

| **Parameter** | Mandatory | Type | Description |
| --- | --- | --- | --- |
| bundleName | No | String | Package name obtained from a token for your verification. |
| errorCodes | Yes | String | Error code. |

#### Response Example

```
HTTP/1.1 200 OK
Content-Type: application/json;charset=utf-8

{"bundleName":"xxx","errorCodes":"OK"}
```

#### Error Codes

For details about the error codes, see [REST API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-restapi-errcode).

| **Error Code** | **Description** |
| --- | --- |
| OK | The request is successfully processed. |
| NotFound | No marking record about the device is found. (The device is authenticated successfully but not marked.) |
| InvalidBundleName | The package name is missing or invalid. |
| InvalidDeviceToken | The device token is missing or invalid. |
| DeviceTokenExpired | The device token has expired. |
| InvalidMode | The mode is missing or invalid. |
| InvalidTimeStamp | The timestamp is missing or invalid. |
| InternalServerError | Internal server error. |
