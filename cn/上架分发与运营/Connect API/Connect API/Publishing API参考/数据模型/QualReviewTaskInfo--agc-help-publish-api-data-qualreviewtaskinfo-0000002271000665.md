---
title: "QualReviewTaskInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-qualreviewtaskinfo-0000002271000665
fileName: agc-help-publish-api-data-qualreviewtaskinfo-0000002271000665
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# QualReviewTaskInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| appId | O | String(32) | 应用ID。 |
| tagId | O | String(64) | 标签ID。 |
| taskId | O | String(32) | 资质审核任务ID。 |
| isMainTag | O | Integer(32) | 是否为主标签。 取值范围： 0：否1：是 |
| state | O | Integer(32) | 资质审核任务状态。 取值范围： 0：待提交1：待审核2：已通过3：未通过4：已过期5：已失效 |
| qualificationInfos | O | List<[QualificationInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-qualificationinfo-0000002236201286)> | 标签对应的资质信息列表。 数组长度不超过10。 |
| lastAuditResult | O | String(10000) | 资质审核意见。 |
| createTime | O | Integer(64) | 资质审核提交时间。 |
| updateTime | O | Integer(64) | 资质审核状态更新时间。 |
