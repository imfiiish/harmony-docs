---
title: "OH_Huks_Result"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-result
fileName: capi-hukstypeapi-oh-huks-result
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Universal Keystore Kit（密钥管理服务） > C API > 结构体"
updated: "2026-11-30 07:26:13"
---
# OH_Huks_Result

```
struct OH_Huks_Result {...}
```

#### 概述

表示状态返回数据，包括返回码和消息。

**起始版本：** 9

**相关模块：** [HuksTypeApi](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hukstypeapi)

**所在头文件：** [native_huks_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-huks-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t errorCode | 状态返回码，参考[OH_Huks_ErrCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-huks-type-h#oh_huks_errcode)。 |
| const char *errorMsg | 对状态返回码的说明信息。 |
| uint8_t *data | 其他返回数据。 |
