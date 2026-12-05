---
title: "HMAC介绍及算法规格"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/huks-hmac-overview
fileName: huks-hmac-overview
lang: cn
section: "指南与API参考 > 指南 > 系统 > 安全 > Universal Keystore Kit（密钥管理服务） > 本地密钥管理 > 密钥使用 > HMAC"
updated: "2026-11-30 07:15:13"
---
# HMAC介绍及算法规格

MAC（Message Authentication Code）提供了一种在不可靠介质上检验传输或存储信息完整性的方法，HMAC是密钥相关的哈希运算消息认证码（Hash-based Message Authentication Code），是一种基于Hash函数和密钥进行消息认证的方法。HMAC可以与任何加密哈希函数（例如SHA256、SM3等）结合使用，HUKS支持了HMAC结合主流的摘要算法进行使用。

从API 23开始支持[群组密钥](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/huks-group-key-overview)特性。

#### 支持的算法

以下为HMAC支持的规格说明。

| 摘要算法 | 支持的密钥长度 | API级别 |
| --- | --- | --- |
| SHA256 | 192 - 1024 | 8+ |
| SHA384、SHA512 | 256 - 1024 | 8+ |
| SM3 | 80 - 1024 | 8+ |
