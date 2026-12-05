---
title: "OH_CM_CredentialDetailList"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-certmanagertype-oh-cm-credentialdetaillist
fileName: capi-certmanagertype-oh-cm-credentialdetaillist
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Device Certificate Kit（设备证书服务） > C API > 结构体"
updated: "2026-11-30 07:26:13"
---
# OH_CM_CredentialDetailList

```
typedef struct {...} OH_CM_CredentialDetailList
```

#### 概述

定义证书凭据详情列表的结构体类型。

**起始版本：** 22

**相关模块：** [CertManagerType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-certmanagertype)

**所在头文件：** [cm_native_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-cm-native-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t credentialCount | 表示证书凭据详情的个数。 |
| [OH_CM_Credential](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-certmanagertype-oh-cm-credential) *credential | 表示证书凭据详情列表。 |
