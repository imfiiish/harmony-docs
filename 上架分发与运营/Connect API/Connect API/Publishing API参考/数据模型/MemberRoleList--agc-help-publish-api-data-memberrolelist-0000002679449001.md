---
title: "MemberRoleList"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-memberrolelist-0000002679449001
fileName: agc-help-publish-api-data-memberrolelist-0000002679449001
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# MemberRoleList

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| uid | O | String | 团队成员的账号ID。 |
| huaweiAccountName | O | String | 团队成员的华为账号名称。 |
| memberNickName | O | String | 团队成员的昵称。 |
| memberState | O | Integer | 团队成员的状态。 取值范围： 1：邀请中2：邀请过期3：生效中4：过期 |
| roles | O | List<[Role](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-role-0000002679289169)> | 团队成员的角色。 |
