---
title: "Push Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-pushkit-510
fileName: js-apidiff-pushkit-510
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.1.0(18) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:21"
---
# Push Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：pushService； API声明：function on(type: 'tokenUpdate', ability: Ability, callback: Callback<string>): void; 差异内容：function on(type: 'tokenUpdate', ability: Ability, callback: Callback<string>): void; | api/@hms.core.push.pushService.d.ts |
| 新增API | NA | 类名：pushService； API声明：function off(type: 'tokenUpdate', callback?: Callback<string>): void; 差异内容：function off(type: 'tokenUpdate', callback?: Callback<string>): void; | api/@hms.core.push.pushService.d.ts |
