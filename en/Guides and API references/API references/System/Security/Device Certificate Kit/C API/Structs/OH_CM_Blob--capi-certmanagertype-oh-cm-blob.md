---
title: "OH_CM_Blob"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-certmanagertype-oh-cm-blob
fileName: capi-certmanagertype-oh-cm-blob
lang: en
section: "Guides and API references > API references > System > Security > Device Certificate Kit > C API > Structs"
updated: "2026-12-02 12:02:06"
---
# OH_CM_Blob

```
typedef struct {...} OH_CM_Blob
```

#### Overview

Defines a struct for a binary large object (BLOB).

**Since**: 22

**Related module**: [CertManagerType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-certmanagertype)

**Header file**: [cm_native_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cm-native-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t size | Data size, in bytes. |
| uint8_t *data | Pointer to the memory in which the data is stored. |
