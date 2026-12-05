---
title: "Obtaining the File Upload URL"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-upload-url-0000002236201294
fileName: agc-help-upload-api-upload-url-0000002236201294
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Open Capabilities of AppGallery Connect > AppGallery Connect API > Upload Management API Reference"
updated: "2026-04-03 06:34:14"
---
# Obtaining the File Upload URL

#### Function

This API is used to obtain the upload URLs of files including images, videos, and APP and PDF files to be uploaded to AppGallery Connect.

Currently, this API can obtain the upload URLs of app packages in APP format (HarmonyOS apps or atomic services).

Callers of this API include account holders, administrators, app administrators, and operations personnel.

#### Prototype

|  |  |
| --- | --- |
| Protocol | HTTPS GET |
| Direction | Your server -> Huawei server |
| URL | https://connect-api.cloud.huawei.com/api/publish/v2/upload-url/for-obs |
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
| fileName | Yes | String(256) | Original file name, including the file name extension. This parameter is used to obtain the original file name extension when the upload URL is generated. |
| sha256 | No | String(64) | SHA-256 hash value of the file content. If this parameter is passed, the integrity of the uploaded file will be verified.If this parameter is not passed, verification will not be performed. |
| contentLength | Yes | Integer | File size. Unit: bytes |
| releaseType | No | Integer | App release type. The options are as follows: **1**: full release **6**: HarmonyOS test release (API version 10 or later) Default value: **1** |
| chineseMainlandFlag | No | Integer | Indicates whether to distribute the package to the Chinese mainland. The options are as follows: **0**: no**1**: yes NOTE: If your registration location is not the Chinese mainland, the **chineseMainlandFlag** parameter is mandatory. |

#### Response Parameters

The validity period of the obtained upload URL is about 5 minutes. After the validity period expires, you need to obtain the URL again.

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| ret | Yes | [ConnectRet](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-data-connectret-0000002273607369) | Result code and description. |
| urlInfo | Yes | [CommonUrlInfo](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-data-commonurlinfo-0000002272577809) | File upload information, including the request method, file upload URL, and request header. |
