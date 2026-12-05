---
title: "MetadataOutput_Callbacks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-metadataoutput-callbacks
fileName: capi-oh-camera-metadataoutput-callbacks
lang: en
section: "Guides and API references > API references > Media > Camera Kit > C APIs > Structs"
updated: "2026-12-02 11:54:42"
---
# MetadataOutput_Callbacks

```
typedef struct MetadataOutput_Callbacks {...} MetadataOutput_Callbacks
```

#### Overview

The struct describes the callbacks related to metadata output.

**Since**: 11

**Related module**: [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

**Header file**: [metadata_output.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-metadata-output-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_MetadataOutput_OnMetadataObjectAvailable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-metadata-output-h#oh_metadataoutput_onmetadataobjectavailable) onMetadataObjectAvailable | Callback to report the metadata output result. |
| [OH_MetadataOutput_OnError](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-metadata-output-h#oh_metadataoutput_onerror) onError | Callback to report a metadata output error. |
