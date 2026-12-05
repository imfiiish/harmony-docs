---
title: "FilePartInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-upload-api-data-filepartinfo-0000002237498540
fileName: agc-help-upload-api-data-filepartinfo-0000002237498540
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Open Capabilities of AppGallery Connect > AppGallery Connect API > Upload Management API Reference > Data Models"
updated: "2025-09-24 05:44:14"
---
# FilePartInfo

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| sha256 | No | String(64) | SHA-256 value of a chunk. |
| length | Yes | Integer(64) | Chunk size. Unit: bytes The value must be the same as the actual size of a chunk. The maximum size of a single chunk is 100 MB. |
