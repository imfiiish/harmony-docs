---
title: "QualificationInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-qualificationinfo-0000002236201286
fileName: agc-help-publish-api-data-qualificationinfo-0000002236201286
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# QualificationInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| qualificationCode | M | String(32) | 资质编码，具体请参见[资质编码与资质文件对照表](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-appendix-qualificationcode-0000002422741790)。 |
| qualificationFileInfos | M | List<[QualificationFileInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-qualificationfileinfo-0000002271160609)> | 资质文件信息列表。 数组长度不超过10。 |
| validityType | M | Integer(32) | 资质有效期类型。 取值类型： 0：自定义有效期1：永久有效 默认值：0 |
| startTime | O | String(20) | 资质有效期开始时间。 UTC时间格式：*yyyy-MM-dd* 示例：2024-05-10 |
| expireTime | O | String(20) | 资质有效期结束时间。 UTC时间格式：*yyyy-MM-dd* 示例：2024-05-10 说明： 请保证剩余有效期大于30天。 |
