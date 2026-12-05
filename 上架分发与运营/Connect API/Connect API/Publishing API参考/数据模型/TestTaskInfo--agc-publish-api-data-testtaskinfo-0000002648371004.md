---
title: "TestTaskInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-publish-api-data-testtaskinfo-0000002648371004
fileName: agc-publish-api-data-testtaskinfo-0000002648371004
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# TestTaskInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| groupInfos | M | List<[GroupInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-groupinfo-0000002678290865)> | 测试用户信息。 注意： 公开测试不支持修改。 |
| needShareLink | O | Integer | 是否需要生成分享链接。 取值范围： 0：不需要。1：需要。 |
| publicTestInstallLimit | O | Integer | 公开测试安装次数上限。 默认值：10万次 注意： 仅公开测试支持填写此字段。 |
| displayArea | O | String(32) | 展示区域。 取值范围： 1：AppGallery客户端测试专区 说明： 邀请测试该字段必填。公开测试该字段选填。 |
| needNotify | O | Integer(32) | 是否向用户发送测试通知。 取值范围： 0：不需要1：需要 默认值：1 |
