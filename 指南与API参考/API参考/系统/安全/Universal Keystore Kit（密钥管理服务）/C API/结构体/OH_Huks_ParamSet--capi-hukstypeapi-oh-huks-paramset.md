---
title: "OH_Huks_ParamSet"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-paramset
fileName: capi-hukstypeapi-oh-huks-paramset
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Universal Keystore Kit（密钥管理服务） > C API > 结构体"
updated: "2026-11-30 07:26:22"
---
# OH_Huks_ParamSet

```
struct OH_Huks_ParamSet {...}
```

#### 概述

定义参数集的结构体类型。

**起始版本：** 9

**相关模块：** [HuksTypeApi](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hukstypeapi)

**所在头文件：** [native_huks_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-huks-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t paramSetSize | 参数集的内存大小。 |
| uint32_t paramsCnt | 参数的个数。 |
| struct [OH_Huks_Param](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-param) params[] | 参数数组。 |
