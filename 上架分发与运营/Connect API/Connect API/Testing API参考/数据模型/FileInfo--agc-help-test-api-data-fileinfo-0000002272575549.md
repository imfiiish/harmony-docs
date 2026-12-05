---
title: "FileInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-test-api-data-fileinfo-0000002272575549
fileName: agc-help-test-api-data-fileinfo-0000002272575549
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Testing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# FileInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| fileName | M | String(255) | 文件名称，包括文件的后缀名。 |
| objectId | M | String(1024) | 文件在文件服务器中的对象ID。 说明： **objectId**的获取流程：先调用[获取上传文件地址](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-upload-url-0000002236201294)接口，然后调用[上传文件](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-upload-file-0000002271160621)接口上传文件，最后得到[获取上传文件地址](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-upload-url-0000002236201294)接口返回的**objectId**。 |
