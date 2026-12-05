---
title: "Merging Chunks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-compose-0000002271160625
fileName: agc-help-upload-api-obbfile-compose-0000002271160625
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Open Capabilities of AppGallery Connect > AppGallery Connect API > Upload Management API Reference"
updated: "2026-04-03 06:34:15"
---
# Merging Chunks

#### Function

This API is used to merge uploaded chunks into a complete file.

Callers of this API include account holders, administrators, app administrators, and operations personnel.

#### Prototype

|  |  |
| --- | --- |
| Protocol | HTTPS POST |
| Direction | Your server -> Huawei server |
| URL | https://connect-api.cloud.huawei.com/api/publish/v2/upload/multipart/compose |
| Data Format | Request: Content-Type: application/json Response: Content-Type: application/json |

#### Request Parameters

#### Header

This API supports the Service Account, API client, and OAuth client modes. For details about their differences, please refer to [Obtaining Authorization from the Server](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-connect-api-obtain-server-auth-0000002271134661).

**Service Account mode**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Authorization | Yes | String | Authorization information in **Authorization: Bearer *${JWT}** format. Here *JWT* is the authentication token obtained when you [obtain authorization using the Service Account mode](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-connect-api-obtain-server-auth-0000002271134661#section104621343151212). |

**API client mode**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| client_id | Yes | String | Client ID. For details about how to obtain the value, please refer to [Creating an API Client](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-connect-api-obtain-server-auth-0000002271134661#section103mcpsimp). |
| Authorization | Yes | String | Authorization information in **Authorization: Bearer ${****access_token****}** format. In the format, *access_token* is obtained in [Obtaining a Token](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-connect-api-obtain-server-auth-0000002271134661#section09831133141712). |

**OAuth client mode**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| teamId | Yes | String(64) | ID of the team that you belong to. |
| oauth2Token | Yes | String | Authorization information. Pass the access token obtained via the API for [obtaining an access token](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-connect-api-obtain-server-auth-0000002271134661#section949717114392). |

#### Query

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| objectId | Yes | String(200) | Object ID. The value of this parameter must be the same as that of **objectId** generated during [chunk information initialization](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-init-0000002271000677). |
| nspUploadId | Yes | String(64) | Upload ID. The value of this parameter must be the same as that of **nspUploadId** generated during [chunk information initialization](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-init-0000002271000677). |

#### Body

The request body carries chunk information in JSON format. The following table describes the parameters.

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| additionalProp*X* | Yes | [FilePartComposeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-data-filepartcomposeinfo-0000002272457917) | Chunk information. In the parameter name, *X* indicates the chunk ID, for example, **additionalProp1** and **additionalProp2**. The value of *X* must be the same as the chunk ID returned by the API for [obtaining chunk upload URLs](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-uploadurl-0000002236041490). |

#### Request Example

```
POST /api/publish/v2/upload/multipart/compose?objectId=*******&nspUploadId=***** HTTP/1.1
Host: connect-api.cloud.huawei.com
client_id: 41******68
Content-Type: application/json
Authorization: Bearer ******
{
    "additionalProp1": {
        "partObjectId": "",
        "etag": "41a9ba6******fac180e149f94"
    },
    "additionalProp2": {
        "partObjectId": "",
        "etag": "2b8dd6a26*****3a364f55d2a92"
    }
}
```

#### Response Parameters

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| ret | Yes | [ConnectRet](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-data-connectret-0000002273607369) | Result code and description. |
