---
title: "ProductGroupInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-productgroupinfo-0000002750009286
fileName: agc-help-pms-api-productgroupinfo-0000002750009286
lang: cn
section: "上架分发与运营 > Connect API > Connect API > PMS API参考 > 数据模型"
updated: "2026-10-28 09:18:29"
---
# ProductGroupInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| groupId | O | String(32) | 分组ID。 创建时不需传入，系统自动生成。更新时必须传入。 |
| groupName | M | String(30) | 分组名称 。 |
| status | O | String | 分组状态，更新接口不支持修改分组状态，取值如下： active：上线状态。 |
