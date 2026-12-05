---
title: "OH_Huks_KeyMaterialEcc"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-keymaterialecc
fileName: capi-hukstypeapi-oh-huks-keymaterialecc
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Universal Keystore Kit（密钥管理服务） > C API > 结构体"
updated: "2026-11-30 07:26:35"
---
# OH_Huks_KeyMaterialEcc

```
struct OH_Huks_KeyMaterialEcc {...}
```

#### 概述

定义ECC密钥的结构体类型。

**起始版本：** 9

**相关模块：** [HuksTypeApi](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hukstypeapi)

**所在头文件：** [native_huks_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-huks-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| enum [OH_Huks_KeyAlg](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-huks-type-h#oh_huks_keyalg) keyAlg | 密钥的算法类型。 |
| uint32_t keySize | 密钥的长度，单位：Bit。 |
| uint32_t xSize | x值的长度，单位：Byte。 |
| uint32_t ySize | y值的长度，单位：Byte。 |
| uint32_t zSize | z值的长度，单位：Byte。 |
