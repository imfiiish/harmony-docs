---
title: "OH_AudioDataArray"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudiosuite-oh-audiodataarray
fileName: capi-ohaudiosuite-oh-audiodataarray
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Structs"
updated: "2026-12-02 11:54:41"
---
# OH_AudioDataArray

```
typedef struct OH_AudioDataArray {...} OH_AudioDataArray
```

#### Overview

Defines the output data description of the multi-channel output rendering API. When a multi-output effect node exists in the pipeline, the processed audio data is obtained through the multi-channel output rendering API.

**Since**: 22

**Related module**: [OHAudioSuite](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudiosuite)

**Header file**: [native_audio_suite_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| void **audioDataArray | Address of the output audio data. |
| int32_t arraySize | Number of elements in the audioDataArray array. |
| int32_t requestFrameSize | Memory size pointed to by each address in the audioDataArray array, in bytes. Ensure that the memory size pointed to by each address complies with the requestFrameSize field definition. |
