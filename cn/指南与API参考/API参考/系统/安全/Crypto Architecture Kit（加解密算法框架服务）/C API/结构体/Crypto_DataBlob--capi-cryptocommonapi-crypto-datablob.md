---
title: "Crypto_DataBlob"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-cryptocommonapi-crypto-datablob
fileName: capi-cryptocommonapi-crypto-datablob
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Crypto Architecture Kit（加解密算法框架服务） > C API > 结构体"
updated: "2026-11-30 07:25:57"
---
# Crypto_DataBlob

```
typedef struct Crypto_DataBlob {...} Crypto_DataBlob
```

#### 概述

加解密数据结构体。

**起始版本：** 12

**相关模块：** [CryptoCommonApi](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-cryptocommonapi)

**所在头文件：** [crypto_common.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-crypto-common-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint8_t *data | 数据缓冲区。 |
| size_t len | 数据长度。 |
