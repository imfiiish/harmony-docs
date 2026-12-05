---
title: "AgreementInfo（隐私政策协议）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-agreementinfo-privacy-0000002294845630
fileName: agc-help-publish-api-data-agreementinfo-privacy-0000002294845630
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# AgreementInfo（隐私政策协议）

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| lang | M | String(20) | 语种。 取值范围： zh：简体中文en：英语ug：维吾尔语bo：藏语zh-Hant-HK：繁体中文（中国香港特别行政区）zh-Hant-TW：繁体中文（中国台湾） |
| baseInfo | O | [AgreementBaseInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/publish-api-agreementbaseinfo-privacy-0000002328924929) | 隐私政策协议基础信息列表。 |
| personalInfo | O | [PersonalInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-personalinfo-0000002328805173) | 个人信息详情。 |
| devicePermissions | O | List<[DevicePermission](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-devicepermission-0000002294845674)> | 设备权限信息。 数组长度不超过200。 |
| thirdSdkInfo | O | [ThirdSdkInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-thirdsdkinfo-0000002328805217) | 三方SDK信息。 |
| thirdSharedInfos | O | List<[ThirdSharedInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-thirdsharedinfo-0000002294845678)> | 三方共享信息。 数组长度不超过200。 |
| extInfo | O | [ExtendInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-extendinfo-0000002328924981) | 扩展信息。 |
