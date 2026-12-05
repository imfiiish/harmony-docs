---
title: "PackageInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-packageinfo-0000002328964965
fileName: agc-help-publish-api-data-packageinfo-0000002328964965
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# PackageInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| packageId | O | String | 软件包ID。 |
| fileName | O | String | 软件包文件名称。 |
| versionCode | O | Integer(64) | 版本号，对应软件包中的versionCode。 |
| versionName | O | String | 版本描述，对应软件包中的versionName。 |
| buildVersion | O | String | 构建版本号，用于区分同一主版本下的不同测试子版本。 |
| allPermissions | O | List<[AllPermission](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-allpermission-0000002295046904)> | 所有权限信息。 |
