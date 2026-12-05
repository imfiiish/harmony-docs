---
title: "OH_Huks_Param"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-param
fileName: capi-hukstypeapi-oh-huks-param
lang: en
section: "Guides and API references > API references > System > Security > Universal Keystore Kit > C APIs > Structs"
updated: "2026-12-02 12:02:27"
---
# OH_Huks_Param

```
struct OH_Huks_Param {...}
```

#### Overview

Defines the types of the parameters in a parameter set.

**Since**: 9

**Related module:** [HuksTypeApi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi)

**Header file**: [native_huks_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t tag | Tag value. |
| union { bool boolParam; int32_t int32Param; uint32_t uint32Param; uint64_t uint64Param; [struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) blob; } | **boolParam**: Boolean parameter. **int32Param**: The parameter is of the int32_t type. **uint32Param**: The parameter is of the uint32_t type. **uint64Param**: The parameter is of the uint64_t type. **blob**: The parameter is of the OH_Huks_Blob type. |
