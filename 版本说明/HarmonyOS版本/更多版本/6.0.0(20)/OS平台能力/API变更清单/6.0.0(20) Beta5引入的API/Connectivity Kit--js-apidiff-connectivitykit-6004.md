---
title: "Connectivity Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-connectivitykit-6004
fileName: js-apidiff-connectivitykit-6004
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.0(20) > OS平台能力 > API变更清单 > 6.0.0(20) Beta5引入的API"
updated: "2026-11-30 09:44:17"
---
# Connectivity Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：socket； API声明：function getL2capPsm(serverSocket: number): number; 差异内容：function getL2capPsm(serverSocket: number): number; | api/@ohos.bluetooth.socket.d.ts |
| 新增API | NA | 类名：SppType； API声明：SPP_L2CAP = 1 差异内容：SPP_L2CAP = 1 | api/@ohos.bluetooth.socket.d.ts |
| 新增API | NA | 类名：SppType； API声明：SPP_L2CAP_BLE = 2 差异内容：SPP_L2CAP_BLE = 2 | api/@ohos.bluetooth.socket.d.ts |
| 接口新增可选属性 | 类名：global； API声明： 差异内容：NA | 类名：SppOptions； API声明：psm?: number; 差异内容：psm?: number; | api/@ohos.bluetooth.socket.d.ts |
