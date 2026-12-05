---
title: "Push Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-pushkit-b123sp18
fileName: js-apidiff-pushkit-b123sp18
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.2(14) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:20"
---
# Push Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 函数变更 | 类名：pushService； API声明：export function receiveMessage(pushType: 'IM' \| 'VoIP' \| 'BACKGROUND' \| 'EMERGENCY', ability: Ability, onMessage: Callback<pushCommon.PushPayload>): void; 差异内容：pushType: 'IM' \| 'VoIP' \| 'BACKGROUND' \| 'EMERGENCY' | 类名：pushService； API声明：export function receiveMessage(pushType: PushType, ability: Ability, onMessage: Callback<pushCommon.PushPayload>): void; 差异内容：pushType: PushType | api/@hms.core.push.pushService.d.ts |
| 新增API | NA | 类名：pushService； API声明：export type PushType = 'DEFAULT' \| 'IM' \| 'VoIP' \| 'BACKGROUND' \| 'EMERGENCY'; 差异内容：export type PushType = 'DEFAULT' \| 'IM' \| 'VoIP' \| 'BACKGROUND' \| 'EMERGENCY'; | api/@hms.core.push.pushService.d.ts |
