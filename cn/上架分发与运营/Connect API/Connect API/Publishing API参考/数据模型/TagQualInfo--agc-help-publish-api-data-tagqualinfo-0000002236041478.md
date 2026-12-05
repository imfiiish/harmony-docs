---
title: "TagQualInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-tagqualinfo-0000002236041478
fileName: agc-help-publish-api-data-tagqualinfo-0000002236041478
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# TagQualInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| tagId | M | String(64) | 标签ID。 |
| taskId | O | String(32) | 资质审核任务ID。 说明： [修改资质审核任务](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-put-qualification-review-0000002422530746)时，此参数必传。 |
| qualificationInfos | O | List<[QualificationInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-qualificationinfo-0000002236201286)> | 标签对应的资质信息列表。 数组长度不超过10。 |
