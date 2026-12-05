---
title: "Uploading a File"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-upload-file-0000002271160621
fileName: agc-help-upload-api-upload-file-0000002271160621
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Open Capabilities of AppGallery Connect > AppGallery Connect API > Upload Management API Reference"
updated: "2025-09-24 05:44:09"
---
# Uploading a File

#### Function

This API is used to upload a file from your client or server to AppGallery Connect.

HTTPS is used for APIs between the browser or client and the server. The Content-Type header must be in the application/octet-stream format. Files must be encoded in application/octet-stream format and attached to an HTTPS packet.

Currently, this API can upload app packages in APP format (HarmonyOS apps or atomic services).

Callers of this API include account holders, administrators, app administrators, and operations personnel.

#### Restrictions

- The file size must not exceed 4 GB for a HarmonyOS app package and 10 MB for an atomic service package, both in APP format.
- The file name extension must be the same as that in the request in Obtaining the File Upload URL.
- User profile pictures must be encrypted for storage.

#### Prototype

|  |  |
| --- | --- |
| Protocol | HTTPS PUT |
| Direction | Your server -> Huawei server |
| URL | URL obtained in [Obtaining the File Upload URL](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-upload-url-0000002236201294). |
| Data Format | Request: Content-Type: application/octet-stream Response: Content-Type: application/json |

#### Request Parameters

#### header

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Authorization | Yes | String | Authorization information. This parameter corresponds to **Authorization** in the **headers** parameter returned by the API for [obtaining the file upload URL](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-upload-url-0000002236201294). |
| x-amz-content-sha256 | Yes | String | SHA-256 hash value of the file object content. This parameter corresponds to **x-amz-content-sha256** in the **headers** parameter returned by the API for [obtaining the file upload URL](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-upload-url-0000002236201294). |
| x-amz-date | Yes | String | File upload URL generation time. This parameter corresponds to **x-amz-date** in the **headers** parameter returned by the API for [obtaining the file upload URL](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-upload-url-0000002236201294). |
| Host | Yes | String | Address of the server to which the file is to be uploaded. This parameter corresponds to **Host** in the **headers** parameter returned by the API for [obtaining the file upload URL](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-upload-url-0000002236201294). |
| user-agent | Yes | String | User agent. This parameter corresponds to **user-agent** in the **headers** parameter returned by the API for [obtaining the file upload URL](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-upload-url-0000002236201294). |
| Content-Type | Yes | String | Object content type. This parameter corresponds to **Content-Type** in the **headers** parameter returned by the API for [obtaining the file upload URL](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-upload-url-0000002236201294). |

#### Body

The request body contains the file content in binary mode. The corresponding **Content-Type** is **application/octet-stream**. The file size must be the same as the value of **contentLength** set when the upload URL is obtained.

#### Response Parameters

If the API returns the HTTP status code 200, the file is successfully uploaded.
