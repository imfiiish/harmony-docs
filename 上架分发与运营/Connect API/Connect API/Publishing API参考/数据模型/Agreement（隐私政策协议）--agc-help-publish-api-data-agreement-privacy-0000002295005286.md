---
title: "Agreement（隐私政策协议）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-agreement-privacy-0000002295005286
fileName: agc-help-publish-api-data-agreement-privacy-0000002295005286
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# Agreement（隐私政策协议）

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| id | O | String | 隐私政策协议ID。 |
| templateId | O | String | 隐私政策协议模板ID。 |
| layoutType | O | Integer(32) | 页面排版类型。 |
| templateType | O | Integer(32) | 隐私政策协议模板类型。 取值范围： 空1：元服务模板2：HarmonyOS应用模板 |
| type | O | Integer(32) | 协议类型。 取值范围： 1：隐私政策协议 |
| agreementInfos | O | List<[AgreementInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-agreementinfo-privacy-0000002294845630)> | 隐私政策协议列表。 数组长度不超过100。 |
| versionCode | O | Integer(64) | 隐私政策协议版本号。 |
| status | O | Integer | 隐私政策协议状态。 取值范围： 1：草稿2：已完成3：已删除不传值：默认查未删除的记录 |
| defaultLang | O | String(20) | 隐私政策协议默认语言。 取值范围： zh：简体中文en：英语ug：维吾尔语bo：藏语zh-Hant-HK：繁体中文（中国香港特别行政区）zh-Hant-TW：繁体中文（中国台湾） |
| urls | O | List<String(256)> | url列表，多语言的后面对应拼接不同的语言，从隐私政策协议模板中获取对应的url，进行拼接。 数组长度为1~100。 |
| createTime | O | Integer(64) | 隐私政策协议创建时间与1970年1月1日午夜之间的差值，以毫秒为单位。例如：1733555215000 |
| updateTime | O | Integer(64) | 隐私政策协议最近更新时间与1970年1月1日午夜之间的差值，以毫秒为单位。例如：1733555215000 |
| subAgreementInfo | O | [SubAgreement](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-subagreement-0000002328805241) | 子隐私政策协议信息。 |
