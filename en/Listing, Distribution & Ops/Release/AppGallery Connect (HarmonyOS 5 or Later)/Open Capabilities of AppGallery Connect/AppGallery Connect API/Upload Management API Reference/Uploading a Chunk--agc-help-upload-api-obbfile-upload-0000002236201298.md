---
title: "Uploading a Chunk"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-upload-0000002236201298
fileName: agc-help-upload-api-obbfile-upload-0000002236201298
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Open Capabilities of AppGallery Connect > AppGallery Connect API > Upload Management API Reference"
updated: "2025-09-24 05:44:11"
---
# Uploading a Chunk

#### Function

This API is used to upload a chunk to the AppGallery Connect server. Only one chunk can be uploaded at a time. Multiple chunks can be uploaded one by one.

Callers of this API include account holders, administrators, app administrators, and operations personnel.

#### Prototype

|  |  |
| --- | --- |
| Protocol | Request method specified by the **method** parameter returned by the API for [obtaining chunk upload URLs](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-uploadurl-0000002236041490). |
| Direction | Your server -> Huawei server |
| URL | Chunk upload URL, which corresponds to the **url** parameter in **FilePartUploadInfo** returned by the API for [obtaining chunk upload URLs](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-uploadurl-0000002236041490). |
| Data Format | Request: Content-Type: application/octet-stream Response: Content-Type: application/json |

#### Request Parameters

#### Header

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Authorization | Yes | String | Authorization information. This parameter corresponds to **Authorization** in the **headers** parameter returned by the API for [obtaining chunk upload URLs](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-uploadurl-0000002236041490). |
| x-amz-content-sha256 | Yes | String | SHA-256 hash value of the file content. This parameter corresponds to **x-amz-content-sha256** in the **headers** parameter returned by the API for [obtaining chunk upload URLs](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-uploadurl-0000002236041490). |
| x-amz-date | Yes | String | File upload URL generation time. This parameter corresponds to **x-amz-date** in the **headers** parameter returned by the API for [obtaining chunk upload URLs](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-uploadurl-0000002236041490). |
| Host | Yes | String | Address of the server to which the file is to be uploaded. This parameter corresponds to **Host** in the **headers** parameter returned by the API for [obtaining chunk upload URLs](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-uploadurl-0000002236041490). |
| Content-Type | Yes | String | Object content type. This parameter corresponds to **Content-Type** in the **headers** parameter returned by the API for [obtaining chunk upload URLs](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-uploadurl-0000002236041490). |

#### Body

The request body must contain the chunk content in binary format, with **Content-Type** set to **application/octet-stream**. The file size must match the value of **length** specified when the API for obtaining the upload URL is called and must not exceed 100 MB.

#### Response Parameters

If the HTTP status code 200 is returned, the upload is successful. In this case, the response header will contain the following parameters.

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| ETag | Yes | String(header) | Value of **ETag** in the response header. The value varies depending on the chunk and will be used for chunk merging. |

If the HTTP status code is not 200, the upload failed. Check whether the request parameters are correct when the API for [obtaining chunk upload URLs](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-uploadurl-0000002236041490).
