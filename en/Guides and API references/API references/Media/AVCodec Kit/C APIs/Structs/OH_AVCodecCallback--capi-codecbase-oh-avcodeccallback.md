---
title: "OH_AVCodecCallback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-codecbase-oh-avcodeccallback
fileName: capi-codecbase-oh-avcodeccallback
lang: en
section: "Guides and API references > API references > Media > AVCodec Kit > C APIs > Structs"
updated: "2026-12-02 11:54:04"
---
# OH_AVCodecCallback

```
typedef struct OH_AVCodecCallback {...} OH_AVCodecCallback
```

#### Overview

The struct defines all the asynchronous callback function pointers of an OH_AVCodec instance. To ensure the normal running of OH_AVCodec, you must register the instance of this struct with the OH_AVCodec instance and process the information reported by the callback function.

For details about the development guide, see step 4 in surface mode or step 3 in buffer mode in [Video Encoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-encoding).

**Since**: 11

**Related module**: [CodecBase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-codecbase)

**Header file**: [native_avcodec_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_AVCodecOnError](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-base-h#oh_avcodeconerror) onError | Callback used to report a codec operation error. |
| [OH_AVCodecOnStreamChanged](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-base-h#oh_avcodeconstreamchanged) onStreamChanged | Callback used to report a codec stream change. |
| [OH_AVCodecOnNeedInputBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-base-h#oh_avcodeconneedinputbuffer) onNeedInputBuffer | Callback used to report input data required. |
| [OH_AVCodecOnNewOutputBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-base-h#oh_avcodeconnewoutputbuffer) onNewOutputBuffer | Callback used to report output data generated. |
