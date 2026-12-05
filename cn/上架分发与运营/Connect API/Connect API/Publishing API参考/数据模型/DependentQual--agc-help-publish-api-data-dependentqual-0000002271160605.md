---
title: "DependentQual"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-dependentqual-0000002271160605
fileName: agc-help-publish-api-data-dependentqual-0000002271160605
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# DependentQual

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| qualCodes | O | String | 资质编码列表，具体请参见[资质编码与资质文件对照表](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-appendix-qualificationcode-0000002422741790)。 多个以英文逗号分隔。 |
| required | O | Integer(32) | 资质是否必选。 取值范围： 1：必选0：非必选 |
| sort | O | Integer(32) | 资质的排序号。 示例：1 |
| qualLangInfos | O | List<[DependentQualLang](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-dependentquallang-0000002271000661)> | 资质的多语言描述信息。 |
