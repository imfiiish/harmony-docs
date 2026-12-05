---
title: "PhasedReleaseInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-phasedreleaseinfo-0000002271160597
fileName: agc-help-publish-api-data-phasedreleaseinfo-0000002271160597
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# PhasedReleaseInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| state | O | String(32) | 分阶段发布状态。 取值范围： DRAFT：草稿SUSPEND：暂停RELEASE：发布中CANCEL：取消 更新分阶段发布信息时，此字段不可更改；更改分阶段发布状态时，此字段可更改。 |
| description | O | String(500) | 分阶段发布说明。 |
| releaseTime | O | Integer(64) | 分阶段发布时间与1970年1月1日午夜之间的差值，以毫秒为单位。例如：1675992294335 |
| latestSuspendTime | O | Integer(64) | 分阶段发布最近暂停时间与1970年1月1日午夜之间的差值，以毫秒为单位。例如：1675992294335 |
| totalSuspendDays | O | Integer(32) | 分阶段发布累计暂停天数。 |
| currentPhaseDay | O | Integer(32) | 当前分阶段天数，第N天。 取值范围1、2、3、4、5、6、7，对应分阶段发布百分比为1%、2%、5%、10%、20%、50%、100%。 |
