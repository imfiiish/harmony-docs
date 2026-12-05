---
title: "AVPlayerCallback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-avplayercallback
fileName: capi-avplayer-avplayercallback
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Structs"
updated: "2026-12-02 11:54:07"
---
# AVPlayerCallback

```
typedef struct AVPlayerCallback {...} AVPlayerCallback
```

#### Overview

**AVPlayerCallback** is a callback management struct of AVPlayer, which contains the callback function pointers for playback process information **OH_AVPlayerOnInfo** and error information **OH_AVPlayerOnError**. An application needs to register this instance struct with the OH_AVPlayer instance and process the information reported by the callbacks to ensure the normal operation of AVPlayer. By registering these callbacks, developers can monitor the playback status of AVPlayer in real time, obtain playback process information (such as buffering progress and playback position) and error events, and respond to and handle various events during the playback process in a timely manner. This is suitable for scenarios that require fine-grained control and monitoring of the playback process.

**Since**: 11

**Deprecated from**: 12

**Substitute:** [OH_AVPlayerOnInfoCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#oh_avplayeroninfocallback) or [OH_AVPlayerOnErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#oh_avplayeronerrorcallback).

**Related module**: [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer)

**Header file**: [avplayer_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| OH_AVPlayerOnInfo onInfo | Monitors the AVPlayer process information. This callback must be registered with the AVPlayer instance before use. For details, see [OH_AVPlayerOnInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#oh_avplayeroninfo). **Since:** 11 **Deprecated:** 12 **Alternative API:** [OH_AVPlayerOnInfoCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#oh_avplayeroninfocallback) |
| OH_AVPlayerOnError onError | Monitors AVPlayer operation errors. This callback must be registered with the AVPlayer instance before use. The callback signature is OH_AVPlayerOnError. For details about the callback parameters, see [OH_AVPlayerOnError](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#oh_avplayeronerror). **Since:** 11 **Deprecated:** 12 **Alternative API:** [OH_AVPlayerOnErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#oh_avplayeronerrorcallback) |
