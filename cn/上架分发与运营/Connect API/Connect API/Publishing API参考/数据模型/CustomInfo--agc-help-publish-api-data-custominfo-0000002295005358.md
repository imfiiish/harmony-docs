---
title: "CustomInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-custominfo-0000002295005358
fileName: agc-help-publish-api-data-custominfo-0000002295005358
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# CustomInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| title | O | String(100) | 自定义章节标题。 |
| customInfoDesc | O | String(5000) | 自定义章节内容。 |
| customInfos | O | List<[CustomChapter](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-customchapter-0000002294845694)> | 额外的自定义章节详情。 数组长度不超过5。 |
