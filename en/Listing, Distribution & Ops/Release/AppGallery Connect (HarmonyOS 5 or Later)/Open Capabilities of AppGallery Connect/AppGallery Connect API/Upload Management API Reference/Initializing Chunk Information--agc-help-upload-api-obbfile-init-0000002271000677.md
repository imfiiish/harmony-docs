---
title: "Initializing Chunk Information"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-init-0000002271000677
fileName: agc-help-upload-api-obbfile-init-0000002271000677
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Open Capabilities of AppGallery Connect > AppGallery Connect API > Upload Management API Reference"
updated: "2026-04-03 06:34:14"
---
# Initializing Chunk Information

#### Function

This API is used to initialize chunk information before obtaining chunk upload URLs.

Callers of this API include account holders, administrators, app administrators, and operations personnel.

#### Prototype

|  |  |
| --- | --- |
| Protocol | HTTPS POST |
| Direction | Your server -> Huawei server |
| URL | https://connect-api.cloud.huawei.com/api/publish/v2/upload/multipart/init |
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
| appId | Yes | String(32) | App ID. |
| fileName | Yes | String(256) | Original file name, including the file name extension. |
| contentType | No | String | Object content type. This parameter complies with the standard HTTP **Content-Type** format. Example: **image/jpeg** If this parameter is left empty, the value **application/octet-stream** is used by default. |
| releaseType | No | Integer | App release type. The options are as follows: **1**: full release**6**: HarmonyOS test release (API version 10 or later) |
| chineseMainlandFlag | No | Integer | Indicates whether to distribute the package to the Chinese mainland. The options are as follows: **0**: no**1**: yes |

#### Response Parameters

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| ret | Yes | [ConnectRet](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-data-connectret-0000002273607369) | Result code and description. |
| objectId | Yes | String(128) | Generated object ID. This ID is used during [obtaining chunk upload URLs](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-uploadurl-0000002236041490). |
| nspPartMinSize | Yes | Integer(64) | Minimum size of a chunk. Unit: bytes Default value: **5,242,880** (that is, 5 MB) |
| nspPartMaxSize | Yes | Integer(64) | Maximum size of a chunk. Unit: bytes Default value: **1,073,741,824** (that is, 1024 MB) |
| nspUploadId | Yes | String(128) | File upload ID. This ID is used during [obtaining chunk upload URLs](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-uploadurl-0000002236041490). |
