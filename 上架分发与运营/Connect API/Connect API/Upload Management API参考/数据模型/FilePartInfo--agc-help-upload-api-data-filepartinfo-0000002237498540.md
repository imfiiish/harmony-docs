---
title: "FilePartInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-data-filepartinfo-0000002237498540
fileName: agc-help-upload-api-data-filepartinfo-0000002237498540
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Upload Management API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# FilePartInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| sha256 | O | String(64) | 分片文件的sha256值。 |
| length | M | Integer(64) | 分片文件大小。 单位：字节 必须与分片的实际大小一致。单个分片最大限制为100MB。 |
