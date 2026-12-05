---
title: "BriefVersionInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-briefversioninfo-0000002271000657
fileName: agc-help-publish-api-data-briefversioninfo-0000002271000657
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# BriefVersionInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| versionId | O | String | 版本ID。 |
| state | O | Integer | 版本状态。 说明： **state**字段的取值请参考**AppInfo**中的[releaseState](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-appinfo-0000002236041454#ZH-CN_TOPIC_0000002748528523__zh-cn_topic_0000002093216050_zh-cn_topic_0000001057964443_p38168214)参数。 |
| lastVersionId | O | String | 应用的上一个上架版本ID。 |
| releaseType | O | Integer(32) | 应用发布方式。 取值范围： 1：全网6：HarmonyOS测试发布方式（API>=10）7：企业非公开发布 默认值：1 |
| releasePhase | O | Integer(32) | 分阶段发布标识。 取值范围： 0：全网3：分阶段4：分阶段转全网 |
| updateTime | O | Integer(64) | 最近更新时间。 此时间是与1970年1月1日午夜之间的差值。 单位：毫秒 示例：1675992294335 |
| testType | O | Integer | 测试类型。 取值范围： 3：HarmonyOS邀请测试4：HarmonyOS公开测试 |
| packageList | O | List<[BriefPackageInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-briefpackageinfo-0000002236041470)> | 软件包信息列表。 |
