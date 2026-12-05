---
title: "OH_Huks_KeyInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-keyinfo
fileName: capi-hukstypeapi-oh-huks-keyinfo
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Universal Keystore Kit（密钥管理服务） > C API > 结构体"
updated: "2026-11-30 07:26:29"
---
# OH_Huks_KeyInfo

```
struct OH_Huks_KeyInfo {...}
```

#### 概述

定义密钥信息的结构体类型。

**起始版本：** 9

**相关模块：** [HuksTypeApi](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hukstypeapi)

**所在头文件：** [native_huks_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-huks-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| struct [OH_Huks_Blob](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) alias | 密钥的别名。 |
| struct [OH_Huks_ParamSet](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-paramset) *paramSet | 指向密钥参数集的指针。 |
