---
title: "Connectivity Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-connectivitykit-5051
fileName: js-apidiff-connectivitykit-5051
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.5(17) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:17"
---
# Connectivity Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：socket； API声明：function getDeviceId(clientSocket: number): string; 差异内容：function getDeviceId(clientSocket: number): string; | api/@ohos.bluetooth.socket.d.ts |
| 删除API | 类名：opp； API声明：function createOppServerProfile(): OppServerProfile; 差异内容：function createOppServerProfile(): OppServerProfile; | NA | api/@ohos.bluetooth.opp.d.ts |
| 起始版本有变化 | 类名：global； API声明：declare namespace opp 差异内容：15 | 类名：global； API声明：declare namespace opp 差异内容：16 | api/@ohos.bluetooth.opp.d.ts |
| 起始版本有变化 | 类名：opp； API声明：interface OppServerProfile 差异内容：15 | 类名：opp； API声明：interface OppServerProfile 差异内容：16 | api/@ohos.bluetooth.opp.d.ts |
