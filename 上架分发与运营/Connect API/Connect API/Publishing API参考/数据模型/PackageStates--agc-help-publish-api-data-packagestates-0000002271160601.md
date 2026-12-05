---
title: "PackageStates"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-packagestates-0000002271160601
fileName: agc-help-publish-api-data-packagestates-0000002271160601
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# PackageStates

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| pkgId | M | String(64) | 软件包ID。 |
| successStatus | M | Integer(32) | 软件包状态汇总结果。 取值范围： 0：正常1：解析中2：失败，表示软件包不可用。 |
