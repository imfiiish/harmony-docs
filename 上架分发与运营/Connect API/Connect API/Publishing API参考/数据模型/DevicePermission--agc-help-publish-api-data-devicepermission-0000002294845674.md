---
title: "DevicePermission"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-devicepermission-0000002294845674
fileName: agc-help-publish-api-data-devicepermission-0000002294845674
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# DevicePermission

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| permissions | O | List<[Permission](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-permission-0000002328924977)> | 权限详情。 数组长度为1~200。 |
| reasonId | O | String(64) | 权限理由ID。 |
| reason | O | String(500) | 权限理由描述。 |
| groupId | O | String(100) | 权限groupId。 |
| groupName | O | String(256) | 权限groupName。 |
