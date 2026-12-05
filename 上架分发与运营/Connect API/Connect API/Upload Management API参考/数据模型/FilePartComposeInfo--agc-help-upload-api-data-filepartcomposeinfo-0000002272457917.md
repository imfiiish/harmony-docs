---
title: "FilePartComposeInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-data-filepartcomposeinfo-0000002272457917
fileName: agc-help-upload-api-data-filepartcomposeinfo-0000002272457917
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Upload Management API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# FilePartComposeInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| partObjectId | M | String(64) | 分片对象ID。 必须与[获取分片上传地址](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-obbfile-uploadurl-0000002236041490)时返回的**partObjectId**一致。 |
| etag | M | String(64) | [上传分片实体](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-obbfile-upload-0000002236201298)时返回的分片的**Etag**值。 |
