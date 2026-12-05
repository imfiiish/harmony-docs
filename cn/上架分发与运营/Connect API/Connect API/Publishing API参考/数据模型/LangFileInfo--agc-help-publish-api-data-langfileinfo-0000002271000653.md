---
title: "LangFileInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-langfileinfo-0000002271000653
fileName: agc-help-publish-api-data-langfileinfo-0000002271000653
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# LangFileInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| lang | M | String(8) | 语言种类。 说明： 取值参见[语言类型](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-appendix-langtype-0000002236041558)。 更新图片、视频时此参数必选。 |
| fileInfoList | M | List<[FileInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-fileinfo-0000002236041466)> | 文件信息。 数组长度不超过20。 |
