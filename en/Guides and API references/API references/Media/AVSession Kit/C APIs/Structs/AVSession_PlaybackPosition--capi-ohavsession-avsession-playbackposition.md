---
title: "AVSession_PlaybackPosition"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohavsession-avsession-playbackposition
fileName: capi-ohavsession-avsession-playbackposition
lang: en
section: "Guides and API references > API references > Media > AVSession Kit > C APIs > Structs"
updated: "2026-12-02 11:54:03"
---
# AVSession_PlaybackPosition

```
typedef struct AVSession_PlaybackPosition {...} AVSession_PlaybackPosition
```

#### Overview

The struct describes the information related to the playback position.

**Since**: 13

**Related module**: [OHAVSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohavsession)

**Header file**: [native_avplaybackstate.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avplaybackstate-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int64_t elapsedTime | Elapsed time, in ms. |
| int64_t updateTime | Updated time, in ms. |
