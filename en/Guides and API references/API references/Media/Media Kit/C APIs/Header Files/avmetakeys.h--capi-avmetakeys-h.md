---
title: "avmetakeys.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetakeys-h
fileName: capi-avmetakeys-h
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Header Files"
updated: "2026-12-02 11:54:40"
---
# avmetakeys.h

#### Overview

Defines audio and video metadata keys.

**File to include**: <multimedia/player_framework/avmetakeys.h>

**Library**: libavmedia_base.so

**System capability**: SystemCapability.Multimedia.Media.Core

**Since**: 23

**Related module**: [AVMediaBase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmediabase)

#### Total

#### Variables

| Name | Description |
| --- | --- |
| const char * OH_AVMETA_KEY_TRACK_INDEX | Track index. The value type is int32_t. **Since**: 23 |
| const char * OH_AVMETA_KEY_TRACK_TYPE | Track type. The value type is int32_t. **Since**: 23 |
| const char * OH_AVMETA_KEY_MIME_TYPE | MIME type of the codec. The value type is string. **Since**: 23 |
| const char * OH_AVMETA_KEY_DURATION | Media duration, in microseconds. The value type is int64_t. **Since**: 23 |
| const char * OH_AVMETA_KEY_BITRATE | Bit rate, in bit/s. The value type is int64_t. **Since**: 23 |
| const char * OH_AVMETA_KEY_FRAME_RATE | Video frame rate (number of frames per 100 seconds). The value type is double. **Since**: 23 |
| const char * OH_AVMETA_KEY_WIDTH | Video width, in pixels. The value type is int32_t. **Since**: 23 |
| const char * OH_AVMETA_KEY_HEIGHT | Video height, in pixels. The value type is int32_t. **Since**: 23 |
| const char * OH_AVMETA_KEY_CHANNEL_COUNT | Number of audio channels. The value type is int32_t. **Since**: 23 |
| const char * OH_AVMETA_KEY_SAMPLE_RATE | Audio sampling rate, in Hz. The value type is int32_t. **Since**: 23 |
| const char * OH_AVMETA_KEY_SAMPLE_DEPTH | Audio sampling depth, in bits. The value type is int32_t. **Since**: 23 |
| const char * OH_AVMETA_KEY_LANGUAGE | Language ID. The value type is string. **Since**: 23 |
| const char * OH_AVMETA_KEY_TRACK_NAME | Track name. The value type is string. **Since**: 23 |
| const char * OH_AVMETA_KEY_HDR_TYPE | HDR type. The value type is int32_t. **Since**: 23 |
| const char * OH_AVMETA_KEY_ORIGINAL_WIDTH | Original video width. The value type is int32_t. **Since**: 23 |
| const char * OH_AVMETA_KEY_ORIGINAL_HEIGHT | Original video height. The value type is int32_t. **Since**: 23 |
| const char * OH_AVMETA_KEY_REF_TRACK_IDS | List of referenced track IDs, which is used only for the metadata extractor. **Since**: 23 |
| const char * OH_AVMETA_KEY_TRACK_REF_TYPE | Track reference type, which is used only for the metadata extractor. **Since**: 23 |
