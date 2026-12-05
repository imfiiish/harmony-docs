---
title: "MediaLibrary_RequestId"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestid
fileName: capi-mediaassetmanager-medialibrary-requestid
lang: en
section: "Guides and API references > API references > Media > Media Library Kit > C APIs > Structs"
updated: "2026-12-02 11:54:00"
---
# MediaLibrary_RequestId

```
typedef struct MediaLibrary_RequestId {...} MediaLibrary_RequestId
```

#### Overview

Defines a struct for the request ID.

A value of this type is returned when a media asset is requested.

The request ID can be used to cancel the corresponding media asset request.

If a request fails, an all-zero value, for example, **00000000-0000-0000-0000-000000000000** is returned.

**Since**: 12

**Related module**: [MediaAssetManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager)

**Header file**: [media_asset_base_capi.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char requestId[UUID_STR_MAX_LENGTH] | Request ID, which is used to identify a media library resource request and can be used to cancel the request. |
