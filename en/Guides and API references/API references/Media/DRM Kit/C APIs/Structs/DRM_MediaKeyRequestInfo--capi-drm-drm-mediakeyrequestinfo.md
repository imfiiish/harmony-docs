---
title: "DRM_MediaKeyRequestInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm-drm-mediakeyrequestinfo
fileName: capi-drm-drm-mediakeyrequestinfo
lang: en
section: "Guides and API references > API references > Media > DRM Kit > C APIs > Structs"
updated: "2026-12-02 11:53:59"
---
# DRM_MediaKeyRequestInfo

```
typedef struct DRM_MediaKeyRequestInfo {...} DRM_MediaKeyRequestInfo
```

#### Overview

The struct describes the information about a media key request.

**Since**: 11

**Related module**: [Drm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm)

**Header file**: [native_drm_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-drm-common-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [DRM_MediaKeyType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-drm-common-h#drm_mediakeytype) type | Media key type, which specifies the purpose of the requested key. The value is MEDIA_KEY_TYPE_ONLINE (online streaming) or MEDIA_KEY_TYPE_OFFLINE (offline playback). |
| int32_t initDataLen | Length of the initialization data, indicating the number of valid data bytes in the initData array. The unit is byte, and the value range is [1, MAX_INIT_DATA_LEN]. |
| uint8_t initData[MAX_INIT_DATA_LEN] | Initialization data, which contains data in the Protection System Specific Header (PSSH) format of the DRM content protection system. It is usually extracted from the PSSH box of the media content and must be base64-decoded before being passed in. The array length is defined by the MAX_INIT_DATA_LEN macro. |
| char mimeType[MAX_MIMETYPE_LEN] | MIME type of the media content, used to identify the format of the media content. Common values include "video/mp4" and "video/webm". The specific supported types are determined by the DRM solution. The array length is defined by the MAX_MIMETYPE_LEN macro. |
| uint32_t optionsCount | Number of option data entries, indicating the number of valid elements in the optionName and optionData arrays. The value range is [0, MAX_MEDIA_KEY_REQUEST_OPTION_COUNT]. |
| char optionName[MAX_MEDIA_KEY_REQUEST_OPTION_COUNT][MAX_MEDIA_KEY_REQUEST_OPTION_NAME_LEN] | Array of option names, where each row stores the name of an option. The option names are defined by the DRM solution and are used to pass specific request parameters. The array dimensions are defined by the MAX_MEDIA_KEY_REQUEST_OPTION_COUNT and MAX_MEDIA_KEY_REQUEST_OPTION_NAME_LEN macros. |
| char optionData[MAX_MEDIA_KEY_REQUEST_OPTION_COUNT][MAX_MEDIA_KEY_REQUEST_OPTION_DATA_LEN] | Array of option data, where each row stores the option value corresponding to optionName. The array dimensions are defined by the MAX_MEDIA_KEY_REQUEST_OPTION_COUNT and MAX_MEDIA_KEY_REQUEST_OPTION_DATA_LEN macros. |
