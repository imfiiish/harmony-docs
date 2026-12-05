---
title: "CertInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-provision-api-data-certinfo-0000002236041510
fileName: agc-help-provision-api-data-certinfo-0000002236041510
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Provisioning API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# CertInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| id | O | String | 证书ID。 |
| certName | O | String(256) | 证书名称。 |
| certType | O | Integer(32) | 证书类型。 取值范围： 1：调试2：发布3：In-house发布4：二进制证书（用于二进制程序签名） |
| createTime | O | Integer(64) | 证书创建时间。 |
| expireTime | O | Integer(64) | 证书失效时间。 |
| certDownloadUrl | O | String | 证书下载地址。 下载地址5分钟内有效。 |
