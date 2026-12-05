---
title: "OH_Huks_Result"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-result
fileName: capi-hukstypeapi-oh-huks-result
lang: en
section: "Guides and API references > API references > System > Security > Universal Keystore Kit > C APIs > Structs"
updated: "2026-12-02 12:02:20"
---
# OH_Huks_Result

```
struct OH_Huks_Result {...}
```

#### Overview

Defines the returned data, including a status code and related description.

**Since**: 9

**Related module**: [HuksTypeApi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi)

**Header file**: [native_huks_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t errorCode | Status code. For details, see [OH_Huks_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h#oh_huks_errcode). |
| const char *errorMsg | Description of the status code. |
| uint8_t *data | Other data. |
