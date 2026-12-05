---
title: "SceneItem"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-sceneitem-0000002294845634
fileName: agc-help-publish-api-data-sceneitem-0000002294845634
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# SceneItem

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| dataItems | O | List<[DataItem](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-dataitem-0000002328924933)> | 数据信息。 数组长度不超过200。 |
| sceneId | O | String(64) | 收集项用途ID。 |
| sceneReason | O | String(500) | 收集项用途描述。 |
| collectModeId | O | String(64) | 收集方式ID。 |
| collectMode | O | String(500) | 收集方式描述。 |
| legalBasisId | O | String(64) | 法律基础ID。 |
| legalBasis | O | String(500) | 法律基础描述。 |
| remark | O | String(500) | 补充说明。 |
