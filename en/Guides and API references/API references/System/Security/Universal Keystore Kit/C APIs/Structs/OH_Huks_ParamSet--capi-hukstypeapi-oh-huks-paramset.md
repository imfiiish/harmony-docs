---
title: "OH_Huks_ParamSet"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-paramset
fileName: capi-hukstypeapi-oh-huks-paramset
lang: en
section: "Guides and API references > API references > System > Security > Universal Keystore Kit > C APIs > Structs"
updated: "2026-12-02 12:02:28"
---
# OH_Huks_ParamSet

```
struct OH_Huks_ParamSet {...}
```

#### Overview

Defines the struct of a parameter set.

**Since**: 9

**Related module**: [HuksTypeApi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi)

**Header file**: [native_huks_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t paramSetSize | Memory size of the parameter set. |
| uint32_t paramsCnt | Number of parameters in the parameter set. |
| struct [OH_Huks_Param](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-param) params[] | Array of parameters. |
