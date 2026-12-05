---
title: "PackagePermissionIntroVideo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-test-api-data-packagepermissionintrovideo-0000002237496316
fileName: agc-help-test-api-data-packagepermissionintrovideo-0000002237496316
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Testing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# PackagePermissionIntroVideo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| lang | M | String(8) | 语言种类。 说明： 取值请参见[语言类型](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-appendix-langtype-0000002236041558)。 |
| permissionName | M | String(512) | 权限标记字符串。 |
| deviceType | M | Integer(32) | 设备类型。 取值范围： 4：手机5：平板12：智能手表14：运动手表 |
| objectId | M | String(512) | 文件在OBS上的objectId。 说明： **objectId**的获取流程：先调用[获取上传文件地址](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-upload-url-0000002236201294)接口，然后调用[上传文件](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-upload-file-0000002271160621)接口上传文件，最后得到[获取上传文件地址](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-upload-url-0000002236201294)接口返回的**objectId**。 |
