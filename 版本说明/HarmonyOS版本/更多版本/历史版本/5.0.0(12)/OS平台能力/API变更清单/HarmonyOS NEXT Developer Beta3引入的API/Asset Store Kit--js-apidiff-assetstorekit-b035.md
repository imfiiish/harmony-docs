---
title: "Asset Store Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-assetstorekit-b035
fileName: js-apidiff-assetstorekit-b035
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta3引入的API"
updated: "2026-11-30 09:44:32"
---
# Asset Store Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 错误码变更 | 类名：asset； API声明：function remove(query: AssetMap): Promise<void>; 差异内容：24000001,24000002,24000006,24000007,24000008,24000010,24000011,24000012,24000013,401 | 类名：asset； API声明：function remove(query: AssetMap): Promise<void>; 差异内容：24000001,24000002,24000006,24000007,24000008,24000010,24000011,24000012,24000013,24000015,401 | api/@ohos.security.asset.d.ts |
| 错误码变更 | 类名：asset； API声明：function removeSync(query: AssetMap): void; 差异内容：24000001,24000002,24000006,24000007,24000008,24000010,24000011,24000012,24000013,401 | 类名：asset； API声明：function removeSync(query: AssetMap): void; 差异内容：24000001,24000002,24000006,24000007,24000008,24000010,24000011,24000012,24000013,24000015,401 | api/@ohos.security.asset.d.ts |
| 权限变更 | 类名：Tag； API声明：IS_PERSISTENT = TagType.BOOL \| 0x11 差异内容：ohos.permission.STORE_PERSISTENT_DATA | 类名：Tag； API声明：IS_PERSISTENT = TagType.BOOL \| 0x11 差异内容：NA | api/@ohos.security.asset.d.ts |
