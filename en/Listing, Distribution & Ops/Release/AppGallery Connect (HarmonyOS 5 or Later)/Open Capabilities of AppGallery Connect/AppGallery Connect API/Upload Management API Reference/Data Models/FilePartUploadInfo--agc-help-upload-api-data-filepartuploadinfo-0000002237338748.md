---
title: "FilePartUploadInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-data-filepartuploadinfo-0000002237338748
fileName: agc-help-upload-api-data-filepartuploadinfo-0000002237338748
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Open Capabilities of AppGallery Connect > AppGallery Connect API > Upload Management API Reference > Data Models"
updated: "2025-09-24 05:44:14"
---
# FilePartUploadInfo

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| url | Yes | String | Chunk upload URL. The validity period of an upload URL is 4 minutes. Upload a chunk by calling the API for [uploading a chunk](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-upload-0000002236201298) within the period. |
| method | Yes | String | HTTP request method used for uploading chunks. Default value: **PUT** |
| partObjectId | Yes | String | Chunk object ID. The value can be an empty string. |
| headers | Yes | String | Header parameters required for uploading a chunk using the chunk upload URL, provided in JSON format. Format: {"Authorization":"***","x-amz-content-sha256":"***","x-amz-date":"***","Host":"***","Content-Type":"***"} For details, please refer to [Uploading a Chunk](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-upload-0000002236201298). |
