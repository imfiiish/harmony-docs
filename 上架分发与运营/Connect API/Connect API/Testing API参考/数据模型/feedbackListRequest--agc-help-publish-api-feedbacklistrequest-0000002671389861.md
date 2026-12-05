---
title: "feedbackListRequest"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-feedbacklistrequest-0000002671389861
fileName: agc-help-publish-api-feedbacklistrequest-0000002671389861
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Testing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# feedbackListRequest

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| startTime | O | Integer | 时间戳，开始时间，不填默认近一年。 |
| endTime | O | Integer | 时间戳，结束时间，不填默认近一年。 |
| appVersions | O | List<String(64)> | 应用版本。 |
| models | O | List<String(64)> | 模型。 |
| deviceVersions | O | List<String(64)> | 设备版本。 |
| machineTypes | O | List<String(64)> | 机器类型。 |
| currentPage | O | Integer | 当前页。 |
| pageSize | O | Integer | 每页数量。 |
