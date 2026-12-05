---
title: "SdkInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-sdkinfo-0000002295005346
fileName: agc-help-publish-api-data-sdkinfo-0000002295005346
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# SdkInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| name | O | String(100) | SDK名称。 |
| providerName | O | String(100) | SDK提供方名称。 |
| version | O | String(100) | SDK版本号。 |
| privacyDeclare | O | String(512) | SDK隐私声明。 |
| privacyLabels | O | List<[SceneItem](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-sceneitem-0000002294845634)> | SDK收集的信息。 数组长度不超过200。 |
| scene | O | String(200) | 使用场景。 |
| collectType | O | String(100) | 收集方式。 |
| purpose | O | String(500) | 使用目的。 |
