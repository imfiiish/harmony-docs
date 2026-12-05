---
title: "OH_NativeBundle_ModuleMetadata"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-bundle-oh-nativebundle-modulemetadata
fileName: capi-native-bundle-oh-nativebundle-modulemetadata
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > C APIs > Structs"
updated: "2026-12-02 11:58:23"
---
# OH_NativeBundle_ModuleMetadata

```
typedef struct OH_NativeBundle_ModuleMetadata {...} OH_NativeBundle_ModuleMetadata
```

#### Overview

The struct describes the metadata of a module.

**Since**: 20

**Related module**: [Native_Bundle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-bundle)

**Header file**: [native_interface_bundle.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-bundle-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char* moduleName | Pointer to the module name. |
| [OH_NativeBundle_Metadata*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-bundle-oh-nativebundle-metadata) metadataArray | Pointer to an array containing the module's metadata. |
| size_t metadataArraySize | Size of the metadata array of the module. It must be used together with metadataArray and should be equal to the actual number of elements in the metadataArray array. An incorrect value may cause array out-of-bounds access or abnormal data access. |
