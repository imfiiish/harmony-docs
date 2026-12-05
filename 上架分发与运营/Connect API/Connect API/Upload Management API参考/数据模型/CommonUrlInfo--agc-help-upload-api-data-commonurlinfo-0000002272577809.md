---
title: "CommonUrlInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-data-commonurlinfo-0000002272577809
fileName: agc-help-upload-api-data-commonurlinfo-0000002272577809
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Upload Management API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# CommonUrlInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| objectId | M | String | 文件在文件服务器中的对象ID。 |
| url | M | String | 文件的上传URL。 格式：https://*{domainname}*.com/*{objectId}*。 |
| method | M | String | HTTP请求方法。获取文件上传地址时固定返回PUT。 |
| headers | O | Map<String,String> | 使用文件上传URL上传文件到文件服务器时，请求头所需的参数，为JSON结构。 格式：{"Authorization":"***","x-amz-content-sha256":"***","x-amz-date":"***","Host":"***","user-agent":"***","Content-Type":"***"} 具体说明请参见[上传文件](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-upload-file-0000002271160621)接口。 |
