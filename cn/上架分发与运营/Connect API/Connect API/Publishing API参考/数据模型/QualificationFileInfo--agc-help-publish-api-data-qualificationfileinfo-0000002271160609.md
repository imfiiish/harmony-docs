---
title: "QualificationFileInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-qualificationfileinfo-0000002271160609
fileName: agc-help-publish-api-data-qualificationfileinfo-0000002271160609
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# QualificationFileInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| objectId | M | String(128) | 资质上传的objectId。 说明： **objectId**的获取流程：先调用[获取上传文件地址](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-upload-url-0000002236201294)接口，然后调用[上传文件](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-upload-file-0000002271160621)接口上传文件，最后得到[获取上传文件地址](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-upload-url-0000002236201294)接口返回的**objectId**。 |
| fileName | M | String(128) | 资质文件名称。 |
| fileSize | M | Integer(64) | 资质文件大小。 单位：字节 |
| sha256 | M | String(128) | 资质文件SHA256值。 |
