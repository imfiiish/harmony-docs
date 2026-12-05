---
title: "OH_AVCodecAsyncCallback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-codecbase-oh-avcodecasynccallback
fileName: capi-codecbase-oh-avcodecasynccallback
lang: en
section: "Guides and API references > API references > Media > AVCodec Kit > C APIs > Structs"
updated: "2026-12-02 11:54:03"
---
# OH_AVCodecAsyncCallback

```
typedef struct OH_AVCodecAsyncCallback {...} OH_AVCodecAsyncCallback
```

#### Overview

The struct defines all the asynchronous callback function pointers of an OH_AVCodec instance. To ensure the normal running of OH_AVCodec, you must register the instance of this struct with the OH_AVCodec instance and process the information reported by the callback function.

**Since**: 9

**Deprecated from**: 11

**Substitute**: [OH_AVCodecCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-codecbase-oh-avcodeccallback)

**Related module**: [CodecBase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-codecbase)

**Header file**: [native_avcodec_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_AVCodecOnError](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-base-h#oh_avcodeconerror) onError | Callback used to report a codec operation error. |
| [OH_AVCodecOnStreamChanged](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-base-h#oh_avcodeconstreamchanged) onStreamChanged | Callback used to report a codec stream change. |
| [OH_AVCodecOnNeedInputData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-base-h#oh_avcodeconneedinputdata) onNeedInputData | Callback used to report input data required. |
| [OH_AVCodecOnNewOutputData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-base-h#oh_avcodeconnewoutputdata) onNeedOutputData | Callback used to report output data generated. |
