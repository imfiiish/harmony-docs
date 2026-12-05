---
title: "CommonUrlInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-data-commonurlinfo-0000002272577809
fileName: agc-help-upload-api-data-commonurlinfo-0000002272577809
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Open Capabilities of AppGallery Connect > AppGallery Connect API > Upload Management API Reference > Data Models"
updated: "2025-09-24 05:44:14"
---
# CommonUrlInfo

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| objectId | Yes | String | Object ID of a file on the file server. |
| url | Yes | String | File upload URL. Format: https://*{Domain name}*.com/*{Object ID}* |
| method | Yes | String | HTTP request method. The method field returned by the API for obtaining the file upload URL is always set to **PUT**. |
| headers | No | Map<String,String> | Header parameters required for uploading a file to the file server using the file upload URL, provided in JSON format. Format: {"Authorization":"***","x-amz-content-sha256":"***","x-amz-date":"***","Host":"***","user-agent":"***","Content-Type":"***"} For details, please refer to [Uploading a File](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-upload-file-0000002271160621). |
