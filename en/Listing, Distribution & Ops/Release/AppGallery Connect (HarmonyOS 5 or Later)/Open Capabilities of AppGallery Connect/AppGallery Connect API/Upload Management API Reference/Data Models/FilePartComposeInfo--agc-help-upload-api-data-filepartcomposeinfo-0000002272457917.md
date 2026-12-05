---
title: "FilePartComposeInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-data-filepartcomposeinfo-0000002272457917
fileName: agc-help-upload-api-data-filepartcomposeinfo-0000002272457917
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Open Capabilities of AppGallery Connect > AppGallery Connect API > Upload Management API Reference > Data Models"
updated: "2025-09-24 05:44:14"
---
# FilePartComposeInfo

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| partObjectId | Yes | String(64) | Chunk object ID. The value of this parameter must be the same as that of **partObjectId** returned by the API for [obtaining chunk upload URLs](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-uploadurl-0000002236041490). |
| etag | Yes | String(64) | Value of **Etag** returned for a chunk when the API for [uploading a chunk](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-obbfile-upload-0000002236201298) is called. |
