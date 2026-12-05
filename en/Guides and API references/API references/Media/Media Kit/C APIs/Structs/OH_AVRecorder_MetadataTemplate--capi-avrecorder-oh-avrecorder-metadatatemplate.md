---
title: "OH_AVRecorder_MetadataTemplate"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avrecorder-oh-avrecorder-metadatatemplate
fileName: capi-avrecorder-oh-avrecorder-metadatatemplate
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Structs"
updated: "2026-12-02 11:54:21"
---
# OH_AVRecorder_MetadataTemplate

```
typedef struct OH_AVRecorder_MetadataTemplate {...} OH_AVRecorder_MetadataTemplate
```

#### Overview

Defines the basic template of metadata during audio and video recording. Metadata is organized in key-value pair format. This struct is applicable to scenarios where custom metadata (such as title, author, and description) needs to be added to the recording output, facilitating the classification, retrieval, and management of recorded files. You can use the [OH_AVRecorder_Prepare](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avrecorder-h#oh_avrecorder_prepare) API of AVRecorder to set the metadata in this struct to the recording output file.

**Since**: 18

**Related module**: [AVRecorder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avrecorder)

**Header file**: [avrecorder_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avrecorder-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char *key | Metadata key. |
| char *value | Metadata value. |
