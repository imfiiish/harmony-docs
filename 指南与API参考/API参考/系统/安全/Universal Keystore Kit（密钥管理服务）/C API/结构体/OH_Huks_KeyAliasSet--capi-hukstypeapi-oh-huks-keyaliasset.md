---
title: "OH_Huks_KeyAliasSet"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-keyaliasset
fileName: capi-hukstypeapi-oh-huks-keyaliasset
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Universal Keystore Kit（密钥管理服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# OH_Huks_KeyAliasSet

```
struct OH_Huks_KeyAliasSet {...}
```

#### 概述

定义密钥别名集的结构体类型。

**起始版本：** 20

**相关模块：** [HuksTypeApi](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hukstypeapi)

**所在头文件：** [native_huks_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-huks-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t aliasesCnt | 密钥别名集个数。 |
| struct [OH_Huks_Blob](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *aliases | 指向密钥别名集数据的指针。 |
