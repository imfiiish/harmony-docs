---
title: "avimage_generator_base.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avimage-generator-base-h
fileName: capi-avimage-generator-base-h
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Header Files"
updated: "2026-12-02 11:54:02"
---
# avimage_generator_base.h

#### Overview

The file declares the enums used by the AVImageGenerator.

**File to include**: <multimedia/player_framework/avimage_generator_base.h>

**Library**: libavimage_generator.so

**System capability**: SystemCapability.Multimedia.Media.AVImageGenerator

**Since**: 18

**Related module**: [AVImageGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avimagegenerator)

#### Summary

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_AVImageGenerator_QueryOptions](#oh_avimagegenerator_queryoptions) | OH_AVImageGenerator_QueryOptions | Enumerates the mappings between time points and frames during video frame query. |

#### Enum Description

#### OH_AVImageGenerator_QueryOptions

```
enum OH_AVImageGenerator_QueryOptions
```

**Description**

Enumerates the mappings between time points and frames during video frame query.

**System capability**: SystemCapability.Multimedia.Media.AVImageGenerator

**Since**: 18

| Enum Item | Description |
| --- | --- |
| OH_AVIMAGE_GENERATOR_QUERY_NEXT_SYNC = 0 | Extracts the key frame at or next to the specified time. |
| OH_AVIMAGE_GENERATOR_QUERY_PREVIOUS_SYNC = 1 | Extracts the key frame at or prior to the specified time. |
| OH_AVIMAGE_GENERATOR_QUERY_CLOSEST_SYNC = 2 | Extracts the key frame closest to the specified time. |
| OH_AVIMAGE_GENERATOR_QUERY_CLOSEST = 3 | Extracts the frame (not necessarily a key frame) closest to the specified time. |
